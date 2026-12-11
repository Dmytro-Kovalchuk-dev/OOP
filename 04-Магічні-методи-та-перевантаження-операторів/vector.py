"""Задача 4.1: двовимірний вектор."""
import math

from validators import is_number, require_number


class Vector:
    """Незмінний двовимірний вектор (x, y).

    Оператори повертають нові вектори й не змінюють операндів.
    """

    def __init__(self, x=0, y=0):
        """Створити вектор зі скінченними координатами."""
        self._x = require_number(x, "x")
        self._y = require_number(y, "y")

    @property
    def x(self):
        """Координата x (лише читання)."""
        return self._x

    @property
    def y(self):
        """Координата y (лише читання)."""
        return self._y

    def dot(self, other):
        """Скалярний добуток із іншим вектором."""
        if not isinstance(other, Vector):
            raise TypeError("other має бути вектором")
        return self._x * other._x + self._y * other._y

    def __add__(self, other):
        """Покоординатна сума векторів."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self._x + other._x, self._y + other._y)

    def __sub__(self, other):
        """Покоординатна різниця векторів."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self._x - other._x, self._y - other._y)

    def __mul__(self, k):
        """Множення вектора на число: vector * k."""
        if not is_number(k):
            return NotImplemented
        return Vector(self._x * k, self._y * k)

    # Множення на число комутативне, тому k * vector працює так само.
    __rmul__ = __mul__

    def __neg__(self):
        """Протилежний вектор."""
        return Vector(-self._x, -self._y)

    def __abs__(self):
        """Довжина вектора."""
        return math.hypot(self._x, self._y)

    def __eq__(self, other):
        """Рівність за координатами."""
        if not isinstance(other, Vector):
            return NotImplemented
        return (self._x, self._y) == (other._x, other._y)

    def __hash__(self):
        """Хеш узгоджений з рівністю (вектор незмінний)."""
        return hash((self._x, self._y))

    def __str__(self):
        """Вигляд (x, y)."""
        return f"({self._x}, {self._y})"

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Vector({self._x!r}, {self._y!r})"


if __name__ == "__main__":
    a, b = Vector(1, 2), Vector(3, 4)
    print(a + b, a - b, 2 * a, a * 3, -a)
    # (4, 6) (-2, -2) (2, 4) (3, 6) (-1, -2)
    print(abs(b), a.dot(b), a == Vector(1, 2), repr(a))
    # 5.0 11 True Vector(1, 2)
