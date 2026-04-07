from __future__ import annotations

import pytest

from my_advanced_lib.exceptions import DataValidationError
from my_advanced_lib.utils.validators import ensure_required_keys, is_positive_int


def test_is_positive_int() -> None:
    assert is_positive_int(3) is True
    assert is_positive_int(0) is False
    assert is_positive_int("3") is False


def test_ensure_required_keys() -> None:
    ensure_required_keys({"a": 1, "b": 2}, {"a"})
    with pytest.raises(DataValidationError):
        ensure_required_keys({"a": 1}, {"a", "b"})
