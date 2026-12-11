"""Задача 3.6: термостат із обмеженням цільової температури."""
from validators import require_number

DEFAULT_MIN = 10
DEFAULT_MAX = 30
DEFAULT_TARGET = 20


class Thermostat:
    """Термостат; цільова температура завжди в межах [min_t, max_t].

    Значення поза діапазоном не відхиляється, а обмежується (clamp).
    """

    def __init__(self, min_t=DEFAULT_MIN, max_t=DEFAULT_MAX,
                 target=DEFAULT_TARGET):
        """Створити термостат; min_t має бути меншим за max_t."""
        if require_number(min_t, "min_t") >= require_number(max_t, "max_t"):
            raise ValueError("min_t має бути меншим за max_t")
        self._min_t = min_t
        self._max_t = max_t
        self.target = target

    @property
    def min_t(self):
        """Нижня межа діапазону (лише читання)."""
        return self._min_t

    @property
    def max_t(self):
        """Верхня межа діапазону (лише читання)."""
        return self._max_t

    @property
    def target(self):
        """Цільова температура; нове значення обмежується діапазоном."""
        return self._target

    @target.setter
    def target(self, value):
        value = require_number(value, "target")
        self._target = min(max(value, self._min_t), self._max_t)

    def heating_needed(self, current):
        """Чи потрібне опалення: поточна температура нижча за цільову."""
        return require_number(current, "current") < self._target


if __name__ == "__main__":
    a, b = Thermostat(), Thermostat(15, 25, 40)
    a.target = -5
    print(a.target, b.target)  # 10 25
    print(a.heating_needed(9), a.heating_needed(10))  # True False
    print(b.heating_needed(20), b.min_t, b.max_t)  # True 15 25
