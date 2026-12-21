"""Local synthetic assessment→execution→storage→analysis consent exercise.

This adapter does not enroll people, accept participant data, or stand in for
the external API/database/hardware integration and consent review.
"""

import hashlib
from pathlib import Path

from utils.apgi_consent import ConsentLedger, Purpose
from utils.apgi_core_cli import simulate_null
from utils.results_io import load_results, save_results


class SyntheticWorkflow:
    def __init__(self, directory, ledger: ConsentLedger):
        self.directory = Path(directory).resolve()
        self.ledger = ledger
        self._inventory = {}

    def run(self, synthetic_subject, *, steps=100, seed=42):
        if not synthetic_subject.startswith("synthetic:"):
            raise ValueError("only synthetic subject identifiers are accepted")
        self.ledger.require(
            synthetic_subject, Purpose.CORE_RESEARCH, "synthetic scoring and storage"
        )
        token = hashlib.sha256(synthetic_subject.encode()).hexdigest()[:24]
        path = self.directory / f"{token}.json"
        if path.exists():
            raise FileExistsError("this synthetic session already exists")
        result = simulate_null(steps, seed)
        result["consent_fingerprint"] = self.ledger.fingerprint(synthetic_subject)
        self.directory.mkdir(parents=True, exist_ok=True)
        save_results(path, {"synthetic_assessment": result})
        self._inventory[synthetic_subject] = (
            path,
            Path(str(path) + ".provenance.json"),
        )
        return path

    def analyze(self, synthetic_subject):
        self.ledger.require(
            synthetic_subject, Purpose.CORE_RESEARCH, "synthetic analysis"
        )
        path = self._inventory[synthetic_subject][0]
        result = load_results(path)["synthetic_assessment"]
        return dict(
            events=sum(r["B"] for r in result["trace"]),
            rate=result["stimulus_free_event_rate"],
            status="exploratory",
            config_hash=result["summary"]["config_hash"],
        )

    def share(self, synthetic_subject, destination):
        self.ledger.require(synthetic_subject, Purpose.DATA_SHARING, "synthetic export")
        if (
            Path(destination).exists()
            or Path(str(destination) + ".provenance.json").exists()
        ):
            raise FileExistsError("export destination already exists")
        path = self._inventory[synthetic_subject][0]
        data = load_results(path)
        save_results(destination, data)
        existing = self._inventory[synthetic_subject]
        self._inventory[synthetic_subject] = (
            *existing,
            Path(destination),
            Path(str(destination) + ".provenance.json"),
        )

    def withdraw_and_delete(self, synthetic_subject):
        self.ledger.withdraw(synthetic_subject)
        paths = self._inventory.get(synthetic_subject, ())
        # Local synthetic artifacts only; no claim about backups or other apps.
        for path in paths:
            path.unlink(missing_ok=True)
        residual = [str(path) for path in paths if path.exists()]
        return {
            "scope": "inventoried local synthetic files",
            "residual_paths": residual,
            "complete_within_scope": not residual,
            "backups_verified": False,
        }
