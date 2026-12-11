import pytest

from beverages import AddOn, Beverage, Caramel, Espresso, Milk, Sugar, Tea


def test_base_beverages():
    assert (Espresso().description(), Espresso().cost()) == ("Еспресо", 50)
    assert (Tea().description(), Tea().cost()) == ("Чай", 30)


def test_decorators_stack_in_any_order():
    first = Sugar(Milk(Espresso()))
    second = Milk(Sugar(Espresso()))
    assert first.cost() == second.cost() == 65
    assert first.description() == "Еспресо, молоко, цукор"
    assert second.description() == "Еспресо, цукор, молоко"


def test_same_decorator_can_be_applied_twice():
    double = Sugar(Sugar(Tea()))
    assert double.cost() == 40 and double.description() == "Чай, цукор, цукор"


def test_decorated_is_still_a_beverage():
    assert isinstance(Caramel(Milk(Tea())), Beverage)


def test_new_decorator_without_changing_existing_code():
    class Vanilla(AddOn):
        NAME, PRICE = "ваніль", 20

    drink = Vanilla(Caramel(Espresso()))
    assert drink.cost() == 85 and drink.description().endswith("ваніль")


def test_decorator_requires_a_beverage():
    with pytest.raises(TypeError):
        Milk("молоко")
    with pytest.raises(TypeError):
        Beverage()
