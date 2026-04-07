from __future__ import annotations

import pytest

from my_advanced_lib.core.context_managers import managed_db_connection, temporary_config, temporary_workdir
from my_advanced_lib.exceptions import ConfigurationError


def test_managed_db_connection() -> None:
    with managed_db_connection("sqlite://memory") as conn:
        assert conn.connected
    assert not conn.connected


def test_temporary_config() -> None:
    cfg = {"env": "prod", "debug": False}
    with temporary_config(cfg, env="test", debug=True) as updated:
        assert updated["env"] == "test"
        assert updated["debug"] is True
    assert cfg == {"env": "prod", "debug": False}


def test_temporary_workdir() -> None:
    with temporary_workdir() as p:
        file_path = p / "demo.txt"
        file_path.write_text("ok", encoding="utf-8")
        assert file_path.exists()


def test_managed_db_connection_requires_dsn() -> None:
    with pytest.raises(ConfigurationError):
        with managed_db_connection(""):
            pass
