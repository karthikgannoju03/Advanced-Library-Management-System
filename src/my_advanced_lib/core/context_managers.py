"""Context managers for file/database/config resource handling."""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any, Iterator

from my_advanced_lib.exceptions import ConfigurationError


@dataclass(slots=True)
class MockDBConnection:
    """Simple database-like connection used for demonstration/testing."""

    dsn: str
    connected: bool = False

    def connect(self) -> None:
        if not self.dsn:
            raise ConfigurationError("DSN is required")
        self.connected = True

    def close(self) -> None:
        self.connected = False


@contextmanager
def managed_db_connection(dsn: str) -> Iterator[MockDBConnection]:
    """Yield a connected object and ensure it gets closed."""
    conn = MockDBConnection(dsn=dsn)
    conn.connect()
    try:
        yield conn
    finally:
        conn.close()


@contextmanager
def temporary_config(config: dict[str, Any], **overrides: Any) -> Iterator[dict[str, Any]]:
    """Temporarily override config dictionary values."""
    original = config.copy()
    config.update(overrides)
    try:
        yield config
    finally:
        config.clear()
        config.update(original)


@contextmanager
def temporary_workdir() -> Iterator[Path]:
    """Yield a temporary directory path and clean it up afterward."""
    with TemporaryDirectory() as temp:
        yield Path(temp)
