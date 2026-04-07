from __future__ import annotations

import json
from pathlib import Path

import pytest

from my_advanced_lib.cli import main


def test_cli_fibonacci(monkeypatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr("sys.argv", ["my-advanced-lib", "fibonacci", "--count", "6"])
    rc = main()
    assert rc == 0
    out = capsys.readouterr().out.strip()
    assert json.loads(out) == [0, 1, 1, 2, 3, 5]


def test_cli_preview(monkeypatch, capsys: pytest.CaptureFixture[str], tmp_path: Path) -> None:
    source = tmp_path / "data.csv"
    source.write_text("id,name\n1,Ada\n", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["my-advanced-lib", "preview", str(source), "--limit", "1"])
    rc = main()
    assert rc == 0
    out = capsys.readouterr().out
    assert "Ada" in out


def test_cli_bad_count(monkeypatch) -> None:
    monkeypatch.setattr("sys.argv", ["my-advanced-lib", "fibonacci", "--count", "0"])
    with pytest.raises(SystemExit):
        main()
