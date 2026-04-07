from __future__ import annotations

import json
from pathlib import Path

import pytest


@pytest.fixture
def sample_csv(tmp_path: Path) -> Path:
    path = tmp_path / "sample.csv"
    path.write_text("id,name\n1,Ada\n2,Alan\n", encoding="utf-8")
    return path


@pytest.fixture
def sample_jsonl(tmp_path: Path) -> Path:
    path = tmp_path / "sample.jsonl"
    rows = [json.dumps({"id": 1, "name": "Ada"}), "{bad}", json.dumps({"id": 2, "name": "Alan"})]
    path.write_text("\n".join(rows), encoding="utf-8")
    return path


@pytest.fixture
def sample_txt(tmp_path: Path) -> Path:
    path = tmp_path / "sample.txt"
    path.write_text("first\nsecond\n", encoding="utf-8")
    return path
