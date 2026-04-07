"""Shared type definitions for my_advanced_lib."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

DataRecord = dict[str, Any]
Processor = Callable[[DataRecord], DataRecord]
SerializerInput = dict[str, Any] | list[Any] | str | int | float | bool | None
