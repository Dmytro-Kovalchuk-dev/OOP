"""Задача 4.9: гроші (копійки + валюта)."""
from functools import total_ordering

from money_utils import normalize_currency, scale_kopecks
from validators import is_number, require_int

KOPECKS_PER_UNIT = 100
DEFAULT_CURRENCY = "UAH"


@total_ordering
class Money:
    """Незмінна сума в копійках у заданій валюті (може бути від'ємною).

    Додавати, віднімати й порівнювати можна лише суми однієї валюти.
    """

    def __init__(self, kopecks=0, currency=DEFAULT_CURRENCY):
        """Створити суму; валюта — три латинські літери (UAH, USD)."""
        self._currency = normalize_currency(currency)
        self._kopecks = require_int(kopecks, "kopecks")

    @property
    def kopecks(self):
        """Сума в копійках."""
        return self._kopecks

    @property
    def currency(self):
        """Код валюти."""
        return self._currency

    def _require_same_currency(self, other):
        """Кинути ValueError, якщо валюти різні."""
        if self._currency != other._currency:
            raise ValueError("різні валюти: операція неможлива")

    def __add__(self, other):
        """Сума двох сум однієї валюти."""
        if not isinstance(other, Money):
            return NotImplemented
        self._require_same_currency(other)
        return Money(self._kopecks + other._kopecks, self._currency)

    def __radd__(self, other):
        """Підтримка sum(): 0 + Money дає копію Money."""
        if is_number(other) and other == 0:
            return Money(self._kopecks, self._currency)
        return NotImplemented

    def __sub__(self, other):
        """Різниця двох сум однієї валюти."""
        if not isinstance(other, Money):
            return NotImplemented
        self._require_same_currency(other)
        return Money(self._kopecks - other._kopecks, self._currency)

    def __mul__(self, factor):
        """Множення на число з округленням до копійки."""
        if not is_number(factor):
            return NotImplemented
        return Money(scale_kopecks(self._kopecks, factor), self._currency)

    __rmul__ = __mul__  # множення на число комутативне

    def __eq__(self, other):
        """Рівність: однакові копійки й валюта."""
        if not isinstance(other, Money):
            return NotImplemented
        return (self._kopecks, self._currency) == (
            other._kopecks, other._currency)

    def __lt__(self, other):
        """Менше; для різних валют — ValueError."""
        if not isinstance(other, Money):
            return NotImplemented
        self._require_same_currency(other)
        return self._kopecks < other._kopecks

    def __hash__(self):
        """Хеш узгоджений з рівністю."""
        return hash((self._kopecks, self._currency))

    def __bool__(self):
        """True, якщо сума ненульова."""
        return self._kopecks != 0

    def __str__(self):
        """Вигляд 12.50 UAH."""
        sign = "-" if self._kopecks < 0 else ""
        units, rest = divmod(abs(self._kopecks), KOPECKS_PER_UNIT)
        return f"{sign}{units}.{rest:02d} {self._currency}"

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Money({self._kopecks}, {self._currency!r})"


if __name__ == "__main__":
    print(Money(1250) + Money(50), 2 * Money(5), sum([Money(1), Money(2)]))
