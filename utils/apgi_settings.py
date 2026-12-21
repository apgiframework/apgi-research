"""Validated persisted desktop controls; unsupported controls fail explicitly."""

import json
import math
from pathlib import Path

DEFAULTS = dict(
    max_concurrent=3,
    autosave_interval=300,
    apgi_enabled=True,
    apgi_strict=True,
    agent_enabled=True,
    max_iterations=3,
    temperature=0.7,
    live_charts=True,
    refresh_rate=1000,
    debug_mode=False,
    auto_reload=True,
)


def validate_settings(settings):
    if not isinstance(settings, dict) or set(settings) - set(DEFAULTS):
        raise ValueError("unknown settings")
    result = {**DEFAULTS, **settings}
    for key, default in DEFAULTS.items():
        value = result[key]
        if type(default) is bool:
            if type(value) is not bool:
                raise ValueError(f"{key} must be boolean")
        elif type(default) is int:
            if type(value) is not int or value <= 0:
                raise ValueError(f"{key} must be a positive integer")
        elif not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f"{key} must be finite")
    if (
        not 1 <= result["max_concurrent"] <= 10
        or result["max_iterations"] > 1000
        or not 0 <= result["temperature"] <= 2
    ):
        raise ValueError("settings outside supported ranges")
    if not result["apgi_enabled"] or not result["apgi_strict"]:
        raise ValueError("canonical execution and input validation cannot be disabled")
    return result


def load_settings(path):
    path = Path(path)
    return validate_settings(json.loads(path.read_text()) if path.exists() else {})


def save_settings(path, settings):
    result = validate_settings(settings)
    Path(path).write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    return result
