from algorithms import (
    Node,
    bfs_level_order,
    dfs_preorder_iter,
    height,
    height_iter,
    inorder,
    postorder,
    preorder,
)


def test_traversals() -> None:
    tree = Node(4, Node(2, Node(1), Node(3)), Node(6, right=Node(7)))
    assert list(preorder(tree)) == [4, 2, 1, 3, 6, 7]
    assert list(inorder(tree)) == [1, 2, 3, 4, 6, 7]
    assert list(postorder(tree)) == [1, 3, 2, 7, 6, 4]
    assert bfs_level_order(tree) == [4, 2, 6, 1, 3, 7]
    assert dfs_preorder_iter(tree) == [4, 2, 1, 3, 6, 7]


def test_empty_tree() -> None:
    assert not list(preorder(None))
    assert not list(inorder(None))
    assert not list(postorder(None))
    assert not bfs_level_order(None)
    assert not dfs_preorder_iter(None)
    assert height(None) == height_iter(None) == 0


def test_height() -> None:
    tree = Node(1, right=Node(2, left=Node(3)))
    assert height(tree) == height_iter(tree) == 3
