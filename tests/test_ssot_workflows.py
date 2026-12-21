import pytest

from utils.apgi_evidence import source_identity, verify_result_provenance
from utils.apgi_run_policy import RunPolicy
from utils.apgi_settings import load_settings, save_settings
from utils.results_io import load_results, save_results


def test_result_provenance_roundtrip_and_tamper(tmp_path):
    path = tmp_path / "results.json"
    save_results(path, {"trial": {"S": -0.2, "status": "exploratory"}})
    assert load_results(path)["trial"]["S"] == -0.2
    assert (
        verify_result_provenance(path)["ssot_sha256"]
        == source_identity()["ssot_sha256"]
    )
    path.write_text('{"trial":{"S":0}}')
    with pytest.raises(ValueError, match="provenance"):
        load_results(path)


@pytest.mark.parametrize("extension", ["json", "csv"])
def test_nonfinite_result_rejected_before_file_creation(tmp_path, extension):
    path = tmp_path / f"results.{extension}"
    with pytest.raises(ValueError):
        save_results(path, {"trial": {"S": float("nan")}})
    assert not path.exists()


def test_legacy_import_is_explicitly_exploratory(tmp_path):
    path = tmp_path / "legacy.json"
    path.write_text('{"trial":{"score":1}}')
    assert load_results(path)["trial"]["score"] == 1
    assert verify_result_provenance(path)["status"] == "legacy_exploratory"


def test_settings_are_validated_and_restored(tmp_path):
    path = tmp_path / "settings.json"
    saved = save_settings(
        path, {"max_iterations": 8, "autosave_interval": 60, "debug_mode": True}
    )
    assert load_settings(path) == saved
    with pytest.raises(ValueError):
        save_settings(path, {"apgi_strict": False})
    assert load_settings(path) == saved


def test_run_constraints_block_protected_files_frozen_params_and_confirmatory(tmp_path):
    policy = RunPolicy.from_config(
        {"additional_constraints": "protect run_locked.py; freeze NUM_TRIALS"}
    )
    with pytest.raises(PermissionError):
        policy.authorize(
            tmp_path, tmp_path / "run_locked.py", {"BASE_DETECTION_RATE": 0.8}
        )
    with pytest.raises(PermissionError):
        policy.authorize(tmp_path, tmp_path / "run_free.py", {"NUM_TRIALS": 8})
    policy.authorize(tmp_path, tmp_path / "run_free.py", {"BASE_DETECTION_RATE": 0.8})
    with pytest.raises(PermissionError):
        RunPolicy(mode="confirmatory").authorize(tmp_path, tmp_path / "run_free.py", {})
    with pytest.raises(ValueError):
        RunPolicy.from_config({"additional_constraints": "please keep things sensible"})


def test_run_policy_protects_canonical_sources_by_default(tmp_path):
    for path in (
        "utils/apgi_kernel.py",
        "protocols/protocol_0.json",
        "utils/ssot/local-vectors.json",
    ):
        with pytest.raises(PermissionError):
            RunPolicy().authorize(tmp_path, tmp_path / path, {"NUM_TRIALS": 3})


def test_registry_source_is_not_claimed_verified():
    identity = source_identity()
    assert not identity["upstream_registry_verified"]
    assert not identity["registration_verified"]


def test_release_script_does_not_offer_a_certificate_from_local_tests():
    import scripts.ssot_conformance as conformance

    assert set(conformance.BLOCKERS) >= {
        "upstream_registry",
        "osf_amendment",
        "parameter_recovery",
    }
    assert not conformance.generated_records()["upstream_authoritative"]


def test_synthetic_end_to_end_consent_lineage_and_deletion(tmp_path):
    from utils.apgi_consent import ConsentError, ConsentLedger, Purpose
    from utils.apgi_synthetic_workflow import SyntheticWorkflow

    ledger = ConsentLedger("test-consent-v1")
    workflow = SyntheticWorkflow(tmp_path / "private", ledger)
    subject = "synthetic:case-1"
    with pytest.raises(ConsentError):
        workflow.run(subject, steps=5)
    assert not (tmp_path / "private").exists()
    decisions = {p.value: True for p in Purpose}
    decisions["data_sharing"] = False
    ledger.record(subject, "test-consent-v1", decisions)
    path = workflow.run(subject, steps=10)
    original = load_results(path)["synthetic_assessment"]
    analysis = workflow.analyze(subject)
    assert analysis["events"] == original["summary"]["events"]
    assert analysis["config_hash"] == original["summary"]["config_hash"]
    assert original["consent_fingerprint"] == ledger.fingerprint(subject)
    with pytest.raises(ConsentError):
        workflow.share(subject, tmp_path / "public.json")
    assert not (tmp_path / "public.json").exists()
    result = workflow.withdraw_and_delete(subject)
    assert result["complete_within_scope"] and result["residual_paths"] == []
    with pytest.raises(ConsentError):
        workflow.analyze(subject)
    assert not path.exists()


def test_synthetic_null_cli_has_declared_streams_and_replays():
    from utils.apgi_core_cli import simulate_null

    a, b = simulate_null(30, seed=12), simulate_null(30, seed=12)
    assert a == b
    assert a["summary"]["seed"] == 12 and a["input_seed"] == 13
    assert (
        a["stimulus_free_event_rate"]
        == a["summary"]["events"] / a["summary"]["elapsed_seconds"]
    )


def test_metrics_use_events_and_exposure_not_rt_or_energy_proxies():
    from apgi_metrics import EnhancedAPGIMetrics
    from utils.apgi_core_cli import simulate_null

    metrics = EnhancedAPGIMetrics()
    run = simulate_null(15, seed=42)
    summary = metrics.from_trace(run["trace"])
    assert summary["events"] == run["summary"]["events"]
    assert summary["event_rate_per_second"] == run["stimulus_free_event_rate"]
    assert summary["calibrated_energy"] is False
    assert summary["empirical_significance"] is None
    with pytest.raises(ValueError, match="reaction times"):
        metrics.calculate_ignition_metrics([0.2, 0.3])
    with pytest.raises(ValueError, match="trace"):
        metrics.calculate_comprehensive_metrics({"reaction_times": [0.2, 0.3]})
