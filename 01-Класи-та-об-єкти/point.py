"""Задача 1.1: точка на площині."""
import math

from validators import require_number


class Point:
    """Точка на площині з координатами (x, y).

    Вміє рахувати відстань до іншої точки, зсуватися
    та перевіряти, чи є початком координат.
    """

    def __init__(self, x=0, y=0):
        self.x = require_number(x, "x")
        self.y = require_number(y, "y")

    def distance_to(self, other):
        """Евклідова відстань до іншої точки."""
        if not isinstance(other, Point):
            raise TypeError("other має бути об'єктом Point")
        return math.hypot(self.x - other.x, self.y - other.y)

    def move(self, dx, dy):
        """Зсунути точку на (dx, dy)."""
        self.x += require_number(dx, "dx")
        self.y += require_number(dy, "dy")

    def is_origin(self):
        """Чи це початок координат (0, 0)."""
        return self.x == 0 and self.y == 0


if __name__ == "__main__":
    a, b, c = Point(), Point(3, 4), Point(-1, 2)
    print("Відстань a→b:", a.distance_to(b))  # 5.0
    b.move(1, 1)
    print("b після зсуву:", b.x, b.y)  # 4 5
    print("a:", a.x, a.y, "| c:", c.x, c.y)  # a і c не змінились
    print("a — початок координат?", a.is_origin())  # True
    print("b — початок координат?", b.is_origin())  # False
