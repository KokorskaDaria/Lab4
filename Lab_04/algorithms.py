from __future__ import annotations

from collections import deque
from collections.abc import Iterator
from dataclasses import dataclass
from functools import lru_cache
from random import choice


def quicksort(values: list[int]) -> list[int]:
    if len(values) < 2:
        return values.copy()
    pivot = choice(values)
    left = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    right = [value for value in values if value > pivot]
    return quicksort(left) + equal + quicksort(right)


@dataclass(slots=True)
class Node:
    key: int
    left: Node | None = None
    right: Node | None = None


def preorder(node: Node | None) -> Iterator[int]:
    if node is not None:
        yield node.key
        yield from preorder(node.left)
        yield from preorder(node.right)


def inorder(node: Node | None) -> Iterator[int]:
    if node is not None:
        yield from inorder(node.left)
        yield node.key
        yield from inorder(node.right)


def postorder(node: Node | None) -> Iterator[int]:
    if node is not None:
        yield from postorder(node.left)
        yield from postorder(node.right)
        yield node.key


def bfs_level_order(node: Node | None) -> list[int]:
    if node is None:
        return []
    queue = deque([node])
    keys = []
    while queue:
        current = queue.popleft()
        keys.append(current.key)
        if current.left is not None:
            queue.append(current.left)
        if current.right is not None:
            queue.append(current.right)
    return keys


def dfs_preorder_iter(node: Node | None) -> list[int]:
    if node is None:
        return []
    stack = [node]
    keys = []
    while stack:
        current = stack.pop()
        keys.append(current.key)
        if current.right is not None:
            stack.append(current.right)
        if current.left is not None:
            stack.append(current.left)
    return keys


def _validate_index(n: int) -> None:
    if type(n) is not int:
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")


@lru_cache(maxsize=None, typed=True)
def fib(n: int) -> int:
    _validate_index(n)
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def fib_iter(n: int) -> int:
    _validate_index(n)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def height(node: Node | None) -> int:
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def height_iter(node: Node | None) -> int:
    if node is None:
        return 0
    stack = [(node, 1)]
    deepest = 0
    while stack:
        current, depth = stack.pop()
        deepest = max(deepest, depth)
        if current.left is not None:
            stack.append((current.left, depth + 1))
        if current.right is not None:
            stack.append((current.right, depth + 1))
    return deepest
