from dataclasses import dataclass, field

import pytest

from cart import Cart


def test_total_of_items():
    cart = Cart()
    cart.add("чай", 20, 2)
    cart.add("кава", 50.5)
    assert cart.total() == 90.5 and len(cart.items) == 2


def test_empty_cart():
    assert Cart().total() == 0 and Cart().items == []


def test_two_carts_do_not_share_the_list():
    first, second = Cart(), Cart()
    first.add("чай", 20)
    assert second.items == [] and first.items is not second.items


def test_mutable_default_is_forbidden_in_dataclass():
    with pytest.raises(ValueError):
        @dataclass
        class Bad:
            items: list = []


def test_default_factory_is_the_allowed_way():
    @dataclass
    class Good:
        items: list = field(default_factory=list)

    assert Good().items == []


@pytest.mark.parametrize("price, qty, error", [
    (-1, 1, ValueError), (1, 0, ValueError), (1, -2, ValueError),
    (1, 1.5, TypeError), ("1", 1, TypeError)])
def test_invalid_items_rejected(price, qty, error):
    cart = Cart()
    with pytest.raises(error):
        cart.add("чай", price, qty)
    assert cart.items == []


def test_items_are_immutable_lines():
    cart = Cart()
    cart.add("чай", 20)
    with pytest.raises(AttributeError):
        cart.items[0].qty = 100
