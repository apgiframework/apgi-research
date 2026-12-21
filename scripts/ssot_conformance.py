"""Run local SSOT checks and report external release blockers without hiding them."""

import argparse
import hashlib
import json
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from utils.apgi_evidence import run_identity, source_identity
from utils.apgi_kernel import CoreConfig

BLOCKERS = {
    "upstream_registry": "Pinned apgi-lean registry and release-manifest required",
    "upstream_golden_vectors": "Authoritative 50-digit vector/trajectory bundle required; local fixtures are not a substitute",
    "osf_amendment": "Locked registration and actual Amendment 2 artifact/DOI verification required",
    "lean_axiom_audit": "Pinned lake --wfail, theorem preconditions and axiom report required (TC-22/23)",
    "production_pins": "Exact implementation/validation commits and test_production evidence required (TC-24)",
    "parameter_recovery": "Intended-range TC-08a–g recovery, likelihood and comparator qualification required",
    "release_decisions": "Named commit-specific release decisions and applicable source blocker closures required",
    "instrument_scope": "Real instrument/form acceptance or an approved core-only applicability profile required",
}


def generated_records():
    return {
        "record_version": "apgi-local-configurations/1.2",
        "source": source_identity(),
        "upstream_authoritative": False,
        "configurations": [
            {
                "values": asdict(c),
                "sha256": c.digest,
                "qualification": "local tested, not release qualified",
            }
            for c in (
                CoreConfig(),
                CoreConfig.op_v12(),
                CoreConfig.op_v12(configuration="CFG-CORE-R", delta_ref=0.2),
            )
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=ROOT / "test_reports/ssot-v1.2.json"
    )
    parser.add_argument("--release", action="store_true")
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args(argv)
    path = ROOT / "utils/ssot/configurations.json"
    records = generated_records()
    if args.generate:
        path.write_text(json.dumps(records, indent=2, allow_nan=False) + "\n")
        return 0
    drift = not path.exists() or json.loads(path.read_text()) != records
    args.output.parent.mkdir(parents=True, exist_ok=True)
    junit = args.output.with_suffix(".xml")
    log = args.output.with_suffix(".log")
    command = [
        sys.executable,
        "-m",
        "pytest",
        "--noconftest",
        "-o",
        "addopts=",
        "-q",
        "-p",
        "no:cacheprovider",
        *[
            str(p.relative_to(ROOT))
            for p in sorted((ROOT / "tests").glob("test_ssot*.py"))
        ],
        f"--junitxml={junit.resolve()}",
    ]
    process = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
    log.write_text(process.stdout + process.stderr)
    report = dict(
        run_identity(),
        schema_version="apgi-local-conformance/1.2",
        local_tests="PASS" if process.returncode == 0 else "FAIL",
        generated_configuration_drift=drift,
        tests_command=command,
        junit_sha256=(
            hashlib.sha256(junit.read_bytes()).hexdigest() if junit.exists() else None
        ),
        local_fixtures="60-digit independent regression fixtures; not the upstream release vectors",
        release_qualified=False,
        release_blockers=BLOCKERS,
        tc_scope={
            f"TC-{n:02d}": "partial local evidence; see JUnit and implementation status"
            for n in range(1, 27)
        },
    )
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print(process.stdout)
    print(f'Local tests: {report["local_tests"]}; generated drift: {drift}')
    print(f"Release qualification: BLOCKED ({len(BLOCKERS)} evidence groups)")
    print(f"Report: {args.output}")
    return int(process.returncode != 0 or drift or args.release)


if __name__ == "__main__":
    raise SystemExit(main())
