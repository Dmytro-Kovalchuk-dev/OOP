from dataclasses import FrozenInstanceError

import pytest

from money import Money


def test_add_returns_new_object():
    first, second = Money(10), Money(5.5)
    total = first.add(second)
    assert total == Money(15.5) and total is not first
    assert first.amount == 10


def test_money_is_hashable():
    prices = {Money(10), Money(10), Money(10, "USD")}
    assert len(prices) == 2
    assert {Money(5): "кава"}[Money(5)] == "кава"


def test_frozen_fields_cannot_be_changed():
    money = Money(10)
    with pytest.raises(FrozenInstanceError):
        money.amount = 99
    with pytest.raises(FrozenInstanceError):
        money.currency = "USD"


def test_defaults_and_zero():
    assert Money(0).currency == "UAH" and Money(0).amount == 0


def test_different_currencies_cannot_be_added():
    with pytest.raises(ValueError):
        Money(1).add(Money(1, "USD"))


def test_add_requires_money():
    with pytest.raises(TypeError):
        Money(1).add(5)


@pytest.mark.parametrize("amount", [-1, float("inf")])
def test_invalid_amount(amount):
    with pytest.raises(ValueError):
        Money(amount)


@pytest.mark.parametrize("currency", ["", "uah", "UA", "UAHH", "U1H"])
def test_invalid_currency(currency):
    with pytest.raises(ValueError):
        Money(1, currency)


def test_invalid_types():
    with pytest.raises(TypeError):
        Money("10")
    with pytest.raises(TypeError):
        Money(1, 980)
