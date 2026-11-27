from random import Random

from algorithms import quicksort


def test_quicksort_boundaries() -> None:
    empty: list[int] = []
    result = quicksort(empty)
    assert result == [] and result is not empty
    assert quicksort([1]) == [1]


def test_quicksort_duplicates() -> None:
    values = [3, -2, 3, 0, 3]
    assert quicksort(values) == [-2, 0, 3, 3, 3]
    assert values == [3, -2, 3, 0, 3]


def test_quicksort_random() -> None:
    rng = Random(7)
    values = [rng.randint(-1000, 1000) for _ in range(1000)]
    assert quicksort(values) == sorted(values)
