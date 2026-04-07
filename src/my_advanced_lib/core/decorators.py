"""Decorators for retry, timing, caching, auth, and validation."""

from __future__ import annotations

import functools
import logging
import time
from collections.abc import Callable, Hashable
from typing import Any, TypeVar, cast

from typing_extensions import ParamSpec

from my_advanced_lib.exceptions import AuthenticationError, DataValidationError, RetryError

P = ParamSpec("P")
T = TypeVar("T")
logger = logging.getLogger(__name__)


def retry(
    max_attempts: int = 3, delay: float = 0.05, backoff: float = 2.0
) -> Callable[[Callable[P, T]], Callable[P, T]]:
    """Retry a function when it raises, then raise RetryError after max attempts."""

    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")
    if delay < 0:
        raise ValueError("delay must be >= 0")
    if backoff < 1:
        raise ValueError("backoff must be >= 1")

    def decorator(func: Callable[P, T]) -> Callable[P, T]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            current_delay = delay
            last_exception: Exception | None = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_exception = exc
                    logger.warning("Attempt %s/%s failed for %s: %s", attempt, max_attempts, func.__name__, exc)
                    if attempt == max_attempts:
                        raise RetryError(f"{func.__name__} failed after {max_attempts} attempts") from last_exception
                    if current_delay > 0:
                        time.sleep(current_delay)
                    current_delay *= backoff
            raise RetryError("Unexpected retry state")

        return wrapper

    return decorator


class Cache:
    """Function result cache with TTL support."""

    def __init__(self, ttl: int = 3600):
        if ttl < 0:
            raise ValueError("ttl must be >= 0")
        self.ttl = ttl
        self._cache: dict[Hashable, tuple[Any, float]] = {}

    def __call__(self, func: Callable[P, T]) -> Callable[P, T]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            key = self._make_key(func.__name__, args, kwargs)
            now = time.time()
            if key in self._cache:
                value, ts = self._cache[key]
                if self.ttl == 0 or now - ts < self.ttl:
                    return cast(T, value)
                del self._cache[key]
            result = func(*args, **kwargs)
            self._cache[key] = (result, now)
            return result

        return wrapper

    def _make_key(self, func_name: str, args: tuple[Any, ...], kwargs: dict[str, Any]) -> Hashable:
        parts: list[Hashable] = [func_name]
        for arg in args:
            parts.append(arg if isinstance(arg, Hashable) else str(arg))
        for key in sorted(kwargs):
            value = kwargs[key]
            parts.append(key)
            parts.append(value if isinstance(value, Hashable) else str(value))
        return tuple(parts)

    def clear(self) -> None:
        """Clear cache entries."""
        self._cache.clear()


def timer(func: Callable[P, T]) -> Callable[P, T]:
    """Log elapsed execution time for wrapped function."""

    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        logger.info("%s executed in %.6f seconds", func.__name__, elapsed)
        return result

    return wrapper


def authenticated(
    token_getter: Callable[[], str], allowed_tokens: set[str]
) -> Callable[[Callable[P, T]], Callable[P, T]]:
    """Allow function execution only for approved token values."""

    def decorator(func: Callable[P, T]) -> Callable[P, T]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            token = token_getter()
            if token not in allowed_tokens:
                raise AuthenticationError("Invalid or missing authentication token")
            return func(*args, **kwargs)

        return wrapper

    return decorator


def validate_input(
    validator: Callable[[P.args, P.kwargs], None]
) -> Callable[[Callable[P, T]], Callable[P, T]]:
    """Validate args/kwargs with a custom callable before execution."""

    def decorator(func: Callable[P, T]) -> Callable[P, T]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            try:
                validator(args, kwargs)
            except DataValidationError:
                raise
            except Exception as exc:
                raise DataValidationError(str(exc)) from exc
            return func(*args, **kwargs)

        return wrapper

    return decorator
