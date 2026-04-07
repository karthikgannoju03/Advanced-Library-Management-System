"""Validation helpers."""

from __future__ import annotations

from typing import Any

from my_advanced_lib.exceptions import DataValidationError


def is_positive_int(value: Any) -> bool:
    """Return True when value is a positive integer."""
    return isinstance(value, int) and value > 0


def ensure_required_keys(data: dict[str, Any], required: set[str]) -> None:
    """Raise DataValidationError when required keys are missing."""
    missing = required.difference(data)
    if missing:
        raise DataValidationError(f"Missing required keys: {', '.join(sorted(missing))}")
