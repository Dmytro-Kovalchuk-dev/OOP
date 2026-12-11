import pytest

from bag import Bag


def test_getitem_returns_count_or_zero():
    bag = Bag("aab")
    assert bag["a"] == 2
    assert bag["b"] == 1
    assert bag["z"] == 0


def test_getitem_does_not_add_missing_items():
    bag = Bag("a")
    bag["z"]
    assert "z" not in bag
    assert len(bag) == 1


def test_setitem_sets_and_removes():
    bag = Bag()
    bag["a"] = 3
    assert bag["a"] == 3
    bag["a"] = 1
    assert len(bag) == 1
    bag["a"] = 0
    assert "a" not in bag
    assert len(bag) == 0


def test_setitem_rejects_bad_counts():
    bag = Bag("a")
    with pytest.raises(ValueError):
        bag["a"] = -1
    with pytest.raises(TypeError):
        bag["a"] = 1.5
    with pytest.raises(TypeError):
        bag["a"] = True
    assert bag["a"] == 1


def test_len_is_sum_of_counts():
    bag = Bag("aabbb")
    assert len(bag) == 5
    assert len(Bag()) == 0


def test_in_and_bool():
    bag = Bag(["x"])
    assert "x" in bag and "y" not in bag
    assert bag
    assert not Bag()


def test_add_merges_into_new_bag_and_keeps_operands():
    a, b = Bag("aab"), Bag("bcc")
    merged = a + b
    assert (merged["a"], merged["b"], merged["c"]) == (2, 2, 2)
    assert merged is not a and merged is not b
    assert a == Bag("aab") and b == Bag("bcc")


def test_equality_ignores_order():
    assert Bag("aab") == Bag("baa")
    assert Bag("aab") != Bag("ab")
    assert Bag() == Bag([])
    assert Bag("a") != ["a"]


def test_iteration_repeats_items():
    bag = Bag("aabbb")
    assert sorted(bag) == ["a", "a", "b", "b", "b"]
    assert list(Bag()) == []


def test_bags_are_independent():
    a = Bag("a")
    b = a + Bag()
    b["a"] = 10
    assert a["a"] == 1


def test_constructor_from_any_iterable_and_unhashable_item():
    assert Bag((1, 1, 2))[1] == 2
    with pytest.raises(TypeError):
        Bag([[1]])
