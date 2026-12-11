import pytest

from money import Money


def test_add_and_sub_same_currency():
    assert Money(1000) + Money(250) == Money(1250)
    assert Money(1000) - Money(250) == Money(750)


def test_result_can_be_negative():
    diff = Money(5) - Money(10)
    assert diff.kopecks == -5
    assert str(diff) == "-0.05 UAH"


def test_different_currencies_rejected():
    with pytest.raises(ValueError):
        Money(1, "UAH") + Money(1, "USD")
    with pytest.raises(ValueError):
        Money(1, "UAH") - Money(1, "USD")


def test_multiplication_by_number_on_both_sides():
    assert Money(250) * 3 == Money(750)
    assert 3 * Money(250) == Money(750)
    assert Money(250) * 0 == Money(0)


def test_multiplication_rounds_half_up():
    assert Money(5) * 0.5 == Money(3)
    assert Money(1001) * 0.1 == Money(100)
    assert Money(-5) * 0.5 == Money(-3)


def test_operands_are_not_changed():
    a, b = Money(100), Money(50)
    _ = a + b, a - b, a * 2
    assert (a, b) == (Money(100), Money(50))


def test_incompatible_types_return_not_implemented():
    m = Money(100)
    assert m.__add__(5) is NotImplemented
    assert m.__sub__("1") is NotImplemented
    assert m.__mul__("2") is NotImplemented
    assert m.__eq__(100) is NotImplemented
    assert m.__lt__(100) is NotImplemented
    with pytest.raises(TypeError):
        m + 5


def test_non_finite_factor_rejected():
    with pytest.raises(ValueError):
        Money(100) * float("nan")


def test_str_repr_hash():
    assert str(Money(1250)) == "12.50 UAH"
    assert str(Money(5, "usd")) == "0.05 USD"
    assert repr(Money(1250)) == "Money(1250, 'UAH')"
    assert len({Money(1), Money(1), Money(1, "USD")}) == 2


@pytest.mark.parametrize("currency", ["UA", "UAHH", "12$", "", "  "])
def test_invalid_currency_rejected(currency):
    with pytest.raises(ValueError):
        Money(1, currency)


@pytest.mark.parametrize("kopecks", [1.5, "5", None, True])
def test_non_integer_kopecks_rejected(kopecks):
    with pytest.raises(TypeError):
        Money(kopecks)
