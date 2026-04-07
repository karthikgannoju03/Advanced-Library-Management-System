from __future__ import annotations

import itertools
import time

from my_advanced_lib.core.decorators import Cache
from my_advanced_lib.core.generators import batch_generator, fibonacci_generator


def test_benchmark_cache_speed() -> None:
    cache = Cache(ttl=60)

    @cache
    def square(x: int) -> int:
        return x * x

    start = time.perf_counter()
    for _ in range(1000):
        square(99)
    elapsed = time.perf_counter() - start
    assert elapsed < 0.2


def test_benchmark_generator_batches() -> None:
    start = time.perf_counter()
    produced = 0
    for batch in batch_generator(iter(range(10_000)), batch_size=500):
        produced += len(batch)
    elapsed = time.perf_counter() - start
    assert produced == 10_000
    assert elapsed < 0.3


def test_benchmark_fibonacci_slice() -> None:
    start = time.perf_counter()
    values = list(itertools.islice(fibonacci_generator(), 5000))
    elapsed = time.perf_counter() - start
    assert len(values) == 5000
    assert elapsed < 0.3
