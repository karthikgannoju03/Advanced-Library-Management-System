"""Basic usage examples for my_advanced_lib."""

from my_advanced_lib.core.decorators import Cache, retry
from my_advanced_lib.core.generators import fibonacci_generator


@retry(max_attempts=3, delay=0)
def stable_operation() -> str:
    return "ok"


cache = Cache(ttl=60)


@cache
def expensive(x: int) -> int:
    return x * x


if __name__ == "__main__":
    print(stable_operation())
    print(expensive(9), expensive(9))
    fib = fibonacci_generator()
    print([next(fib) for _ in range(10)])
