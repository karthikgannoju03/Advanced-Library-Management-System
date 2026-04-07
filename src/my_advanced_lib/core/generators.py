"""Generator-driven data processing utilities."""

from __future__ import annotations

import csv
import json
import logging
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from my_advanced_lib.types import DataRecord, Processor

logger = logging.getLogger(__name__)


class DataPipeline:
    """Process large files lazily using a generator pipeline."""

    def __init__(self) -> None:
        self.processors: list[Processor] = []

    def add_processor(self, processor: Processor) -> "DataPipeline":
        """Add a transformation step and return self for chaining."""
        self.processors.append(processor)
        return self

    def process_large_file(self, filepath: str | Path) -> Iterator[DataRecord]:
        """Yield processed rows from CSV, JSONL, or TXT files."""
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")
        if path.suffix == ".csv":
            yield from self._read_csv(path)
        elif path.suffix == ".jsonl":
            yield from self._read_jsonl(path)
        elif path.suffix == ".txt":
            yield from self._read_text(path)
        else:
            raise ValueError(f"Unsupported file format: {path.suffix}")

    def _apply_processors(self, data: DataRecord) -> DataRecord:
        output = data
        for processor in self.processors:
            output = processor(output)
        return output

    def _read_csv(self, path: Path) -> Iterator[DataRecord]:
        with path.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                yield self._apply_processors(dict(row))

    def _read_jsonl(self, path: Path) -> Iterator[DataRecord]:
        with path.open("r", encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                try:
                    value: Any = json.loads(line)
                except json.JSONDecodeError as exc:
                    logger.warning("Invalid JSON line in %s: %s", path, exc)
                    continue
                if isinstance(value, dict):
                    yield self._apply_processors(value)

    def _read_text(self, path: Path) -> Iterator[DataRecord]:
        with path.open("r", encoding="utf-8") as handle:
            for index, line in enumerate(handle, start=1):
                yield self._apply_processors({"line_number": index, "content": line.rstrip("\n")})


def batch_generator(iterable: Iterator[Any], batch_size: int = 1000) -> Iterator[list[Any]]:
    """Yield values from iterable in fixed-size batches."""
    if batch_size <= 0:
        raise ValueError("batch_size must be > 0")
    batch: list[Any] = []
    for item in iterable:
        batch.append(item)
        if len(batch) >= batch_size:
            yield batch
            batch = []
    if batch:
        yield batch


def fibonacci_generator() -> Iterator[int]:
    """Yield Fibonacci numbers forever."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
