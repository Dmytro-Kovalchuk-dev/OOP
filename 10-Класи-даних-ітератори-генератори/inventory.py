"""Задача 10.10: Inventory на основі MutableMapping."""
from collections.abc import MutableMapping

from validators import require_int, require_text


class Inventory(MutableMapping):
    """Склад: артикул (sku) → кількість (ціле >= 0).

    Реалізовано лише 5 абстрактних методів; get, pop, popitem, update,
    setdefault, items, keys, values, ==, in дає MutableMapping.
    """

    def __init__(self, initial=None):
        """Створити склад (необов'язково з початковими даними)."""
        self._data = {}
        if initial:
            self.update(initial)

    def __getitem__(self, sku):
        return self._data[sku]

    def __setitem__(self, sku, quantity):
        require_text(sku, "sku")
        if require_int(quantity, "quantity") < 0:
            raise ValueError("quantity не може бути від'ємною")
        self._data[sku] = quantity

    def __delitem__(self, sku):
        del self._data[sku]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)

    def __repr__(self):
        return f"Inventory({self._data!r})"

    def total(self):
        """Загальна кількість одиниць на складі."""
        return sum(self._data.values())
