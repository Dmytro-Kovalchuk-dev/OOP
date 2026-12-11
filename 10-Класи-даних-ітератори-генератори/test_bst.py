import pytest

from bst import BST


def build(values):
    tree = BST()
    for value in values:
        tree.insert(value)
    return tree


def test_in_order_traversal_is_sorted():
    assert list(build([5, 3, 8, 1, 4, 9, 7])) == [1, 3, 4, 5, 7, 8, 9]


def test_contains():
    tree = build([5, 3, 8])
    assert 3 in tree and 8 in tree and 4 not in tree and 5 in tree
    assert 1 not in BST()


def test_len_ignores_duplicates():
    tree = build([2, 1, 2, 3, 1])
    assert len(tree) == 3 and tree.insert(2) is False
    assert tree.insert(10) is True and len(BST()) == 0


def test_height():
    assert BST().height() == 0 and build([1]).height() == 1
    assert build([2, 1, 3]).height() == 2
    assert build([1, 2, 3, 4]).height() == 4


def test_min_and_max():
    tree = build([5, 3, 8, 1, 9])
    assert (tree.min(), tree.max()) == (1, 9)
    assert (build([7]).min(), build([7]).max()) == (7, 7)


def test_min_max_of_empty_tree():
    with pytest.raises(ValueError):
        BST().min()
    with pytest.raises(ValueError):
        BST().max()


def test_strings_and_repeated_iteration():
    tree = build(["б", "а", "в"])
    assert list(tree) == list(tree) == ["а", "б", "в"]


def test_large_pseudo_random_tree_stays_shallow():
    values = [(i * 37) % 1001 for i in range(1001)]
    tree = build(values)
    assert len(tree) == 1001 and next(iter(tree)) == 0
    assert tree.height() < 100


def test_incomparable_values_rejected():
    tree = build([1])
    with pytest.raises(TypeError):
        tree.insert("a")
    assert len(tree) == 1
