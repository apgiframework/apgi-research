"""Reproducible synthetic core/null run, without claiming study qualification."""

import argparse
from dataclasses import asdict
from typing import Any

import numpy as np

from utils.apgi_kernel import CoreConfig, CoreKernel
from utils.results_io import save_results


def simulate_null(steps: Any = 1000, seed: Any = 42, config: Any = None) -> Any:
    if type(steps) is not int or steps < 1:
        raise ValueError("steps must be a positive integer")
    config = config or CoreConfig.op_v12()
    kernel = CoreKernel(config, seed)
    input_seed = seed + 1
    inputs = np.random.Generator(np.random.PCG64(input_seed)).normal(size=(steps, 2))
    trace = [kernel.step(e, i, predicted_e=0.0, predicted_i=0.0) for e, i in inputs]
    return dict(
        summary=kernel.summary(),
        parameter_manifest=asdict(config),
        input_model="stimulus-free independent standard Gaussian errors",
        input_seed=input_seed,
        input_rng="PCG64",
        mean_instantaneous_drive=float(np.mean([r["S_inst"] for r in trace])),
        stimulus_free_event_rate=kernel.summary()["event_rate_per_second"],
        trace=trace,
        status="exploratory",
        units="AU",
        note="Finite-run rate includes noise and adaptation; not an empirical prediction or a fitted rate.",
    )


def main(argv: Any = None) -> Any:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--refractory", action="store_true")
    parser.add_argument("--output")
    args = parser.parse_args(argv)
    config = CoreConfig.op_v12(
        dt=args.dt,
        configuration="CFG-CORE-R" if args.refractory else "CFG-CORE",
        delta_ref=0.2 if args.refractory else 0.0,
    )
    result = simulate_null(args.steps, args.seed, config)
    if args.output:
        save_results(args.output, {"synthetic_null": result})
    print(
        f'APGI {result["summary"]["framework_version"]} {config.configuration}; exploratory synthetic null'
    )
    print(
        f"Configuration: {config.digest}; PCG64 seed={args.seed}; input seed={args.seed+1}"
    )
    print(
        f'gamma*theta0={result["summary"]["gamma_theta_product"]:.6f}; soft floor={result["summary"]["soft_floor"]:.8f}'
    )
    print(
        f'Mean S_inst={result["mean_instantaneous_drive"]:.6f} AU; realized null event rate={result["stimulus_free_event_rate"]:.6f}/s'
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
