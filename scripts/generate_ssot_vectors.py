"""Generate local independent Decimal fixtures at 60 significant digits.

These regression vectors are not the unavailable apgi-lean release bundle.
"""

import json
from decimal import Decimal, localcontext
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "utils" / "ssot" / "local-vectors.json"


def generate():
    rows = []
    with localcontext() as ctx:
        ctx.prec = 60
        D = Decimal
        pi = D("3.14159265358979323846264338327950288419716939937510582097494459")
        m0 = (D(2) / pi).sqrt()
        for z_e, z_i, ge, gi in ((0, 0, 1, 1), (1, -1, 1, 1), (-2, 3, 2, 0.5)):
            expected = D(str(ge)) * (abs(D(str(z_e))) - m0) + D(str(gi)) * (
                abs(D(str(z_i))) - m0
            )
            rows.append(
                dict(family="drive", inputs=[z_e, z_i, ge, gi], expected=str(expected))
            )
        for s, x, dt, tau in (
            (0, -1, 0.01, 0.3),
            (-0.2, 0.8, 0.005, 0.3),
            (2, 0, 0.02, 0.5),
        ):
            decay = (-D(str(dt)) / D(str(tau))).exp()
            rows.append(
                dict(
                    family="leak",
                    inputs=[s, x, dt, tau],
                    expected=str(decay * D(str(s)) + (1 - decay) * D(str(x))),
                )
            )
        for p, rate, dt in (
            (0.5, 10, 0.01),
            (0.01, 10, 0.005),
            (0, 10, 0.01),
            (1, 10, 0.001),
        ):
            rows.append(
                dict(
                    family="hazard",
                    inputs=[p, rate, dt],
                    expected=str(1 - (-D(str(rate)) * D(str(p)) * D(str(dt))).exp()),
                )
            )
        for margin in (-4.65, 0, 4.65):
            rows.append(
                dict(
                    family="sigmoid",
                    inputs=[margin],
                    expected=str(1 / (1 + (-D(str(margin))).exp())),
                )
            )
        for theta, cost, value, eta, delta, event, dt, tau in (
            (0.62, 0.2, 0.1, 0.01, 0.1, 1, 0.01, 20),
            (0.62, -1, 0.5, 0.1, 0, 0, 0.01, 20),
            (0, -2, 1, 1, 0, 0, 0.01, 20),
        ):
            prime = (
                D(str(theta))
                + D(str(eta)) * (D(str(cost)) - D(str(value)))
                + D(str(delta)) * event
            )
            result = max(
                D(0), D(".62") + (prime - D(".62")) * (-D(str(dt)) / D(str(tau))).exp()
            )
            rows.append(
                dict(
                    family="threshold",
                    inputs=dict(
                        theta=theta,
                        C=cost,
                        V=value,
                        eta=eta,
                        delta=delta,
                        event=event,
                        dt=dt,
                        tau=tau,
                        theta0=0.62,
                    ),
                    expected=str(result),
                )
            )
        for old_mu, old_var, error, dt, window in (
            (0, 1, 2, 0.01, 5),
            (0.3, 0.8, -1, 0.005, 10),
        ):
            alpha = 1 - (-D(str(dt)) / D(str(window))).exp()
            mu = (1 - alpha) * D(str(old_mu)) + alpha * D(str(error))
            var = (1 - alpha) * D(str(old_var)) + alpha * (
                D(str(error)) - D(str(old_mu))
            ) ** 2
            rows.append(
                dict(
                    family="ema",
                    inputs=[old_mu, old_var, error, dt, window],
                    expected=[str(mu), str(var)],
                )
            )
        for baseline, beta, marker in ((1, 0.5, 0), (1, 0.5, 2), (9, 1.2, 2)):
            result = min(
                D(10),
                max(D(".1"), D(str(baseline)) * (D(str(beta)) * D(str(marker))).exp()),
            )
            rows.append(
                dict(
                    family="somatic",
                    inputs=[baseline, beta, marker],
                    expected=str(result),
                )
            )
    return {
        "schema_version": "apgi-local-vectors/1.2",
        "precision_digits": 60,
        "authoritative_upstream_bundle": False,
        "source": "Uploaded SSOT 1.2 equations; independent local Decimal evaluation",
        "relative_tolerance": 1e-9,
        "absolute_tolerance": 1e-12,
        "vectors": rows,
    }


if __name__ == "__main__":
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(json.dumps(generate(), indent=2) + "\n")
    print(f"wrote {DEST.relative_to(ROOT)}")
