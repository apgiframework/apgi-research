"""Independent local 60-digit fixtures, separately identified from upstream."""

import importlib.util
import json
from dataclasses import replace
from pathlib import Path

import pytest

from utils.apgi_kernel import (
    CoreConfig,
    CoreKernel,
    _Estimator,
    drive,
    hazard_probability,
    leak_step,
    sigmoid,
)

ROOT = Path(__file__).resolve().parents[1]
VECTORS = json.loads((ROOT / "utils/ssot/local-vectors.json").read_text())


@pytest.mark.parametrize("vector", VECTORS["vectors"])
def test_local_vector(vector):
    inputs, family = vector["inputs"], vector["family"]
    if family in ("drive", "hazard", "leak", "sigmoid"):
        result = {
            "drive": drive,
            "hazard": hazard_probability,
            "leak": leak_step,
            "sigmoid": sigmoid,
        }[family](*inputs)
    elif family == "ema":
        mu, var, error, dt, window = inputs
        estimator = _Estimator(window)
        estimator.mean, estimator.variance = mu, var
        estimator.update(error, 0.0, dt)
        result = [estimator.mean, estimator.variance]
    elif family == "somatic":
        baseline, beta, marker = inputs
        kernel = CoreKernel(CoreConfig.op_v12(somatic=True, beta_SM=beta), seed=1)
        result = kernel.step(0.0, 0.0, precision_i=baseline, m_hat=marker)["Pi_i_eff"]
    else:
        cfg = replace(
            CoreConfig.op_v12(),
            eta_theta=inputs["eta"],
            delta_reset=inputs["delta"],
            dt=inputs["dt"],
            tau_theta=inputs["tau"],
            c1=0.0,
            v1=0.0,
        )
        # The fixed seeds select known event/non-event draws without replacing
        # or forcing the production sampler. Configure C/V before kernel creation.
        signal = 100.0 if inputs["event"] else -100.0
        cfg = replace(cfg, c1=inputs["C"] / signal, v1=inputs["V"])
        kernel = CoreKernel(cfg, seed=3 if inputs["event"] else 1)
        kernel.theta, kernel.S = inputs["theta"], signal
        row = kernel.step(
            1.0 + 1e-8, 0.0, precision_e=1.0, precision_i=1.0, dt=inputs["dt"]
        )
        assert row["B"] == inputs["event"]
        result = row["theta"]
    expected = vector["expected"]
    if isinstance(expected, list):
        expected = [float(x) for x in expected]
    else:
        expected = float(expected)
    assert result == pytest.approx(expected, rel=1e-9, abs=1e-12)


def test_generated_vectors_have_no_drift():
    spec = importlib.util.spec_from_file_location(
        "local_vectors", ROOT / "scripts/generate_ssot_vectors.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.generate() == VECTORS
