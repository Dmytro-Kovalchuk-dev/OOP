import pytest

from money import Money


def test_comparisons():
    small, big = Money(100), Money(200)
    assert small < big and small <= big
    assert big > small and big >= small
    assert sorted([big, small]) == [small, big]


def test_comparison_of_different_currencies():
    assert Money(1, "UAH") != Money(1, "USD")
    with pytest.raises(ValueError):
        Money(1, "UAH") < Money(2, "USD")


def test_bool_is_true_for_non_zero_amount():
    assert Money(1)
    assert Money(-1)
    assert not Money(0)
    assert not Money()


def test_sum_of_money_list():
    total = sum([Money(100), Money(250), Money(50)])
    assert total == Money(400)
    assert isinstance(total, Money)
    assert sum([Money(7)]) == Money(7)
    assert sum([]) == 0


def test_radd_accepts_only_zero():
    assert 0 + Money(5) == Money(5)
    assert Money(5).__radd__(1) is NotImplemented
    assert Money(5).__radd__(True) is NotImplemented
    with pytest.raises(TypeError):
        5 + Money(5)
