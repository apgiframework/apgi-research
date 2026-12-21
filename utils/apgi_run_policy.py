"""Executable local experiment constraints; frozen analyses are immutable."""

import fnmatch
import math
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RunPolicy:
    mode: str = "exploratory"
    protected_files: tuple[str, ...] = (
        "prepare_*.py",
        "utils/apgi_kernel.py",
        "utils/ssot/*",
        "protocols/*",
    )
    frozen_parameters: tuple[str, ...] = ()
    constraints: str = ""
    iterations: int = 3
    time_budget: float = 600.0
    min_confidence: float = 0.0

    @classmethod
    def from_config(cls, config):
        mode = config.get("mode", "exploratory")
        if mode not in ("exploratory", "confirmatory"):
            raise ValueError("unknown execution mode")
        iterations = int(config.get("iterations", 3))
        budget = float(config.get("time_budget", 600))
        confidence = float(config.get("min_confidence", 0.0))
        if not 1 <= iterations <= 1000 or not math.isfinite(budget) or budget <= 0:
            raise ValueError("invalid iteration or time budget")
        if not math.isfinite(confidence) or not 0 <= confidence <= 1:
            raise ValueError("confidence threshold must be in [0,1]")
        patterns = [
            p.strip()
            for p in str(config.get("protected_files", "prepare_*.py")).split(",")
            if p.strip()
        ]
        frozen = []
        text = str(config.get("additional_constraints", "")).strip()
        for rule in text.replace("\n", ";").split(";"):
            rule = rule.strip()
            if not rule:
                continue
            verb, _, argument = rule.partition(" ")
            if not argument.strip() or verb not in ("protect", "freeze"):
                raise ValueError(
                    'constraints must use "protect <file glob>" or "freeze <PARAMETER>"'
                )
            if verb == "protect":
                patterns.append(argument.strip())
            else:
                frozen.append(argument.strip())
        return cls(
            mode,
            tuple(dict.fromkeys((*cls.protected_files, *patterns))),
            tuple(frozen),
            text,
            iterations,
            budget,
            confidence,
        )

    def authorize(self, root, run_file, modifications, confidence=None):
        path = Path(run_file).resolve()
        try:
            relative = path.relative_to(Path(root).resolve()).as_posix()
        except ValueError as exc:
            raise PermissionError("experiment file outside research directory") from exc
        if self.mode == "confirmatory":
            raise PermissionError(
                "registered confirmatory analyses cannot be optimized"
            )
        if any(
            fnmatch.fnmatch(relative, p) or fnmatch.fnmatch(path.name, p)
            for p in self.protected_files
        ):
            raise PermissionError(f"protected experiment file: {relative}")
        if set(modifications) & set(self.frozen_parameters):
            raise PermissionError("modification violates a frozen parameter constraint")
        if self.min_confidence > 0 and (
            confidence is None
            or not math.isfinite(float(confidence))
            or float(confidence) < self.min_confidence
        ):
            raise PermissionError("proposal lacks the required declared confidence")
        for value in modifications.values():
            if isinstance(value, float) and not math.isfinite(value):
                raise ValueError("nonfinite proposed parameter")
