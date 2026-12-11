"""Задача 1.2: прямокутник."""
from validators import require_positive


class Rectangle:
    """Прямокутник із додатними шириною та висотою.

    Вміє рахувати площу, периметр і перевіряти, чи є квадратом.
    """

    def __init__(self, width, height):
        self.width = require_positive(width, "width")
        self.height = require_positive(height, "height")

    def area(self):
        """Площа прямокутника."""
        return self.width * self.height

    def perimeter(self):
        """Периметр прямокутника."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Чи рівні ширина та висота."""
        return self.width == self.height


if __name__ == "__main__":
    a, b, c = Rectangle(3, 4), Rectangle(5, 5), Rectangle(2.5, 2)
    print("a:", a.area(), a.perimeter(), a.is_square())  # 12 14 False
    print("b:", b.area(), b.perimeter(), b.is_square())  # 25 20 True
    a.width = 10
    print("a.width:", a.width, "| b.width:", b.width, "| c:", c.area())
