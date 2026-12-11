"""Задача 7.8: послідовність на основі collections.abc.Sequence."""
import operator
from collections.abc import Sequence

from validators import require_int, require_non_negative


class Countdown(Sequence):
    """Зворотний відлік n, n-1, ..., 1 (для n = 0 — порожній).

    Клас визначає лише __len__ і __getitem__; обхід, in, index, count,
    reversed успадковано від Sequence «безкоштовно».
    """

    def __init__(self, n):
        """Створити відлік від n (ціле число >= 0)."""
        self._n = require_non_negative(require_int(n, "n"), "n")

    def __len__(self):
        """Кількість елементів."""
        return self._n

    def __getitem__(self, index):
        """Елемент за індексом (підтримуються й від'ємні індекси)."""
        position = operator.index(index)
        if not -self._n <= position < self._n:
            raise IndexError("індекс поза межами відліку")
        return self._n - position % self._n


if __name__ == "__main__":
    countdown = Countdown(5)
    print(list(countdown), len(countdown), countdown[0], countdown[-1])
    # [5, 4, 3, 2, 1] 5 5 1
    print(3 in countdown, 9 in countdown)  # True False
    print(countdown.index(2), countdown.count(4))  # 3 1
    print(list(reversed(countdown)), list(Countdown(0)))  # [1, 2, 3, 4, 5] []
