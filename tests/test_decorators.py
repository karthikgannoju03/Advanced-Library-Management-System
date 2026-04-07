from __future__ import annotations

from unittest import mock

import pytest

from my_advanced_lib.core.decorators import Cache, authenticated, retry, timer, validate_input
from my_advanced_lib.exceptions import AuthenticationError, DataValidationError, RetryError


def test_retry_eventual_success() -> None:
    state = {"count": 0}

    @retry(max_attempts=3, delay=0)
    def task() -> str:
        state["count"] += 1
        if state["count"] < 2:
            raise RuntimeError("boom")
        return "ok"

    assert task() == "ok"
    assert state["count"] == 2


def test_retry_failure() -> None:
    @retry(max_attempts=2, delay=0)
    def task() -> None:
        raise RuntimeError("always")

    with pytest.raises(RetryError):
        task()


def test_cache_hit_and_clear() -> None:
    cache = Cache(ttl=10)
    calls = {"count": 0}

    @cache
    def fn(x: int) -> int:
        calls["count"] += 1
        return x * 2

    assert fn(3) == 6
    assert fn(3) == 6
    assert calls["count"] == 1
    cache.clear()
    assert fn(3) == 6
    assert calls["count"] == 2


def test_cache_expiration() -> None:
    cache = Cache(ttl=1)
    calls = {"count": 0}

    @cache
    def fn(x: int) -> int:
        calls["count"] += 1
        return x

    with mock.patch("my_advanced_lib.core.decorators.time.time", side_effect=[0.0, 0.2, 2.0]):
        assert fn(9) == 9
        assert fn(9) == 9
        assert fn(9) == 9
    assert calls["count"] == 2


def test_timer() -> None:
    @timer
    def compute() -> int:
        return 5

    assert compute() == 5


def test_authenticated() -> None:
    token = {"value": "ok"}

    @authenticated(lambda: token["value"], {"ok"})
    def secure() -> str:
        return "access"

    assert secure() == "access"
    token["value"] = "bad"
    with pytest.raises(AuthenticationError):
        secure()


def test_validate_input() -> None:
    def validator(args: tuple[object, ...], kwargs: dict[str, object]) -> None:
        assert not kwargs
        if not isinstance(args[0], int) or args[0] <= 0:
            raise DataValidationError("must be positive integer")

    @validate_input(validator)
    def square(n: int) -> int:
        return n * n

    assert square(4) == 16
    with pytest.raises(DataValidationError):
        square(0)


def test_retry_rejects_bad_config() -> None:
    with pytest.raises(ValueError):
        retry(max_attempts=0)
    with pytest.raises(ValueError):
        retry(delay=-1)
    with pytest.raises(ValueError):
        retry(backoff=0.5)


def test_cache_rejects_negative_ttl() -> None:
    with pytest.raises(ValueError):
        Cache(ttl=-1)


def test_validate_input_wraps_non_library_exception() -> None:
    def validator(args: tuple[object, ...], kwargs: dict[str, object]) -> None:
        raise RuntimeError("raw validator failure")

    @validate_input(validator)
    def identity(value: int) -> int:
        return value

    with pytest.raises(DataValidationError):
        identity(1)
