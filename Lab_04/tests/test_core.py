from collections.abc import Callable

import pytest

from core import Directory, Entry, File, Totals, bfs_totals, dfs_totals, directory_totals


@pytest.mark.parametrize("calculate", [directory_totals, dfs_totals, bfs_totals])
def test_empty_directory(calculate: Callable[[Entry], Totals]) -> None:
    assert calculate(Directory("empty")) == (0, 0)


@pytest.mark.parametrize("calculate", [directory_totals, dfs_totals, bfs_totals])
def test_nested_directory(calculate: Callable[[Entry], Totals]) -> None:
    shared = Directory("docs", (File("notes.txt", 20), File("empty.txt", 0)))
    root = Directory("project", (shared, Directory("backup", (shared,))))
    assert calculate(root) == (4, 40)


def test_directory_cache() -> None:
    shared = Directory("docs", (File("notes.txt", 20),))
    root = Directory("project", (shared, shared))
    directory_totals.cache_clear()
    assert directory_totals(root) == (2, 40)
    assert directory_totals.cache_info().hits == 1
    directory_totals.cache_clear()
    assert directory_totals.cache_info().currsize == 0


def test_deep_directory() -> None:
    root = Directory("base", (File("notes.txt", 20),))
    for depth in range(1500):
        root = Directory(str(depth), (root,))
    assert dfs_totals(root) == bfs_totals(root) == (1, 20)


def test_invalid_file_size() -> None:
    with pytest.raises(ValueError):
        File("notes.txt", -1)
