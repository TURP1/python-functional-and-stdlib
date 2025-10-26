from typing import Callable, Dict

def caching_fibonacci() -> Callable[[int], int]:
    cache: Dict[int, int] = {0: 0, 1: 1}

    def fibonacci(n: int) -> int:
        if n < 0:
            raise ValueError("n must be non-negative")
        if n in cache:
            return cache[n]
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


if __name__ == "__main__":
    fib = caching_fibonacci()
    print(fib(10))
    print(fib(15))


