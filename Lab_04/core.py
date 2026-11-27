from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True, slots=True, eq=False)
class File:
    name: str
    size: int

    def __post_init__(self) -> None:
        if self.size < 0:
            raise ValueError("File size must be non-negative")


@dataclass(frozen=True, slots=True, eq=False)
class Directory:
    name: str
    children: tuple[File | Directory, ...] = ()


Entry = File | Directory
Totals = tuple[int, int]


@lru_cache(maxsize=None)
def directory_totals(entry: Entry) -> Totals:
    if isinstance(entry, File):
        return 1, entry.size

    count = size = 0
    for child in entry.children:
        child_count, child_size = directory_totals(child)
        count += child_count
        size += child_size
    return count, size


def dfs_totals(entry: Entry) -> Totals:
    stack = [entry]
    count = size = 0
    while stack:
        current = stack.pop()
        if isinstance(current, File):
            count += 1
            size += current.size
        else:
            stack.extend(reversed(current.children))
    return count, size


def bfs_totals(entry: Entry) -> Totals:
    queue = deque([entry])
    count = size = 0
    while queue:
        current = queue.popleft()
        if isinstance(current, File):
            count += 1
            size += current.size
        else:
            queue.extend(current.children)
    return count, size
