"""Executable APGI SSOT 1.2 core (§§7–11), with explicit design assumptions.

This local implementation is not an upstream registry, empirical validation or
release certificate. Legacy models remain separately named in their modules.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
import secrets
from collections import deque
from dataclasses import asdict, dataclass, fields
from functools import cached_property
from typing import Any

import numpy as np

FRAMEWORK_VERSION = "1.2"
SSOT_SHA256 = "8ddb491aa6e8e77d4834a3e13ef1c76cf0843a14bf86bf9072b85be895251b31"
EPS = 1e-8
M0 = math.sqrt(2 / math.pi)


def finite(value: float, name: str) -> float:
    if isinstance(value, (bool, str, bytes)):
        raise ValueError(f"{name} must be a finite number")
    value = float(value)
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value


def sigmoid(margin: float) -> float:
    margin = finite(margin, "margin")
    if margin >= 0:
        return 1 / (1 + math.exp(-margin))
    exp_margin = math.exp(margin)
    return exp_margin / (1 + exp_margin)


def hazard_probability(propensity: float, r_max: float, dt: float) -> float:
    propensity, r_max, dt = (
        finite(propensity, "propensity"),
        finite(r_max, "r_max"),
        finite(dt, "dt"),
    )
    if not 0 <= propensity <= 1 or r_max <= 0 or dt <= 0:
        raise ValueError("require propensity in [0,1], r_max>0 and dt>0")
    return -math.expm1(-r_max * propensity * dt)


def precision(variance: float) -> float:
    variance = finite(variance, "variance")
    if variance < 0:
        raise ValueError("variance must be nonnegative")
    return min(10.0, max(0.1, 1 / (variance + EPS)))


def drive(z_e: float, z_i: float, gain_e: float = 1.0, gain_i: float = 1.0) -> float:
    z_e, z_i, gain_e, gain_i = (
        finite(z_e, "z_e"),
        finite(z_i, "z_i"),
        finite(gain_e, "gain_e"),
        finite(gain_i, "gain_i"),
    )
    if min(gain_e, gain_i) <= 0:
        raise ValueError("relative precision gains must be positive")
    return finite(gain_e * (abs(z_e) - M0) + gain_i * (abs(z_i) - M0), "drive")


def leak_step(signal: float, instantaneous: float, dt: float, tau: float) -> float:
    signal, instantaneous = finite(signal, "S"), finite(instantaneous, "S_inst")
    dt, tau = finite(dt, "dt"), finite(tau, "tau")
    if dt <= 0 or tau <= 0:
        raise ValueError("dt and tau must be positive")
    weight = -math.expm1(-dt / tau)
    return finite((1 - weight) * signal + weight * instantaneous, "S_next")


@dataclass(frozen=True)
class CoreConfig:
    """Frozen core configuration. Unfitted coefficients are declared design values.

    Zero cost/value/reset coefficients are conservative placeholders, not fits.
    A scientific prediction needs the upstream qualified configuration/recovery.
    """

    configuration: str = "CFG-CORE"
    dt: float = 0.01
    tau_S: float = 0.3
    tau_theta: float = 20.0
    theta_0: float = 0.35
    gamma_sig: float = 7.5
    r_max: float = 10.0
    eta_theta: float = 0.0
    delta_reset: float = 0.0
    rho_retain: float = 0.3
    c1: float = 0.0
    c2: float = 0.0
    v1: float = 0.0
    v2: float = 0.0
    eta_pred_e: float = 0.0
    eta_pred_i: float = 0.0
    pibar_e: float = 1.0
    pibar_i: float = 1.0
    gamma_NE: float = 0.0
    g_NE: float = 1.0
    g_ACh: float = 1.0
    beta_DA: float = 0.0
    beta_5HT: float = 0.0
    somatic: bool = False
    beta_SM: float = 0.5
    delta_ref: float = 0.0
    tau_ref: float = 0.3
    u_max: float = 0.0
    tau_u: float = 1.0
    channel_form: str = "additive"
    sampling_model: str = "hazard"
    coupling: str = "independent channels; absent intero input is zero error"
    operating_point: str = "series-default; unfitted design"

    def __post_init__(self) -> None:
        for f in fields(self):
            value = getattr(self, f.name)
            if f.name == "somatic":
                if not isinstance(value, bool):
                    raise ValueError("somatic must be boolean")
            elif f.type in (float, "float"):
                finite(value, f.name)
        if self.configuration not in ("CFG-CORE", "CFG-CORE-R"):
            raise ValueError("unsupported configuration; CFG-FULL is not implemented")
        if not 0.2 <= self.tau_S <= 0.5 or not 10 <= self.tau_theta <= 30:
            raise ValueError("tau_S/tau_theta outside SSOT working ranges")
        if not 0.25 <= self.theta_0 <= 0.85 or not 2 <= self.gamma_sig <= 7.5:
            raise ValueError("theta_0/gamma_sig outside SSOT working ranges")
        if (
            self.r_max <= 0
            or self.dt <= 0
            or self.dt > min(self.tau_S, self.tau_theta, 5.0) / 10
        ):
            raise ValueError("invalid rate or timestep (EQ-STEP-1)")
        if not 0 <= self.rho_retain <= 1:
            raise ValueError("rho_retain must lie in [0,1]")
        if (
            min(
                self.eta_theta,
                self.delta_reset,
                self.c2,
                self.v1,
                self.v2,
                self.g_NE,
                self.g_ACh,
                self.eta_pred_e,
                self.eta_pred_i,
                self.u_max,
            )
            < 0
        ):
            raise ValueError("nonnegative coefficient required")
        if min(self.pibar_e, self.pibar_i, self.tau_u) <= 0:
            raise ValueError("positive calibration references and tau_u required")
        if max(self.eta_pred_e, self.eta_pred_i) * 10 >= 2:
            raise ValueError("prediction learning rate violates stability bound")
        if not 0.1 <= self.beta_SM <= 1.2 or not 0.2 <= self.tau_ref <= 0.5:
            raise ValueError("beta_SM/tau_ref outside working range")
        if self.configuration == "CFG-CORE" and self.delta_ref != 0:
            raise ValueError("refractory term requires CFG-CORE-R")
        if self.configuration == "CFG-CORE-R" and not 0.1 <= self.delta_ref <= 0.5:
            raise ValueError("CFG-CORE-R requires delta_ref in [.1,.5]")
        if self.channel_form not in (
            "additive",
            "normalized",
        ) or self.sampling_model not in ("hazard", "trial-window"):
            raise ValueError("unsupported channel or sampling model")
        if not self.coupling.strip():
            raise ValueError("channel coupling must be declared")

    @classmethod
    def op_v12(cls, **overrides: Any) -> CoreConfig:
        values: dict[str, Any] = dict(
            theta_0=0.62,
            gamma_sig=7.5,
            r_max=10.0,
            operating_point="OP-V12; r_max is an unfitted design value",
        )
        values.update(overrides)
        return cls(**values)

    @cached_property
    def digest(self) -> str:
        return hashlib.sha256(
            json.dumps(asdict(self), sort_keys=True, allow_nan=False).encode()
        ).hexdigest()

    @property
    def execution_name(self) -> str:
        """Reserved core names are never used for additional local extensions."""
        flags = []
        if self.somatic:
            flags.append("SM")
        if self.u_max:
            flags.append("URG")
        if self.channel_form != "additive":
            flags.append("NORM")
        if self.sampling_model != "hazard":
            flags.append("TRIAL")
        if not flags:
            return self.configuration
        if self.delta_ref:
            flags.insert(0, "R")
        return "CFG-LOCAL-" + "-".join(flags)


class _Estimator:
    """Independent causal reference window and two-step precision EMA."""

    def __init__(self, window: float):
        self.window = window
        self.mean = 0.0
        self.variance = 1.0
        self.reference: deque[tuple[float, float]] = deque()
        # Contiguous copy of the reference values. Statistics are recomputed from
        # it, never carried as running sums: add/subtract sums lose all precision
        # once a large outlier leaves the window.
        self._values = np.empty(64)
        self._start = self._end = 0

    def z(self, error: float, time: float) -> float:
        """EQ-STD-1 against samples that exclude the current one."""
        values = self._values[self._start : self._end]
        n = values.size
        mu = float(values.mean()) if n else 0.0
        sd = float(values.std()) if n > 1 else 1.0
        return finite((error - mu) / (sd + EPS), "z")

    def append_reference(self, time: float, value: float) -> None:
        if self._end == self._values.size:
            live = self._values[self._start : self._end]
            buffer = np.empty(max(64, 2 * live.size))
            buffer[: live.size] = live
            self._values, self._start, self._end = buffer, 0, live.size
        self._values[self._end] = value
        self._end += 1
        self.reference.append((time, value))

    def staged_update(self, error: float, dt: float) -> tuple[float, float]:
        alpha = -math.expm1(-dt / self.window)
        variance = finite(
            (1 - alpha) * self.variance + alpha * (error - self.mean) ** 2, "variance"
        )
        mean = finite((1 - alpha) * self.mean + alpha * error, "EMA mean")
        return mean, variance

    def commit_update(
        self, error: float, time: float, mean: float, variance: float
    ) -> None:
        self.mean, self.variance = mean, variance
        self.append_reference(time, error)
        while self.reference and self.reference[0][0] <= time - self.window:
            self.reference.popleft()
            self._start += 1

    def update(self, error: float, time: float, dt: float) -> None:
        """Apply one validated EMA/reference update (used by vector fixtures)."""
        mean, variance = self.staged_update(error, dt)
        self.commit_update(error, time, mean, variance)


class CoreKernel:
    """One owner of all core state transitions, RNG and exactly-once resets."""

    def __init__(self, config: CoreConfig | None = None, seed: int | None = None):
        self._config = config or CoreConfig.op_v12()
        if seed is None:
            seed = secrets.randbits(63)
        if not isinstance(seed, int) or isinstance(seed, bool) or seed < 0:
            raise ValueError("seed must be a nonnegative integer")
        self.seed = seed
        self.reset()

    @property
    def config(self) -> CoreConfig:
        return self._config

    def ignition_readout(
        self, *, g_NE: Any = None, beta_5HT: Any = None, dt: Any = None
    ) -> Any:
        """Inspect the current latent state without accumulating or sampling."""
        c = self.config
        ne = finite(c.g_NE if g_NE is None else g_NE, "g_NE")
        ht = finite(c.beta_5HT if beta_5HT is None else beta_5HT, "beta_5HT")
        if ne < 0:
            raise ValueError("g_NE must be nonnegative")
        if abs(c.gamma_NE) * ne > 0.5:
            ne = 0.5 / abs(c.gamma_NE)
        urgency = c.u_max * (-math.expm1(-self.episode_time / c.tau_u))
        theta_eff = finite(
            self.theta * (1 + c.gamma_NE * ne) + self.r + ht - urgency, "theta_eff"
        )
        propensity = sigmoid(finite(c.gamma_sig * (self.S - theta_eff), "margin"))
        event_probability = hazard_probability(
            propensity, c.r_max, c.dt if dt is None else dt
        )
        return dict(
            theta_eff=theta_eff,
            u=urgency,
            B_prop=propensity,
            event_probability=(
                event_probability if c.sampling_model == "hazard" else propensity
            ),
            hard_access=self.S > theta_eff,
        )

    def new_episode(self) -> None:
        """Mark a stimulus onset: restarts t_ep for urgency (EQ-URG-1) only."""
        self.episode_time = 0.0

    def reset(self) -> None:
        self.rng = np.random.Generator(np.random.PCG64(self.seed))
        self.S, self.theta, self.r, self.time = 0.0, self.config.theta_0, 0.0, 0.0
        self.xhat_e, self.xhat_i, self.B_prev, self.episode_time = 0.0, 0.0, 0, 0.0
        self.e = _Estimator(5.0)
        self.i = _Estimator(10.0)
        self.steps = self.events = self.clamped_steps = self.floor_steps = 0
        self.last: dict[str, Any] = {}

    def step(
        self,
        observed_e: float,
        observed_i: float = 0.0,
        *,
        predicted_e: float | None = None,
        predicted_i: float | None = None,
        precision_e: float | None = None,
        precision_i: float | None = None,
        m_hat: float = 0.0,
        dt: float | None = None,
        g_NE: float | None = None,
        g_ACh: float | None = None,
        beta_DA: float | None = None,
        beta_5HT: float | None = None,
        window_decision: bool = False,
    ) -> dict[str, Any]:
        """SSOT §10. Validate/compute candidates before committing state or RNG.

        Under the trial-window sampling model (§9.1) ignition is drawn once per
        window, with probability B_t, on the single step that the caller marks
        with ``window_decision=True``. All other steps draw nothing.
        """
        c = self.config
        if type(window_decision) is not bool:
            raise ValueError("window_decision must be boolean")
        if window_decision and c.sampling_model != "trial-window":
            raise ValueError("window_decision requires the trial-window model")
        dt = finite(c.dt if dt is None else dt, "dt")
        if not 0 < dt <= min(c.tau_S, c.tau_theta, 5.0) / 10:
            raise ValueError("dt violates EQ-STEP-1")
        observed_e, observed_i = finite(observed_e, "observed_e"), finite(
            observed_i, "observed_i"
        )
        pred_e = (
            self.xhat_e if predicted_e is None else finite(predicted_e, "predicted_e")
        )
        pred_i = (
            self.xhat_i if predicted_i is None else finite(predicted_i, "predicted_i")
        )
        m_hat = finite(m_hat, "m_hat")
        if not -2 <= m_hat <= 2:
            raise ValueError("m_hat outside [-2,2]")
        ne = finite(c.g_NE if g_NE is None else g_NE, "g_NE")
        ach = finite(c.g_ACh if g_ACh is None else g_ACh, "g_ACh")
        da = finite(c.beta_DA if beta_DA is None else beta_DA, "beta_DA")
        ht = finite(c.beta_5HT if beta_5HT is None else beta_5HT, "beta_5HT")
        if min(ne, ach) < 0:
            raise ValueError("gains must be nonnegative")
        clamp_count = 0

        def clamp(value: float) -> float:
            nonlocal clamp_count
            finite(value, "precision")
            result = min(10.0, max(0.1, value))
            clamp_count += result != value
            return result

        # 1–6: prior-only references; separate EMA variances; common NE clamp.
        eps_e, eps_i = finite(observed_e - pred_e, "eps_e"), finite(
            observed_i - pred_i, "eps_i"
        )
        z_e, z_i = self.e.z(eps_e, self.time), self.i.z(eps_i, self.time)
        pe = (
            clamp(1 / (self.e.variance + EPS))
            if precision_e is None
            else clamp(finite(precision_e, "precision_e"))
        )
        pi = (
            clamp(1 / (self.i.variance + EPS))
            if precision_i is None
            else clamp(finite(precision_i, "precision_i"))
        )
        if (
            precision_e is not None
            and precision_e <= 0
            or precision_i is not None
            and precision_i <= 0
        ):
            raise ValueError("supplied precisions must be positive")
        if abs(c.gamma_NE) * ne > 0.5:
            ne = 0.5 / abs(c.gamma_NE)
        pe_eff = clamp(ach * pe)
        # EQ-PREC-SM-1 is a single clip of the whole product.
        marker_gain = math.exp(c.beta_SM * m_hat) if c.somatic else 1.0
        pi_eff = clamp(ne * pi * marker_gain)
        zeff_i = finite(z_i + da, "z_i_eff")
        ge, gi = pe_eff / c.pibar_e, pi_eff / c.pibar_i
        if c.channel_form == "normalized":
            ge, gi = 2 * ge / (ge + gi), 2 * gi / (ge + gi)
        instantaneous = drive(z_e, zeff_i, ge, gi)
        # 7–9: readout only; ignition uses existing S, not the new drive.
        readout = self.ignition_readout(g_NE=ne, beta_5HT=ht, dt=dt)
        urgency, theta_eff = readout["u"], readout["theta_eff"]
        propensity, event_p = readout["B_prop"], readout["event_probability"]
        sampled = c.sampling_model == "hazard" or window_decision
        if not sampled:
            event_p = 0.0
        # Stage every deterministic calculation before taking the RNG draw.
        cost = finite(c.c1 * self.S + c.c2 * self.B_prev, "C")
        value = finite(c.v1 * abs(z_e) + c.v2 * abs(zeff_i), "V")
        candidates = []
        for event in (0, 1):
            candidate = (
                self.theta + c.eta_theta * (cost - value) + c.delta_reset * event
            )
            theta_raw = finite(
                c.theta_0 + (candidate - c.theta_0) * math.exp(-dt / c.tau_theta),
                "theta_next",
            )
            r_next = finite(
                self.r * math.exp(-dt / c.tau_ref) + c.delta_ref * event, "r_next"
            )
            s_reset = self.S * c.rho_retain if event else self.S
            s_next = leak_step(s_reset, instantaneous, dt, c.tau_S)
            candidates.append(
                (max(0.0, theta_raw), theta_raw < 0, r_next, s_next, s_reset)
            )
        next_e_mean, next_e_variance = self.e.staged_update(eps_e, dt)
        next_i_mean, next_i_variance = self.i.staged_update(eps_i, dt)
        xhat_e = finite(pred_e + c.eta_pred_e * pe * eps_e, "prediction_e")
        xhat_i = finite(pred_i + c.eta_pred_i * pi * eps_i, "prediction_i")
        next_time = finite(self.time + dt, "time")
        event = int(self.rng.random() < event_p) if sampled else 0
        theta, floored, refractory, signal, s_reset = candidates[event]
        result = dict(
            time=self.time,
            dt=dt,
            S_pre=self.S,
            S_reset=s_reset,
            S=signal,
            S_inst=instantaneous,
            theta_pre=self.theta,
            theta=theta,
            theta_eff=theta_eff,
            hard_access=self.S > theta_eff,
            effective_threshold=theta_eff,
            B_prop=propensity,
            P_ignition=propensity,
            ignition_prob=propensity,
            event_probability=event_p,
            B=event,
            ignited=bool(event),
            ignition=bool(event),
            r_pre=self.r,
            r=refractory,
            u=urgency,
            C=cost,
            V=value,
            eps_e=eps_e,
            eps_i=eps_i,
            z_e=z_e,
            z_i=z_i,
            z_i_eff=zeff_i,
            Pi_e=pe,
            Pi_i=pi,
            Pi_e_eff=pe_eff,
            Pi_i_eff=pi_eff,
            Pi_e_rel=ge,
            Pi_i_rel=gi,
            g_NE=ne,
            M=m_hat if c.somatic else 0.0,
            precision_clamped=bool(clamp_count),
            theta_floored=floored,
            config_hash=c.digest,
            framework_version=FRAMEWORK_VERSION,
            configuration=c.execution_name,
            seed=self.seed,
            units="AU",
            status="exploratory",
            measurement_status="simulation_only",
        )
        previous_time = self.time
        self.S, self.theta, self.r, self.time = signal, theta, refractory, next_time
        self.e.commit_update(eps_e, previous_time, next_e_mean, next_e_variance)
        self.i.commit_update(eps_i, previous_time, next_i_mean, next_i_variance)
        self.xhat_e, self.xhat_i = xhat_e, xhat_i
        self.B_prev = event
        self.episode_time = 0.0 if event else self.episode_time + dt
        self.steps += 1
        self.events += event
        self.clamped_steps += bool(clamp_count)
        self.floor_steps += floored
        self.last = result
        return dict(result)

    def summary(self) -> dict[str, Any]:
        c = self.config
        floor = sigmoid(-c.gamma_sig * c.theta_0)
        return dict(
            framework_version=FRAMEWORK_VERSION,
            configuration=c.execution_name,
            config_hash=c.digest,
            seed=self.seed,
            rng_algorithm="PCG64",
            operating_point=c.operating_point,
            rate_fit_status="unfitted design",
            gamma_theta_product=c.gamma_sig * c.theta_0,
            soft_floor=floor,
            baseline_hazard_before_noise=c.r_max * floor,
            event_rate_per_second=self.events / self.time if self.time else 0.0,
            event_fraction=self.events / self.steps if self.steps else 0.0,
            elapsed_seconds=self.time,
            steps=self.steps,
            events=self.events,
            precision_clamp_fraction=(
                self.clamped_steps / self.steps if self.steps else 0.0
            ),
            threshold_floor_fraction=(
                self.floor_steps / self.steps if self.steps else 0.0
            ),
            status="exploratory",
            empirical_validation=False,
            source_ssot_sha256=SSOT_SHA256,
            upstream_registry_verified=False,
        )

    def checkpoint(self) -> dict[str, Any]:
        """JSON-compatible full state; no summary can substitute for this record."""
        return dict(
            schema_version="apgi-checkpoint/1.2",
            config_hash=self.config.digest,
            config=asdict(self.config),
            seed=self.seed,
            rng=copy.deepcopy(self.rng.bit_generator.state),
            state={
                k: getattr(self, k)
                for k in (
                    "S",
                    "theta",
                    "r",
                    "time",
                    "xhat_e",
                    "xhat_i",
                    "B_prev",
                    "episode_time",
                    "steps",
                    "events",
                    "clamped_steps",
                    "floor_steps",
                )
            },
            estimators={
                name: dict(
                    mean=est.mean, variance=est.variance, reference=list(est.reference)
                )
                for name, est in (("e", self.e), ("i", self.i))
            },
            last=copy.deepcopy(self.last),
        )

    def restore(self, checkpoint: dict[str, Any]) -> None:
        """Validate on a new kernel first, so invalid restore is atomic."""
        json.dumps(checkpoint, allow_nan=False)
        if (
            checkpoint.get("schema_version") != "apgi-checkpoint/1.2"
            or checkpoint.get("config_hash") != self.config.digest
            or checkpoint.get("config") != asdict(self.config)
        ):
            raise ValueError("checkpoint configuration mismatch")
        candidate = CoreKernel(self.config, checkpoint["seed"])
        expected = candidate.checkpoint()["state"]
        if set(checkpoint["state"]) != set(expected):
            raise ValueError("incomplete checkpoint state")
        for key, value in checkpoint["state"].items():
            finite(value, key)
            if key in (
                "steps",
                "events",
                "clamped_steps",
                "floor_steps",
                "B_prev",
            ) and (type(value) is not int or value < 0):
                raise ValueError("invalid checkpoint counter")
            setattr(candidate, key, value)
        if (
            candidate.B_prev not in (0, 1)
            or min(candidate.theta, candidate.r, candidate.time, candidate.episode_time)
            < 0
        ):
            raise ValueError("invalid checkpoint state")
        if (
            max(candidate.events, candidate.clamped_steps, candidate.floor_steps)
            > candidate.steps
        ):
            raise ValueError("invalid checkpoint counts")
        for name in ("e", "i"):
            record = checkpoint["estimators"][name]
            estimator = getattr(candidate, name)
            estimator.mean = finite(record["mean"], "EMA mean")
            estimator.variance = finite(record["variance"], "EMA variance")
            if estimator.variance < 0:
                raise ValueError("negative checkpoint variance")
            previous = -math.inf
            for time, value in record["reference"]:
                time, value = finite(time, "reference time"), finite(
                    value, "reference value"
                )
                if not previous < time < candidate.time or time < 0:
                    raise ValueError("invalid reference history")
                estimator.append_reference(time, value)
                previous = time
        candidate.rng.bit_generator.state = checkpoint["rng"]
        candidate.last = copy.deepcopy(checkpoint["last"])
        self.__dict__.update(candidate.__dict__)


def report_probability(
    propensities: list[float],
    dt: float,
    r_max: float,
    guess: float = 0.0,
    lapse: float = 0.0,
) -> float:
    """EQ-OBS-1/2; report likelihood is distinct from latent events."""
    guess, lapse = finite(guess, "guess"), finite(lapse, "lapse")
    if not 0 <= guess <= 1 or not 0 <= lapse <= 0.05 or guess + lapse > 1:
        raise ValueError("invalid observation guess/lapse")
    hazard_probability(0.0, r_max, dt)
    for p in propensities:
        hazard_probability(p, r_max, dt)
    hit = -math.expm1(-finite(r_max, "r_max") * finite(dt, "dt") * sum(propensities))
    return guess + (1 - guess - lapse) * hit
