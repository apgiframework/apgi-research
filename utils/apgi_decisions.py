"""SSOT 1.2 decision rules, separate from evidence qualification/eligibility.

Outputs implement the supplied text. They do not verify the locked OSF record,
authorize data collection or promote a local result to confirmatory evidence.
"""

from utils.apgi_kernel import finite


def discordance_scenario(p_value, bf10, alpha, *, admissible=True):
    """SSOT §21.1. Invalid-quality data receives no scenario."""
    if type(admissible) is not bool:
        raise ValueError("admissible must be boolean")
    if not admissible:
        return {
            "scenario": None,
            "status": "exploratory",
            "reason": "failed data-admissibility gate",
        }
    p, bf, alpha = (
        finite(p_value, "p_value"),
        finite(bf10, "BF10"),
        finite(alpha, "alpha"),
    )
    if not 0 <= p <= 1 or not 0 < alpha < 1 or bf <= 0:
        raise ValueError("invalid p, alpha or Bayes factor")
    if p < alpha:
        scenario = "A" if bf >= 100 else "B" if bf >= 3 else "C"
    else:
        scenario = "D" if bf >= 100 else "E" if bf <= 1 / 6 else "F"
    return {
        "scenario": scenario,
        "status": "exploratory",
        "rule": "SSOT §21.1; registration verification pending",
    }


def steepness_verdict(hdi_lower, hdi_upper, delta_aic):
    """Registered-form §21.3; descriptive logistic slopes are never accepted."""
    lo, hi, aic = (
        finite(hdi_lower, "HDI lower"),
        finite(hdi_upper, "HDI upper"),
        finite(delta_aic, "delta AIC"),
    )
    if lo < 0 or hi < lo:
        raise ValueError("invalid Weibull shape interval")
    interval_for, interval_against = lo >= 10, hi < 5
    model_for, model_against = aic > 10, aic < -10
    if (interval_for and model_against) or (interval_against and model_for):
        verdict = "indeterminate"
    elif interval_for and model_for:
        verdict = "confirmed"
    elif interval_against or model_against:
        verdict = "evidence_against"
    else:
        verdict = "indeterminate"
    return dict(
        verdict=verdict,
        estimand="Weibull shape k on linear contrast",
        status="exploratory",
        registration_verified=False,
        replication_region=5 <= hi and lo < 10,
    )


def recovery_summary(true_values, recovered_values, parameter_ranges):
    """Publish range-scaled errors and correlations; never treat failure as refutation."""
    import numpy as np

    truth, recovered = np.asarray(true_values, dtype=float), np.asarray(
        recovered_values, dtype=float
    )
    spans = np.asarray(parameter_ranges, dtype=float)
    if (
        truth.ndim != 2
        or truth.shape != recovered.shape
        or truth.shape[0] < 3
        or spans.shape != (truth.shape[1],)
    ):
        raise ValueError(
            "need matching (simulations, parameters) arrays and range widths"
        )
    if (
        not np.all(np.isfinite(truth))
        or not np.all(np.isfinite(recovered))
        or not np.all(np.isfinite(spans))
        or np.any(spans <= 0)
    ):
        raise ValueError("nonfinite recovery data or invalid range")
    correlations = [
        float(np.corrcoef(x, y)[0, 1]) if np.std(x) > 0 and np.std(y) > 0 else None
        for x, y in zip(truth.T, recovered.T)
    ]
    error = float(np.median(np.abs(truth - recovered) / spans))
    return dict(
        pearson_r=correlations,
        median_range_scaled_error=error,
        high_target_met=all(r is not None and r > 0.85 for r in correlations),
        error_gate_met=error < 0.2,  # registered: Amendment 2, A2.5
        qualification="incomplete: SBC/profile likelihood/posterior tradeoffs/held-out report required",
        decisive_comparison_authorized=False,
        failure_is_falsification=False,
    )
