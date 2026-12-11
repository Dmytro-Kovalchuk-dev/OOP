import pytest

from inventory import Inventory


def test_add_accumulates_quantity():
    inv = Inventory()
    inv.add("яблука", 10)
    inv.add("яблука", 5)
    assert inv.quantity("яблука") == 15


def test_remove_reduces_quantity():
    inv = Inventory()
    inv.add("груші", 10)
    inv.remove("груші", 4)
    assert inv.quantity("груші") == 6


def test_remove_everything_is_allowed_and_drops_item():
    inv = Inventory()
    inv.add("груші", 3)
    inv.remove("груші", 3)
    assert inv.quantity("груші") == 0
    assert inv.items() == {}


def test_remove_more_than_available_rejected():
    inv = Inventory()
    inv.add("груші", 3)
    with pytest.raises(ValueError):
        inv.remove("груші", 4)
    assert inv.quantity("груші") == 3


def test_remove_unknown_item_rejected():
    with pytest.raises(ValueError):
        Inventory().remove("слива", 1)


def test_quantity_of_unknown_item_is_zero():
    assert Inventory().quantity("слива") == 0


def test_items_returns_copy():
    inv = Inventory()
    inv.add("яблука", 2)
    inv.items()["яблука"] = 999
    inv.items()["нове"] = 1
    assert inv.items() == {"яблука": 2}


@pytest.mark.parametrize("qty", [0, -1])
def test_non_positive_quantity_rejected(qty):
    inv = Inventory()
    with pytest.raises(ValueError):
        inv.add("яблука", qty)
    with pytest.raises(ValueError):
        inv.remove("яблука", qty)


@pytest.mark.parametrize("qty", [1.5, "3", None, True])
def test_non_integer_quantity_rejected(qty):
    with pytest.raises(TypeError):
        Inventory().add("яблука", qty)


def test_empty_name_rejected():
    with pytest.raises(ValueError):
        Inventory().add("  ", 1)


def test_inventories_are_independent():
    a, b = Inventory(), Inventory()
    a.add("яблука", 1)
    assert b.items() == {}
