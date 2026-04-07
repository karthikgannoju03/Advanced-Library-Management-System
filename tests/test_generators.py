from __future__ import annotations

import itertools

import pytest
from hypothesis import given, strategies as st

from my_advanced_lib.core.generators import DataPipeline, batch_generator, fibonacci_generator


def test_batch_generator() -> None:
    assert list(batch_generator(iter(range(7)), 3)) == [[0, 1, 2], [3, 4, 5], [6]]


@given(st.lists(st.integers(), min_size=1, max_size=50), st.integers(min_value=1, max_value=10))
def test_batch_generator_property(items: list[int], batch_size: int) -> None:
    rebuilt = [v for batch in batch_generator(iter(items), batch_size=batch_size) for v in batch]
    assert rebuilt == items


def test_batch_generator_invalid_size() -> None:
    with pytest.raises(ValueError):
        list(batch_generator(iter([1]), 0))


def test_fibonacci_generator() -> None:
    assert list(itertools.islice(fibonacci_generator(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]


def test_pipeline_csv(sample_csv) -> None:
    pipeline = DataPipeline().add_processor(lambda row: {**row, "ok": True})
    rows = list(pipeline.process_large_file(sample_csv))
    assert rows[0]["name"] == "Ada"
    assert rows[0]["ok"] is True


def test_pipeline_jsonl(sample_jsonl) -> None:
    rows = list(DataPipeline().process_large_file(sample_jsonl))
    assert [row["name"] for row in rows] == ["Ada", "Alan"]


def test_pipeline_txt(sample_txt) -> None:
    rows = list(DataPipeline().process_large_file(sample_txt))
    assert rows[0] == {"line_number": 1, "content": "first"}


def test_pipeline_missing_file_raises(tmp_path) -> None:
    missing = tmp_path / "missing.csv"
    with pytest.raises(FileNotFoundError):
        list(DataPipeline().process_large_file(missing))


def test_pipeline_unsupported_extension(tmp_path) -> None:
    bad = tmp_path / "bad.bin"
    bad.write_bytes(b"x")
    with pytest.raises(ValueError):
        list(DataPipeline().process_large_file(bad))
