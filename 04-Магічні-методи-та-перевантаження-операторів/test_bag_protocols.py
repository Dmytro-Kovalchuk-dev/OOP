import pytest

from bag import Bag


def test_bag_is_not_hashable():
    with pytest.raises(TypeError):
        hash(Bag("a"))


def test_incompatible_types_return_not_implemented():
    bag = Bag("a")
    assert bag.__add__(["a"]) is NotImplemented
    assert bag.__eq__("a") is NotImplemented
    with pytest.raises(TypeError):
        bag + ["a"]


def test_str_and_repr():
    bag = Bag("aab")
    assert str(bag) == "Bag(a×2, b×1)"
    assert repr(bag) == "Bag(['a', 'a', 'b'])"
    assert eval(repr(bag)) == bag
