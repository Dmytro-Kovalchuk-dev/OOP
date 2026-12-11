"""Задача 3.5: прямокутник із захищеними сторонами."""
from validators import require_positive


class Rectangle:
    """Прямокутник; сторони завжди додатні, площа й периметр обчислюються."""

    def __init__(self, width, height):
        """Створити прямокутник із додатними сторонами."""
        self.width = width
        self.height = height

    @property
    def width(self):
        """Ширина (> 0)."""
        return self._width

    @width.setter
    def width(self, value):
        self._width = require_positive(value, "width")

    @property
    def height(self):
        """Висота (> 0)."""
        return self._height

    @height.setter
    def height(self, value):
        self._height = require_positive(value, "height")

    @property
    def area(self):
        """Площа (лише читання)."""
        return self._width * self._height

    @property
    def perimeter(self):
        """Периметр (лише читання)."""
        return 2 * (self._width + self._height)


if __name__ == "__main__":
    a, b = Rectangle(3, 4), Rectangle(2.5, 2)
    print(a.area, a.perimeter, b.area)  # 12 14 5.0
    a.width = 10
    print(a.area, b.width)  # 40 2.5
