"""Versioned local run identity and source verification; no certification claims."""

import hashlib
import json
import platform
import subprocess
from importlib import metadata
from pathlib import Path
from typing import Any

from utils.apgi_kernel import SSOT_SHA256


def source_identity() -> Any:
    path = Path(__file__).with_name("ssot") / "APGI-Single-Source-of-Truth-v1.2.md"
    manifest = json.loads((path.parent / "source-manifest.json").read_text())
    entries = [row for row in manifest["sources"] if row.get("id") == "SRC-SSOT-V12D"]
    if (
        len(entries) != 1
        or entries[0].get("sha256") != SSOT_SHA256
        or entries[0].get("local_file") != path.name
    ):
        raise ValueError("local source manifest does not match the pinned SSOT")
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != SSOT_SHA256:
        raise ValueError("pinned SSOT source has changed")
    return dict(
        framework_version="1.2",
        ssot_sha256=actual,
        source_status="uploaded document pinned locally",
        upstream_registry_verified=False,
        registration_verified=False,
    )


def run_identity() -> Any:
    from utils.apgi_version import get_version

    root = Path(__file__).resolve().parents[1]
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
        dirty = bool(
            subprocess.run(
                ["git", "status", "--porcelain"],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout
        )
    except (OSError, subprocess.SubprocessError):
        commit, dirty = None, None
    dependencies: dict[str, str | None] = {}
    for name in ("numpy", "scipy"):
        try:
            dependencies[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            dependencies[name] = None
    return dict(
        source_identity(),
        application_version=get_version(),
        software_commit=commit,
        working_tree_dirty=dirty,
        python=platform.python_version(),
        platform=platform.platform(),
        dependencies=dependencies,
        status="exploratory",
        qualification_status="not release qualified",
        study_status="synthetic simulation; no participant approval implied",
    )


def write_result_provenance(path: Any) -> Any:
    path = Path(path)
    record = dict(
        run_identity(),
        schema_version="apgi-result-provenance/1.2",
        payload_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        payload_name=path.name,
        note="Scientific config/RNG are carried by each kernel result/summary; absent metadata is not inferred.",
    )
    target = Path(str(path) + ".provenance.json")
    target.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")
    return record


def verify_result_provenance(path: Any) -> Any:
    path = Path(path)
    sidecar = Path(str(path) + ".provenance.json")
    if not sidecar.exists():
        return {
            "status": "legacy_exploratory",
            "reason": "no versioned provenance sidecar",
        }
    record = json.loads(sidecar.read_text())
    if (
        record.get("schema_version") != "apgi-result-provenance/1.2"
        or record.get("payload_sha256") != hashlib.sha256(path.read_bytes()).hexdigest()
    ):
        raise ValueError("result provenance mismatch")
    if record.get("status") != "exploratory":
        raise ValueError("unverified result eligibility claim")
    return record
