import pytest

from utils.apgi_decisions import (
    discordance_scenario,
    recovery_summary,
    steepness_verdict,
)
from utils.apgi_deviation import label_output


@pytest.mark.parametrize(
    "p,bf,expected",
    [
        (0.01, 100, "A"),
        (0.01, 3, "B"),
        (0.01, 2.9, "C"),
        (0.05, 100, "D"),
        (0.05, 1 / 6, "E"),
        (0.05, 3, "F"),
        (0.05, 0.2, "F"),
    ],
)
def test_registered_scenario_boundaries(p, bf, expected):
    assert discordance_scenario(p, bf, 0.05)["scenario"] == expected


def test_invalid_data_never_receives_scenario():
    assert discordance_scenario(None, None, None, admissible=False)["scenario"] is None


@pytest.mark.parametrize(
    "lo,hi,aic,expected",
    [
        (10, 12, 10.1, "confirmed"),
        (10, 12, 10, "indeterminate"),
        (2, 4.9, 0, "evidence_against"),
        (6, 9, -11, "evidence_against"),
        (10, 12, -11, "indeterminate"),
        (2, 4, 11, "indeterminate"),
        (5, 9, 0, "indeterminate"),
    ],
)
def test_steepness_special_rule_and_conflicts(lo, hi, aic, expected):
    assert steepness_verdict(lo, hi, aic)["verdict"] == expected


def test_recovery_does_not_upgrade_qualification():
    out = recovery_summary([[0], [1], [2]], [[0], [1], [2]], [2])
    assert out["high_target_met"] and out["proposed_error_gate_met"]
    assert not out["decisive_comparison_authorized"]
    assert not out["failure_is_falsification"]


def test_parameters_in_range_do_not_imply_confirmatory_eligibility():
    out = label_output({"theta_0": 0.5, "gamma_sig": 5.5, "beta_SM": 0.5})
    assert out["status"] == "exploratory"
    assert "registration_amendments_unverified" in out["eligibility_blockers"]
