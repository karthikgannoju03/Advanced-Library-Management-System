from __future__ import annotations

import pytest

from my_advanced_lib.exceptions import SerializationError
from my_advanced_lib.utils.serializers import deserialize_json, serialize_json


def test_roundtrip_json() -> None:
    raw = serialize_json({"a": 1, "b": [1, 2]})
    loaded = deserialize_json(raw)
    assert loaded["a"] == 1


def test_serialize_error() -> None:
    with pytest.raises(SerializationError):
        serialize_json({"bad": {1, 2, 3}})


def test_deserialize_error() -> None:
    with pytest.raises(SerializationError):
        deserialize_json("{broken}")
