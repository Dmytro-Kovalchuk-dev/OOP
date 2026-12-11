"""Задача 4.5: комплексне число."""
import math

from validators import is_number, require_number


def _coerce(value):
    """Complex для Complex або дійсного числа, інакше None."""
    if isinstance(value, Complex):
        return value
    return Complex(value) if is_number(value) else None


class Complex:
    """Незмінне комплексне число real + imag·i.

    Операції працюють і з дійсними числами: c + 2, 2 + c, 2 * c.
    """

    def __init__(self, real=0, imag=0):
        """Створити число зі скінченними частинами."""
        self._real = require_number(real, "real")
        self._imag = require_number(imag, "imag")

    @property
    def real(self):
        """Дійсна частина."""
        return self._real

    @property
    def imag(self):
        """Уявна частина."""
        return self._imag

    def conjugate(self):
        """Спряжене число."""
        return Complex(self._real, -self._imag)

    def __add__(self, other):
        """Сума з Complex або дійсним числом."""
        value = _coerce(other)
        if value is None:
            return NotImplemented
        return Complex(self._real + value._real, self._imag + value._imag)

    __radd__ = __add__  # додавання комутативне

    def __sub__(self, other):
        """Різниця з Complex або дійсним числом."""
        value = _coerce(other)
        if value is None:
            return NotImplemented
        return Complex(self._real - value._real, self._imag - value._imag)

    def __rsub__(self, other):
        """Різниця number - self."""
        value = _coerce(other)
        return NotImplemented if value is None else value - self

    def __mul__(self, other):
        """Добуток із Complex або дійсним числом."""
        value = _coerce(other)
        if value is None:
            return NotImplemented
        return Complex(
            self._real * value._real - self._imag * value._imag,
            self._real * value._imag + self._imag * value._real,
        )

    __rmul__ = __mul__  # множення комутативне

    def __abs__(self):
        """Модуль числа."""
        return math.hypot(self._real, self._imag)

    def __eq__(self, other):
        """Рівність із Complex або дійсним числом."""
        value = _coerce(other)
        if value is None:
            return NotImplemented
        return (self._real, self._imag) == (value._real, value._imag)

    def __hash__(self):
        """Хеш збігається з хешем вбудованого complex (і з int/float)."""
        return hash(complex(self._real, self._imag))

    def __str__(self):
        """Вигляд 3+4i або 3-4i."""
        return f"{self._real}{self._imag:+}i"

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Complex({self._real!r}, {self._imag!r})"


if __name__ == "__main__":
    a, b = Complex(1, 2), Complex(3, -4)
    print(a + b, a - b, a * b, 2 + a, 2 * a)  # 4-2i -2+6i 11+2i 3+2i 2+4i
    print(abs(b), a.conjugate(), Complex(2) == 2, repr(a))
