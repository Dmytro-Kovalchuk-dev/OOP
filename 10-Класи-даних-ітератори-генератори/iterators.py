"""Задача 10.4: Fibonacci (ітератор) і Countdown (ітерований клас)."""
from validators import require_int


def _require_count(n):
    """Перевірити, що n — невід'ємне ціле."""
    if require_int(n, "n") < 0:
        raise ValueError("n не може бути від'ємним")
    return n


class Fibonacci:
    """Ітератор перших n чисел Фібоначчі. Вичерпується після обходу."""

    def __init__(self, n):
        """Створити ітератор на n чисел."""
        self._left = _require_count(n)
        self._current, self._next = 0, 1

    def __iter__(self):
        return self

    def __next__(self):
        if self._left == 0:
            raise StopIteration
        self._left -= 1
        value = self._current
        self._current, self._next = self._next, self._current + self._next
        return value


class Countdown:
    """Ітерований клас: n, n-1, …, 1. Кожен обхід починається заново."""

    def __init__(self, n):
        """Запам'ятати n (ітератор тут не зберігається)."""
        self._n = _require_count(n)

    def __iter__(self):
        yield from range(self._n, 0, -1)
