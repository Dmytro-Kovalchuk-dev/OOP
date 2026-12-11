"""Задача 3.9: коло з кешованою площею."""
import math

from validators import require_positive


class Circle:
    """Коло, площа якого рахується лише після зміни радіуса.

    compute_count показує, скільки разів площу справді обчислювали.
    """

    def __init__(self, radius):
        """Створити коло з додатним радіусом."""
        self._radius = None
        self._area = None
        self._compute_count = 0
        self.radius = radius

    @property
    def radius(self):
        """Радіус (> 0); зміна скидає кеш площі."""
        return self._radius

    @radius.setter
    def radius(self, value):
        value = require_positive(value, "radius")
        if value != self._radius:
            self._radius = value
            self._area = None

    @property
    def area(self):
        """Площа кола (кешується до наступної зміни радіуса)."""
        if self._area is None:
            self._area = math.pi * self._radius ** 2
            self._compute_count += 1
        return self._area

    @property
    def compute_count(self):
        """Скільки разів площу було обчислено (лише читання)."""
        return self._compute_count


if __name__ == "__main__":
    a, b = Circle(1), Circle(2)
    print(round(a.area, 2), round(a.area, 2), a.compute_count)  # 3.14 3.14 1
    a.radius = 3
    print(round(a.area, 2), a.compute_count)  # 28.27 2
    print(b.compute_count)  # 0: площу b ще не рахували
