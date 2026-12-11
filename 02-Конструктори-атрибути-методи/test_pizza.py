import pytest

from pizza import Pizza


def test_default_pizza_has_size_30_and_no_toppings():
    p = Pizza()
    assert p.size == 30
    assert p.toppings == []
    assert p.price() == 150


@pytest.mark.parametrize("size, price", [
    (25, 120), (30, 150), (35, 180), (40, 210),
])
def test_base_price_depends_on_size(size, price):
    assert Pizza(size).price() == price


def test_add_returns_self_for_chaining():
    p = Pizza()
    assert p.add("сир") is p
    assert p.add("гриби").add("шинка").price() == 150 + 30


def test_toppings_from_constructor_are_counted():
    assert Pizza(25, ["сир", "гриби"]).price() == 140


def test_pizzas_do_not_share_toppings():
    a, b = Pizza(), Pizza()
    a.add("сир")
    assert b.toppings == []


def test_constructor_copies_given_list():
    source = ["сир"]
    p = Pizza(toppings=source)
    p.add("гриби")
    assert source == ["сир"]


@pytest.mark.parametrize("size", [0, 31, -30])
def test_unknown_size_rejected(size):
    with pytest.raises(ValueError):
        Pizza(size)


def test_invalid_types_rejected():
    with pytest.raises(TypeError):
        Pizza("30")
    with pytest.raises(TypeError):
        Pizza().add(5)
    with pytest.raises(ValueError):
        Pizza().add("  ")
