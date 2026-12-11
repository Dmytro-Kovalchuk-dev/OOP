"""Задача 13.3: патерн Builder (PizzaBuilder, PizzaDirector)."""
from dataclasses import dataclass

from validators import require_text

SIZES = ("small", "medium", "large")


@dataclass(frozen=True)
class Pizza:
    """Незмінна піца: розмір, соус, начинки (кортеж)."""

    size: str
    sauce: str
    toppings: tuple


class PizzaBuilder:
    """Builder: збирає піцу крок за кроком (методи повертають self)."""

    def __init__(self):
        """Створити порожній білдер."""
        self._reset()

    def _reset(self):
        self._size, self._sauce, self._toppings = None, None, []

    def size(self, value):
        """Задати розмір зі SIZES."""
        if value not in SIZES:
            raise ValueError(f"розмір має бути одним із {SIZES}")
        self._size = value
        return self

    def sauce(self, value):
        """Задати соус."""
        self._sauce = require_text(value, "sauce")
        return self

    def topping(self, value):
        """Додати начинку."""
        self._toppings.append(require_text(value, "topping"))
        return self

    def build(self):
        """Повернути Pizza; без розміру чи соусу — ValueError."""
        required = (("size", self._size), ("sauce", self._sauce))
        missing = [name for name, value in required if value is None]
        if missing:
            raise ValueError(f"не задано: {', '.join(missing)}")
        pizza = Pizza(self._size, self._sauce, tuple(self._toppings))
        self._reset()
        return pizza


class PizzaDirector:
    """Director: готові рецепти поверх будь-якого білдера."""

    def margherita(self, builder):
        """Маргарита."""
        return builder.size("medium").sauce("tomato").topping(
            "mozzarella").build()

    def pepperoni(self, builder):
        """Пепероні."""
        return builder.size("large").sauce("tomato").topping(
            "mozzarella").topping("pepperoni").build()

    def veggie(self, builder):
        """Овочева."""
        return builder.size("small").sauce("cream").topping(
            "mushrooms").topping("peppers").build()
