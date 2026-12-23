"""SSOT v1.2 section 24 conformance: identifiability, SDT, convergence, regressions."""

from statistics import NormalDist

import numpy as np
import pytest

from utils.apgi_kernel import CoreConfig, CoreKernel, _Estimator, hazard_probability
from utils.apgi_protocol_spec import amendment_2_changes


def _trajectory(config, steps=400, seed=7, **inputs):
    kernel = CoreKernel(config, seed)
    data = np.random.default_rng(1).normal(scale=1.5, size=(steps, 2))
    return [kernel.step(e, i, **inputs) for e, i in data]


def _assert_same_path(a, b):
    assert [r["B"] for r in a] == [r["B"] for r in b]
    for key in ("S", "theta", "B_prop"):
        np.testing.assert_allclose(
            [r[key] for r in a], [r[key] for r in b], rtol=1e-12, atol=1e-12
        )


@pytest.mark.parametrize("scale,shift", [(2.0, 0.3), (0.5, -0.1), (-1.5, 0.2)])
def test_tc08a_c_offset_and_joint_scale_are_unidentified(scale, shift):
    s, theta, gamma = np.linspace(-1, 1, 21), 0.62, 7.5
    base = gamma * (s - theta)
    rescaled = (gamma / scale) * ((scale * s + shift) - (scale * theta + shift))
    np.testing.assert_allclose(base, rescaled, atol=1e-12)


def test_tc08b_gain_marker_product_is_unidentified():
    marker, beta = 1.0, 0.5
    a = CoreConfig.op_v12(somatic=True, beta_SM=beta, g_NE=1.0)
    b = CoreConfig.op_v12(somatic=True, beta_SM=beta, g_NE=float(np.exp(beta)))
    _assert_same_path(_trajectory(a, m_hat=marker), _trajectory(b, m_hat=0.0))


def test_tc08g_eta_and_cost_value_weights_enter_only_as_products():
    weights = dict(c1=0.4, c2=0.2, v1=0.1, v2=0.3)
    a = CoreConfig.op_v12(eta_theta=0.02, **weights)
    b = CoreConfig.op_v12(eta_theta=0.08, **{k: v / 4 for k, v in weights.items()})
    _assert_same_path(_trajectory(a), _trajectory(b))


def test_tc10_somatic_product_is_clipped_once():
    kernel = CoreKernel(CoreConfig.op_v12(somatic=True, beta_SM=0.5, g_NE=1.5), 1)
    result = kernel.step(0.0, 0.0, precision_i=10.0, m_hat=-2.0)
    assert result["Pi_i_eff"] == pytest.approx(10.0 * 1.5 * np.exp(-1.0))


def test_trial_window_samples_once_and_only_when_asked():
    config = CoreConfig.op_v12(sampling_model="trial-window")
    kernel = CoreKernel(config, 3)
    before = kernel.rng.bit_generator.state
    for _ in range(50):
        result = kernel.step(5.0)
        assert result["B"] == 0 and result["event_probability"] == 0.0
    assert kernel.rng.bit_generator.state == before
    decision = kernel.step(5.0, window_decision=True)
    assert decision["event_probability"] == decision["B_prop"] > 0
    assert kernel.rng.bit_generator.state != before
    with pytest.raises(ValueError):
        CoreKernel(CoreConfig.op_v12(), 3).step(0.0, window_decision=True)


def test_new_episode_restarts_urgency():
    kernel = CoreKernel(CoreConfig.op_v12(u_max=0.3, tau_u=0.1), 1)
    for _ in range(100):
        kernel.step(0.0)
    assert kernel.ignition_readout()["u"] > 0.25
    kernel.new_episode()
    assert kernel.ignition_readout()["u"] == 0.0


def test_reference_statistics_survive_an_outlier_leaving_the_window():
    """EQ-STD-1: running sums once collapsed the variance to zero here."""
    estimator = _Estimator(0.05)
    recent = [0.1, 0.2, 0.3, 0.15, 0.25]
    for step, value in enumerate([1e9] + recent * 10):
        estimator.commit_update(value, step * 0.01, 0.0, 1.0)
    window = np.array([v for _, v in estimator.reference])
    expected = (0.5 - window.mean()) / (window.std() + 1e-8)
    assert estimator.z(0.5, 1.0) == pytest.approx(expected)


def _sdt(theta=0.62, gain_e=1.0, gain_i=1.0, trials=6000):
    """Vectorised canonical loop, one hazard read-out window per trial (section 16.1)."""
    rng = np.random.default_rng(20261223)
    dt, tau, gamma, r_max, m0 = 0.01, 0.3, 5.0, 10.0, np.sqrt(2 / np.pi)
    rates = []
    for signal in (1.5, 0.0):
        s, survive = np.zeros(trials), np.ones(trials)
        for step in range(130):
            z_e = rng.normal(size=trials) + (signal if step >= 100 else 0.0)
            z_i = rng.normal(size=trials)
            if step >= 100:  # decision uses the existing S, then accumulates
                p = 1 / (1 + np.exp(-gamma * (s - theta)))
                survive *= np.exp(-r_max * p * dt)
            drive = gain_e * (np.abs(z_e) - m0) + gain_i * (np.abs(z_i) - m0)
            s += -np.expm1(-dt / tau) * (drive - s)
        rates.append(float(np.mean(1 - survive)))
    hit, false_alarm = (NormalDist().inv_cdf(x) for x in rates)
    return hit - false_alarm, -(hit + false_alarm) / 2, rates[1]


def test_tc15_threshold_moves_criterion_not_sensitivity():
    low, high = _sdt(theta=0.35), _sdt(theta=0.80)
    assert high[1] - low[1] > 1.0
    assert abs(high[0] - low[0]) < 0.25


def test_tc15_exteroceptive_precision_moves_sensitivity():
    low, high = _sdt(gain_e=0.7), _sdt(gain_e=1.4)
    assert high[0] - low[0] > 0.5
    assert abs(high[2] - low[2]) < 0.05


def test_tc15_additive_interoceptive_precision_leaves_extero_sensitivity():
    low, high = _sdt(gain_i=0.7), _sdt(gain_i=1.4)
    assert abs(high[0] - low[0]) < 0.15


def test_tc20_timestep_refinement_converges():
    """Deterministic drive: S at t=1 s agrees across refinements (exact relaxation)."""
    ends = []
    for dt in (0.02, 0.01, 0.005):
        kernel = CoreKernel(CoreConfig.op_v12(dt=dt), 1)
        for _ in range(int(round(1 / dt))):
            kernel.step(2.0, 0.0, precision_e=1.0, precision_i=1.0)
        ends.append(kernel.S)
    assert np.ptp(ends) < 0.05 * abs(ends[-1])
    whole = hazard_probability(0.3, 10, 0.02)
    half = hazard_probability(0.3, 10, 0.01)
    assert 1 - (1 - half) ** 2 == pytest.approx(whole)


def test_amendment_2_overlay():
    assert amendment_2_changes("1.E")[0]["severity"] == "B"
    assert amendment_2_changes("1.G")[0]["severity"] == "A"
    assert amendment_2_changes("4.A")[0]["item"] == "A2.4"
    assert amendment_2_changes("9.Z") == []
