"""Independent contracts for the SSOT 1.2 scientific execution path."""

import copy
import json
import math
from dataclasses import replace

import numpy as np
import pytest

from utils.apgi_kernel import (
    M0,
    CoreConfig,
    CoreKernel,
    drive,
    hazard_probability,
    leak_step,
    precision,
    report_probability,
    sigmoid,
)


def test_signed_excess_and_sign_symmetry():
    assert drive(0, 0) == -2 * M0
    assert drive(1, 1) == pytest.approx(0.4042308783942692)
    assert drive(1, -2, 2, 3) == drive(-1, 2, 2, 3)


def test_null_drive_mean():
    # Analytic null centering, with a fixed independent Monte Carlo check.
    errors = np.random.default_rng(431).normal(size=(100000, 2))
    instantaneous = np.abs(errors).sum(axis=1) - 2 * M0
    assert abs(instantaneous.mean()) < 0.01


def test_exact_relaxation_semigroup():
    two = leak_step(leak_step(-0.4, 1.2, 0.01, 0.3), 1.2, 0.01, 0.3)
    assert two == pytest.approx(leak_step(-0.4, 1.2, 0.02, 0.3), abs=1e-14)


def test_hazard_survival_is_step_invariant():
    p = sigmoid(-4.65)
    for dt in (0.01, 0.005, 0.001):
        survival = (1 - hazard_probability(p, 10, dt)) ** round(0.5 / dt)
        assert survival == pytest.approx(math.exp(-10 * p * 0.5), abs=1e-13)
    assert 1 - (1 - p) ** 50 != pytest.approx(1 - (1 - p) ** 100)


def test_existing_state_decision_then_reset_then_accumulation():
    cfg = CoreConfig.op_v12(delta_reset=0.1, eta_theta=0.01, c1=0.2, c2=0.3, v1=0.1)
    kernel = CoreKernel(cfg, seed=5)
    kernel.S = 2.0
    before = kernel.checkpoint()
    row = kernel.step(0.7, 0.4, precision_e=1.0, precision_i=1.0)
    assert row["B_prop"] == sigmoid(cfg.gamma_sig * (2 - cfg.theta_0))
    assert row["C"] == 0.4  # B_prev=0, not current B.
    theta_prime = (
        cfg.theta_0 + cfg.eta_theta * (row["C"] - row["V"]) + cfg.delta_reset * row["B"]
    )
    assert row["theta"] == pytest.approx(
        cfg.theta_0 + (theta_prime - cfg.theta_0) * math.exp(-cfg.dt / cfg.tau_theta)
    )
    expected_reset = 2 * cfg.rho_retain if row["B"] else 2
    assert row["S_reset"] == expected_reset
    assert row["S"] == leak_step(expected_reset, row["S_inst"], cfg.dt, cfg.tau_S)
    assert row["time"] == before["state"]["time"]


def test_effective_threshold_never_written_back():
    cfg = CoreConfig.op_v12(gamma_NE=0.4, g_NE=10.0, beta_5HT=0.2)
    kernel = CoreKernel(cfg, seed=3)
    for _ in range(10):
        row = kernel.step(0.0, 0.0)
        assert row["g_NE"] == 1.25
        assert row["theta_eff"] == pytest.approx(0.62 * 1.5 + 0.2)
        assert kernel.theta == pytest.approx(0.62)


def test_refractory_exactly_once():
    cfg = CoreConfig.op_v12(configuration="CFG-CORE-R", delta_ref=0.2)
    kernel = CoreKernel(cfg, seed=1)
    kernel.S = 2
    kernel.r = 0.3
    row = kernel.step(0.0, 0.0)
    assert row["r"] == pytest.approx(
        0.3 * math.exp(-cfg.dt / cfg.tau_ref) + 0.2 * row["B"]
    )


def test_separate_prior_only_reference_and_old_mean_ema():
    kernel = CoreKernel(CoreConfig.op_v12(), seed=1)
    row = kernel.step(2.0, 3.0)
    alpha = -math.expm1(-0.01 / 5)
    assert row["z_e"] == pytest.approx(2 / (1 + 1e-8))
    assert kernel.e.mean == pytest.approx(2 * alpha)
    assert kernel.e.variance == pytest.approx(1 + 3 * alpha)
    assert row["Pi_e"] == precision(1.0)
    # Reference statistics are not the EMA statistics.
    assert kernel.e.reference[0][1] == 2
    assert kernel.e.mean != 2


def test_modulation_clamps_after_each_path_and_relative_gain_not_reclamped():
    cfg = CoreConfig.op_v12(somatic=True, pibar_i=0.1, g_NE=100, g_ACh=0.0)
    row = CoreKernel(cfg, seed=1).step(1, 1, precision_e=100, precision_i=100, m_hat=2)
    assert row["Pi_e_eff"] == 0.1
    assert row["Pi_i_eff"] == 10
    assert row["Pi_i_rel"] == 100
    assert row["precision_clamped"]


def test_neutral_somatic_marker_and_da_route():
    cfg = CoreConfig.op_v12(somatic=True, beta_DA=0.4)
    row = CoreKernel(cfg, seed=2).step(1, -1, precision_e=1, precision_i=1, m_hat=0)
    assert row["Pi_i_eff"] == 1
    assert row["z_i_eff"] == row["z_i"] + 0.4


@pytest.mark.parametrize(
    "kwargs",
    [
        {"observed_e": float("nan")},
        {"observed_i": float("inf")},
        {"dt": 0},
        {"dt": 0.5},
        {"precision_e": -1},
        {"m_hat": 3},
        {"g_NE": -1},
        {"observed_e": 1e308},
    ],
)
def test_invalid_step_does_not_mutate_state_or_rng(kwargs):
    kernel = CoreKernel(seed=32)
    before = kernel.checkpoint()
    arguments = dict(observed_e=0.0, observed_i=0.0)
    arguments.update(kwargs)
    with pytest.raises((ValueError, OverflowError)):
        kernel.step(**arguments)
    assert kernel.checkpoint() == before


@pytest.mark.parametrize(
    "kwargs",
    [
        {"configuration": "CFG-FULL"},
        {"delta_ref": 0.1},
        {"dt": 0.5},
        {"gamma_sig": 8},
        {"theta_0": 0.1},
        {"pibar_i": 0},
        {"r_max": 0},
        {"eta_pred_e": 0.2},
        {"somatic": "yes"},
        {"tau_S": float("nan")},
    ],
)
def test_invalid_configs_fail(kwargs):
    with pytest.raises(ValueError):
        CoreConfig(**kwargs)


def test_checkpoint_full_resume_and_reset():
    cfg = CoreConfig.op_v12(configuration="CFG-CORE-R", delta_ref=0.2, eta_pred_e=0.02)
    a, b = CoreKernel(cfg, seed=17), CoreKernel(cfg, seed=99)
    inputs = np.random.default_rng(2).normal(size=(50, 2))
    for e, i in inputs[:25]:
        a.step(e, i)
    checkpoint = json.loads(json.dumps(a.checkpoint(), allow_nan=False))
    b.restore(checkpoint)
    for e, i in inputs[25:]:
        assert a.step(e, i) == b.step(e, i)
    assert a.checkpoint() == b.checkpoint()
    a.reset()
    b.reset()
    assert a.step(0.3, 0.2) == b.step(0.3, 0.2)


@pytest.mark.parametrize(
    "mutation",
    [
        lambda cp: cp["state"].update(theta=-1),
        lambda cp: cp.update(config_hash="wrong"),
        lambda cp: cp["state"].pop("xhat_e"),
        lambda cp: cp["estimators"]["e"].update(variance=-1),
    ],
)
def test_invalid_restore_is_atomic(mutation):
    kernel = CoreKernel(seed=12)
    kernel.step(0.2, 0.1)
    before = kernel.checkpoint()
    broken = copy.deepcopy(before)
    mutation(broken)
    with pytest.raises(ValueError):
        kernel.restore(broken)
    assert kernel.checkpoint() == before


def test_observation_and_boundaries():
    assert sigmoid(0) == 0.5
    assert sigmoid(-1000) == 0
    assert sigmoid(1000) == 1
    assert report_probability([0.1, 0.3], 0.01, 10, 0.1, 0.02) == pytest.approx(
        0.1 + 0.88 * (-math.expm1(-0.04))
    )
    assert precision(100) == 0.1
    assert precision(0) == 10
    for bad in (float("nan"), float("inf"), -1):
        with pytest.raises(ValueError):
            precision(bad)


def test_batch_scalar_paths_match_and_invalid_batch_is_atomic():
    from apgi_integration import APGIIntegration

    a, b = APGIIntegration(seed=31), APGIIntegration(seed=31)
    xs = np.random.default_rng(22).normal(size=15)
    rows = [a.process_trial(x, 0.0) for x in xs]
    batch = b.process_trials(xs, np.zeros(len(xs)))
    for key in (
        "S",
        "theta",
        "M",
        "ignited",
        "B_prop",
        "event_probability",
        "theta_eff",
    ):
        np.testing.assert_array_equal(batch[key], [row[key] for row in rows])
    assert a.dynamics.kernel.checkpoint() == b.dynamics.kernel.checkpoint()
    before = b.dynamics.kernel.checkpoint()
    with pytest.raises(ValueError):
        b.process_trials(np.array([1.0, float("nan")]), np.zeros(2))
    assert b.dynamics.kernel.checkpoint() == before


def test_all_default_app_adapters_use_same_kernel():
    from apgi_implementation_template import APGIModel
    from apgi_integration import APGIIntegration
    from APGI_System import EnhancedSurpriseIgnitionSystem

    cfg = CoreConfig.op_v12()
    simulator = EnhancedSurpriseIgnitionSystem(config=cfg, seed=7)
    integration = APGIIntegration(config=cfg, seed=7)
    template = APGIModel(cfg, seed=7)
    for x in (0.2, -0.3, 0.5, 0.0):
        a = simulator.step({"observed_e": x, "predicted_e": 0.0, "predicted_i": 0.0})
        b = integration.process_trial(x, 0.0)
        c = template.kernel.step(x, 0.0, predicted_e=0.0, predicted_i=0.0)
        for key in ("S", "theta", "B", "S_inst", "theta_eff", "event_probability"):
            assert a[key] == b[key] == c[key]


def test_config_identity_changes_with_scientific_contract():
    c = CoreConfig.op_v12()
    assert c.digest != replace(c, eta_theta=0.01).digest
    config_fields = {key: value for key, value in c.__dict__.items() if key != "digest"}
    assert c.digest == CoreConfig(**json.loads(json.dumps(config_fields))).digest


def test_strict_boundary_and_immutable_configuration():
    kernel = CoreKernel(CoreConfig.op_v12(), seed=1)
    kernel.S = kernel.theta
    row = kernel.step(0.0, 0.0)
    assert row["B_prop"] == 0.5
    assert row["hard_access"] is False
    with pytest.raises(AttributeError):
        kernel.config = CoreConfig()


def test_additional_extensions_cannot_claim_reserved_core_name():
    config = CoreConfig.op_v12(somatic=True)
    row = CoreKernel(config, seed=1).step(0.0, 0.0)
    assert row["configuration"] == "CFG-LOCAL-SM"
    assert config.digest != CoreConfig.op_v12().digest


def test_readout_is_pure_and_matches_next_decision():
    from apgi_integration import APGIIntegration

    integration = APGIIntegration(seed=21)
    before = integration.dynamics.kernel.checkpoint()
    propensity = integration.compute_ignition_probability()
    assert integration.dynamics.kernel.checkpoint() == before
    row = integration.process_trial(2.0, 0.0)
    assert row["B_prop"] == propensity
    with pytest.raises(ValueError, match="process_trial"):
        integration.compute_ignition_probability(
            prediction_error=2.0, precision=1.0, somatic_marker=0.0
        )
