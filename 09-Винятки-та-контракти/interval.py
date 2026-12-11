"""Задача 9.8: Interval з інваріантом lo <= hi."""
from validators import require_number


class InvariantError(Exception):
    """Порушення інваріанта; lo і hi — значення, що були відхилені."""

    def __init__(self, lo, hi):
        super().__init__(f"порушено інваріант lo <= hi: {lo} > {hi}")
        self.lo = lo
        self.hi = hi


class Interval:
    """Відрізок [lo, hi] з інваріантом lo <= hi.

    Кожна зміна йде через _replace: або нові межі коректні й
    застосовуються разом, або об'єкт лишається без змін.
    """

    def __init__(self, lo, hi):
        """Створити відрізок; lo > hi — InvariantError."""
        self._replace(require_number(lo, "lo"), require_number(hi, "hi"))

    @property
    def lo(self):
        """Ліва межа."""
        return self._lo

    @property
    def hi(self):
        """Права межа."""
        return self._hi

    def _replace(self, lo, hi):
        if lo > hi:
            raise InvariantError(lo, hi)
        self._lo, self._hi = lo, hi

    def shift(self, d):
        """Зсунути обидві межі на d."""
        d = require_number(d, "d")
        self._replace(self._lo + d, self._hi + d)

    def widen(self, k):
        """Розширити на k з кожного боку (від'ємне k — звузити)."""
        k = require_number(k, "k")
        self._replace(self._lo - k, self._hi + k)

    def set_lo(self, x):
        """Задати ліву межу."""
        self._replace(require_number(x, "x"), self._hi)

    def set_hi(self, x):
        """Задати праву межу."""
        self._replace(self._lo, require_number(x, "x"))
