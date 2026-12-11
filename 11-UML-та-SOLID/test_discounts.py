import pytest

from discounts import PriceCalculator, default_discounts
from employee_discount import EmployeeDiscount
from legacy import price


@pytest.mark.parametrize("kind", ["regular", "vip", "student"])
@pytest.mark.parametrize("amount", [0, 100, 99.9])
def test_behavior_is_preserved_against_legacy(kind, amount):
    calculator = PriceCalculator(default_discounts())
    assert calculator.price(kind, amount) == pytest.approx(
        price(kind, amount))


def test_new_discount_added_without_changing_existing_code():
    table = default_discounts()
    table["employee"] = EmployeeDiscount()
    calculator = PriceCalculator(table)
    assert calculator.price("employee", 100) == pytest.approx(70)
    assert calculator.price("vip", 100) == pytest.approx(80)


def test_default_calculator_does_not_know_employee():
    with pytest.raises(ValueError):
        PriceCalculator(default_discounts()).price("employee", 100)


def test_tables_are_independent():
    first = default_discounts()
    first["x"] = EmployeeDiscount()
    assert "x" not in default_discounts()


def test_invalid_amount():
    calculator = PriceCalculator(default_discounts())
    with pytest.raises(ValueError):
        calculator.price("vip", -1)
    with pytest.raises(TypeError):
        calculator.price("vip", "100")
