"""Compatibility adapters to the single SSOT 1.2 execution kernel."""

from collections import deque
from dataclasses import asdict
from typing import Any

import numpy as np

from utils.apgi_kernel import CoreConfig, CoreKernel, drive, finite, precision, sigmoid


class CanonicalPrecisionStatistics:
    """Precision EMA diagnostics; never also a reference z-score estimator."""

    def __init__(self, window: Any = 5.0) -> None:
        from utils.apgi_kernel import _Estimator

        window = finite(window, "window")
        if window <= 0:
            raise ValueError("window must be positive")
        self.estimator = _Estimator(window)
        self.time = 0.0

    def update(self, error: Any, dt: Any = 0.01) -> Any:
        error, dt = finite(error, "error"), finite(dt, "dt")
        if dt <= 0:
            raise ValueError("dt must be positive")
        self.estimator.update(error, self.time, dt)
        self.time += dt
        return self.estimator.mean, float(np.sqrt(self.estimator.variance))

    def reset(self) -> None:
        self.estimator = type(self.estimator)(self.estimator.window)
        self.time = 0.0


def config_from_parameters(params: Any = None) -> CoreConfig:
    if isinstance(params, CoreConfig):
        return params
    if params is None:
        return CoreConfig.op_v12()
    # beta is a legacy linear/sigmoid weight, never exponential beta_SM.
    # Noise, domain thresholds and legacy feedback coefficients are inactive.
    return CoreConfig(
        tau_S=params.tau_S,
        tau_theta=params.tau_theta,
        theta_0=params.theta_0,
        gamma_sig=params.alpha,
        rho_retain=1 - params.rho,
        operating_point="explicit adapter design; not a fitted prediction",
    )


class CanonicalDynamics:
    """The old dynamics interface, executed by CoreKernel with no hidden coupling."""

    def __init__(
        self,
        params: Any = None,
        *,
        config: CoreConfig | None = None,
        seed: int | None = None,
    ):
        self.params = params
        self.kernel = CoreKernel(config or config_from_parameters(params), seed)
        self.S_history: deque = deque(maxlen=10000)
        self.theta_history: deque = deque(maxlen=10000)
        self.M_history: deque = deque(maxlen=10000)
        self.ignition_history: deque = deque(maxlen=10000)
        self._cost_integral = 0.0
        self.M = 0.0

    @property
    def S(self) -> float:
        return float(self.kernel.S)

    @S.setter
    def S(self, value: Any) -> None:
        self.kernel.S = finite(value, "S")

    @property
    def theta(self) -> float:
        return float(self.kernel.theta)

    @theta.setter
    def theta(self, value: Any) -> None:
        value = finite(value, "theta")
        if value < 0:
            raise ValueError("theta must be nonnegative")
        self.kernel.theta = value

    @property
    def rng(self) -> Any:
        return self.kernel.rng

    def checkpoint(self) -> Any:
        return {
            "kernel": self.kernel.checkpoint(),
            "cost_integral": self._cost_integral,
            "histories": [
                list(h)
                for h in (
                    self.S_history,
                    self.theta_history,
                    self.M_history,
                    self.ignition_history,
                )
            ],
        }

    def restore(self, record: Any) -> None:
        # Validate ancillary state before restoring the kernel.
        cost = finite(record["cost_integral"], "cost integral")
        histories = record["histories"]
        if len(histories) != 4 or any(not isinstance(h, list) for h in histories):
            raise ValueError("invalid adapter checkpoint histories")
        self.kernel.restore(record["kernel"])
        for target, source in zip(
            (self.S_history, self.theta_history, self.M_history, self.ignition_history),
            histories,
        ):
            target.clear()
            target.extend(source)
        self._cost_integral = cost
        self.M = self.kernel.last.get("M", 0.0)

    def step(
        self,
        prediction_error_ext: float,
        prediction_error_int: float,
        precision_ext: float | None = None,
        precision_int_baseline: float | None = None,
        dt: float | None = None,
        **modulators: Any,
    ) -> dict:
        result = self.kernel.step(
            prediction_error_ext,
            prediction_error_int,
            predicted_e=0.0,
            predicted_i=0.0,
            precision_e=precision_ext,
            precision_i=precision_int_baseline,
            dt=dt,
            **modulators,
        )
        self.S_history.append(result["S"])
        self.theta_history.append(result["theta"])
        self.M_history.append(result["M"])
        self.ignition_history.append(result["ignited"])
        self._cost_integral += result["C"] * result["dt"]
        self.M = result["M"]
        return result

    def reset(self) -> None:
        self.kernel.reset()
        for history in (
            self.S_history,
            self.theta_history,
            self.M_history,
            self.ignition_history,
        ):
            history.clear()
        self._cost_integral = self.M = 0.0

    def get_metabolic_cost(self) -> Any:
        """Algorithmic cost deviation integral, never calibrated energy."""
        return self._cost_integral

    def get_ignition_rate(self) -> Any:
        """Legacy summary field is a fraction; event_rate_per_second is separate."""
        return self.kernel.summary()["event_fraction"]

    def get_summary(self) -> Any:
        return dict(
            self.kernel.summary(),
            mean_surprise=float(np.mean(self.S_history)) if self.S_history else 0.0,
            mean_threshold=(
                float(np.mean(self.theta_history)) if self.theta_history else self.theta
            ),
            mean_somatic_marker=(
                float(np.mean(self.M_history)) if self.M_history else 0.0
            ),
            ignition_rate=self.get_ignition_rate(),
            metabolic_cost=self.get_metabolic_cost(),
            final_surprise=self.S,
            final_threshold=self.theta,
            final_somatic_marker=self.M,
            parameter_manifest=asdict(self.kernel.config),
            inactive_legacy_parameters=[
                "beta",
                "gamma_M",
                "lambda_S",
                "sigma_S",
                "sigma_theta",
                "sigma_M",
                "theta_survival",
                "theta_neutral",
            ],
        )


class CanonicalEquations:
    """Stateless v1.2 helpers. Inputs to drive are standardized errors and gains."""

    prediction_error = staticmethod(
        lambda observed, predicted: finite(
            finite(observed, "observed") - finite(predicted, "predicted"), "error"
        )
    )
    precision = staticmethod(precision)
    accumulated_signal = staticmethod(
        lambda Pi_e, eps_e, Pi_i_eff, eps_i: drive(eps_e, eps_i, Pi_e, Pi_i_eff)
    )
    ignition_probability = staticmethod(
        lambda S, theta, alpha: sigmoid(
            finite(alpha, "gamma_sig") * (finite(S, "S") - finite(theta, "theta_eff"))
        )
    )
