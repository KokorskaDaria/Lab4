from __future__ import annotations

from random import Random
from sys import getrecursionlimit
from timeit import timeit

from algorithms import (
    Node,
    bfs_level_order,
    dfs_preorder_iter,
    fib,
    fib_iter,
    height,
    height_iter,
    inorder,
    postorder,
    preorder,
    quicksort,
)
from core import Directory, File, bfs_totals, dfs_totals, directory_totals


def random_tree(size: int, rng: Random) -> Node | None:
    if size == 0:
        return None
    left_size = rng.randrange(size)
    return Node(
        size,
        random_tree(left_size, rng),
        random_tree(size - left_size - 1, rng),
    )


def main() -> None:
    print("Quicksort:", quicksort([4, 2, -1, 4, 0]))
    tree = Node(4, Node(2, Node(1), Node(3)), Node(6, right=Node(7)))
    print("Preorder:", list(preorder(tree)))
    print("Inorder:", list(inorder(tree)))
    print("Postorder:", list(postorder(tree)))
    print("BFS:", bfs_level_order(tree))
    print("Iterative DFS:", dfs_preorder_iter(tree))
    print("Fibonacci (n=30):", fib(30), fib_iter(30))
    print("Recursion limit:", getrecursionlimit())

    shared = Directory("docs", (File("notes.txt", 120), File("lab.pdf", 800)))
    root = Directory("project", (shared, Directory("backup", (shared,)), File("main.py", 240)))
    directory_totals.cache_clear()
    print("\nDirectory totals (files, bytes)")
    print("Recursive:", directory_totals(root))
    print("DFS:", dfs_totals(root))
    print("BFS:", bfs_totals(root))
    print("Cache after one traversal:", directory_totals.cache_info())
    directory_totals.cache_clear()
    print("Cache after clear:", directory_totals.cache_info())

    def cold_totals() -> tuple[int, int]:
        directory_totals.cache_clear()
        return directory_totals(root)

    repeats = 1000
    cold = timeit(cold_totals, number=repeats)
    warm = timeit(lambda: directory_totals(root), number=repeats)
    iterative = timeit(lambda: dfs_totals(root), number=repeats)
    print(f"Directory totals, {repeats} runs (ms)")
    print(f"Cold cache: {cold * 1000:.3f}")
    print(f"Warm cache: {warm * 1000:.3f}")
    print(f"Iterative DFS: {iterative * 1000:.3f}")

    rng = Random(7)
    print("\nHeight of random trees, 100 runs (ms)")
    for size in (100, 500, 1000):
        sample = random_tree(size, rng)
        recursive = timeit(lambda: height(sample), number=100)
        iterative = timeit(lambda: height_iter(sample), number=100)
        print(f"n={size}: recursive={recursive * 1000:.3f}; iterative={iterative * 1000:.3f}")
