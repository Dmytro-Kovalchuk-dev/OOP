from dataclasses import FrozenInstanceError

import pytest

from pizza import Pizza, PizzaBuilder, PizzaDirector


def test_builder_builds_immutable_pizza():
    pizza = PizzaBuilder().size("large").sauce("bbq").topping(
        "ham").topping("corn").build()
    assert pizza == Pizza("large", "bbq", ("ham", "corn"))
    with pytest.raises(FrozenInstanceError):
        pizza.size = "small"


def test_required_parameters_are_checked():
    with pytest.raises(ValueError) as info:
        PizzaBuilder().build()
    assert "size" in str(info.value) and "sauce" in str(info.value)
    with pytest.raises(ValueError):
        PizzaBuilder().size("small").build()


def test_toppings_are_optional():
    assert PizzaBuilder().size("small").sauce("cream").build().toppings == ()


def test_builder_is_reusable_after_build():
    builder = PizzaBuilder()
    builder.size("small").sauce("cream").topping("a").build()
    second = builder.size("medium").sauce("tomato").build()
    assert second.toppings == ()


def test_director_recipes():
    director = PizzaDirector()
    assert director.margherita(PizzaBuilder()).toppings == ("mozzarella",)
    assert director.pepperoni(PizzaBuilder()).size == "large"
    assert "mushrooms" in director.veggie(PizzaBuilder()).toppings


def test_new_recipe_without_changing_director():
    class HawaiianDirector(PizzaDirector):
        def hawaiian(self, builder):
            return builder.size("medium").sauce("tomato").topping(
                "pineapple").build()

    assert HawaiianDirector().hawaiian(PizzaBuilder()).toppings == (
        "pineapple",)


def test_invalid_values():
    with pytest.raises(ValueError):
        PizzaBuilder().size("huge")
    with pytest.raises(ValueError):
        PizzaBuilder().sauce(" ")
