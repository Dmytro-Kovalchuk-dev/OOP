import pytest

from inventory import Inventory


def test_basic_mapping_operations():
    stock = Inventory()
    stock["a"] = 5
    stock["b"] = 0
    assert stock["a"] == 5 and len(stock) == 2 and "b" in stock
    del stock["b"]
    assert list(stock) == ["a"]


def test_total():
    assert Inventory().total() == 0
    assert Inventory({"a": 2, "b": 3}).total() == 5


def test_free_methods_work():
    stock = Inventory({"a": 1})
    assert stock.get("x") is None and stock.get("x", 7) == 7
    assert stock.pop("a") == 1 and stock.pop("a", 0) == 0
    stock.update({"b": 2, "c": 3}, d=4)
    assert sorted(stock.items()) == [("b", 2), ("c", 3), ("d", 4)]
    assert stock.setdefault("e", 9) == 9
    assert sorted(stock.keys()) == ["b", "c", "d", "e"]
    assert sum(stock.values()) == stock.total()


def test_equality_with_dicts_and_other_inventories():
    assert Inventory({"a": 1}) == {"a": 1}
    assert Inventory({"a": 1}) == Inventory({"a": 1})
    assert Inventory({"a": 1}) != Inventory({"a": 2})


@pytest.mark.parametrize("value, error", [(-1, ValueError),
                                          (1.5, TypeError),
                                          ("3", TypeError),
                                          (True, TypeError)])
def test_invalid_quantities_rejected(value, error):
    stock = Inventory()
    with pytest.raises(error):
        stock["a"] = value
    with pytest.raises(error):
        stock.update({"a": value})
    assert len(stock) == 0


@pytest.mark.parametrize("sku", ["", " ", 5, None])
def test_invalid_sku_rejected(sku):
    with pytest.raises((TypeError, ValueError)):
        Inventory()[sku] = 1


def test_missing_key_and_popitem():
    stock = Inventory({"a": 1})
    with pytest.raises(KeyError):
        stock["zzz"]
    with pytest.raises(KeyError):
        del stock["zzz"]
    assert stock.popitem() == ("a", 1)
    with pytest.raises(KeyError):
        stock.popitem()


def test_repr_and_constructor_validation():
    assert repr(Inventory({"a": 1})) == "Inventory({'a': 1})"
    with pytest.raises(ValueError):
        Inventory({"a": -5})
