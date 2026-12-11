"""Задача 9.7 (частина 2): isqrt і Stack із контрактами."""
from contracts import ensures, requires


def _is_natural(n):
    """True для цілого n >= 0 (bool не рахується)."""
    return isinstance(n, int) and not isinstance(n, bool) and n >= 0


@requires(_is_natural, "n має бути цілим і не меншим за 0")
@ensures(lambda r, n: r * r <= n < (r + 1) * (r + 1),
         "r*r <= n < (r+1)*(r+1)")
def isqrt(n):
    """Цілий квадратний корінь n (бінарний пошук)."""
    low, high = 0, n
    while low < high:
        mid = (low + high + 1) // 2
        if mid * mid <= n:
            low = mid
        else:
            high = mid - 1
    return low


class Stack:
    """Стек, у якого pop() має контракт «стек не порожній»."""

    def __init__(self):
        """Створити порожній стек."""
        self._items = []

    def push(self, item):
        """Покласти елемент."""
        self._items.append(item)

    def size(self):
        """Кількість елементів."""
        return len(self._items)

    @requires(lambda self: self.size() > 0, "стек не порожній")
    def pop(self):
        """Зняти верхній елемент."""
        return self._items.pop()
