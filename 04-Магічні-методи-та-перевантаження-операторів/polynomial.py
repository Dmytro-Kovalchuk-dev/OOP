"""Задача 4.6: многочлен."""
from itertools import zip_longest

from validators import require_number


def _term(coefficient, power):
    """Одночлен без знака: 2x^3, x, 5."""
    magnitude = abs(coefficient)
    if power == 0:
        return f"{magnitude}"
    prefix = "" if magnitude == 1 else f"{magnitude}"
    return prefix + ("x" if power == 1 else f"x^{power}")


class Polynomial:
    """Незмінний многочлен a0 + a1·x + a2·x² + ...

    Старші нульові коефіцієнти відкидаються. Степінь нульового
    многочлена вважається 0.
    """

    def __init__(self, coefficients):
        """Створити многочлен із коефіцієнтів від a0 (не порожніх)."""
        values = [require_number(c, "coefficient") for c in coefficients]
        if not values:
            raise ValueError("потрібен хоча б один коефіцієнт")
        while len(values) > 1 and values[-1] == 0:
            values.pop()
        self._coeffs = tuple(values)

    @property
    def coefficients(self):
        """Коефіцієнти від a0 (кортеж)."""
        return self._coeffs

    @property
    def degree(self):
        """Степінь многочлена."""
        return len(self._coeffs) - 1

    def __add__(self, other):
        """Сума многочленів."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        pairs = zip_longest(self._coeffs, other._coeffs, fillvalue=0)
        return Polynomial([a + b for a, b in pairs])

    def __mul__(self, other):
        """Добуток многочленів."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        result = [0] * (self.degree + other.degree + 1)
        for i, a in enumerate(self._coeffs):
            for j, b in enumerate(other._coeffs):
                result[i + j] += a * b
        return Polynomial(result)

    def __call__(self, x):
        """Значення многочлена в точці x (схема Горнера)."""
        require_number(x, "x")
        result = 0
        for coefficient in reversed(self._coeffs):
            result = result * x + coefficient
        return result

    def __eq__(self, other):
        """Рівність за коефіцієнтами."""
        if not isinstance(other, Polynomial):
            return NotImplemented
        return self._coeffs == other._coeffs

    def __hash__(self):
        """Хеш узгоджений з рівністю."""
        return hash(self._coeffs)

    def __str__(self):
        """Вигляд 1 + 2x^2 (члени від молодшого до старшого)."""
        terms = [(c, p) for p, c in enumerate(self._coeffs) if c != 0]
        if not terms:
            return "0"
        first, power = terms[0]
        text = ("-" if first < 0 else "") + _term(first, power)
        for coefficient, power in terms[1:]:
            sign = " - " if coefficient < 0 else " + "
            text += sign + _term(coefficient, power)
        return text

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Polynomial({list(self._coeffs)!r})"


if __name__ == "__main__":
    p, q = Polynomial([1, 0, 2]), Polynomial([-1, 1])
    print(p, "|", q, "|", p + q, "|", p * q)
    # 1 + 2x^2 | -1 + x | x + 2x^2 | -1 + x - 2x^2 + 2x^3
    print(p(3), p.degree, repr(q))  # 19 2 Polynomial([-1, 1])
