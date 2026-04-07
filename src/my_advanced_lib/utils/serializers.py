"""JSON serializer helpers."""

from __future__ import annotations

import json
from typing import Any

from my_advanced_lib.exceptions import SerializationError
from my_advanced_lib.types import SerializerInput


def serialize_json(value: SerializerInput, *, indent: int | None = None) -> str:
    """Serialize value to JSON with friendly errors."""
    try:
        return json.dumps(value, indent=indent, sort_keys=True)
    except TypeError as exc:
        raise SerializationError(f"Unable to serialize object: {exc}") from exc


def deserialize_json(raw: str) -> Any:
    """Deserialize JSON into Python values with friendly errors."""
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        raise SerializationError(f"Unable to parse JSON: {exc}") from exc
