import pytest

from algorithms import fib, fib_iter


def test_fibonacci_values() -> None:
    assert [fib(n) for n in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_iterative_matches_recursive() -> None:
    assert [fib(n) for n in range(50)] == [fib_iter(n) for n in range(50)]


def test_cache() -> None:
    fib.cache_clear()
    assert fib(10) == 55
    assert fib.cache_info().hits > 0
    fib.cache_clear()
    assert fib.cache_info().currsize == 0


def test_invalid_indices() -> None:
    for function in (fib, fib_iter):
        with pytest.raises(ValueError):
            function(-1)
        with pytest.raises(TypeError):
            function(True)
