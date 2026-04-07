"""Simple performance comparison of cached vs plain calls."""

import time

from my_advanced_lib.core.decorators import Cache

cache = Cache(ttl=60)


@cache
def slow_square(x: int) -> int:
    time.sleep(0.001)
    return x * x


if __name__ == "__main__":
    start = time.perf_counter()
    for _ in range(100):
        slow_square(12)
    cached = time.perf_counter() - start

    start = time.perf_counter()
    for _ in range(100):
        time.sleep(0.001)
        _ = 12 * 12
    plain = time.perf_counter() - start

    print(f"Cached: {cached:.4f}s")
    print(f"Plain: {plain:.4f}s")
