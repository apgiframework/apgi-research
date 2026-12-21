"""Inventory exact candidate wheel/evidence bytes; never issue a certificate."""

import argparse
import hashlib
import json
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def build(wheel, evidence):
    wheel = Path(wheel).resolve()
    with zipfile.ZipFile(wheel) as archive:
        contents = {
            name: hashlib.sha256(archive.read(name)).hexdigest()
            for name in archive.namelist()
            if not name.endswith("/")
        }
        protocol_manifest = json.loads(archive.read("protocols/MANIFEST.json"))
        for entry in protocol_manifest["files"]:
            key = "protocols/" + entry["path"]
            if contents.get(key) != entry["sha256"]:
                raise ValueError(
                    "wheel protocol payload differs from immutable lock: " + key
                )
    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    dirty = bool(
        subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout
    )
    return dict(
        schema_version="apgi-candidate-inventory/1.2",
        candidate_commit=commit,
        working_tree_dirty=dirty,
        wheel_name=wheel.name,
        wheel_sha256=digest(wheel),
        wheel_contents=contents,
        scientific_lock_sha256=digest(ROOT / "requirements-ssot.lock"),
        pinned_source_sha256=digest(
            ROOT / "utils/ssot/APGI-Single-Source-of-Truth-v1.2.md"
        ),
        local_vectors_sha256=digest(ROOT / "utils/ssot/local-vectors.json"),
        local_configurations_sha256=digest(ROOT / "utils/ssot/configurations.json"),
        protocol_export_version=protocol_manifest["release"],
        evidence={str(Path(path).resolve()): digest(path) for path in evidence},
        software_license="MIT",
        source_records_license="CC-BY-4.0",
        data_license="synthetic exploratory artifacts; no participant publication authorization",
        release_qualified=False,
        note="Inventory binds bytes only. Dirty source, missing scientific evidence and named gate decisions still block release.",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wheel", type=Path)
    parser.add_argument("--evidence", action="append", default=[])
    parser.add_argument(
        "--output", type=Path, default=ROOT / "test_reports/candidate-manifest.json"
    )
    args = parser.parse_args()
    result = build(args.wheel, args.evidence)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote candidate inventory: {args.output}; release_qualified=False")


if __name__ == "__main__":
    main()
