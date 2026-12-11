"""Задача 13.6 (частина 2): стратегія-лічильник (розширення без змін)."""
from sort_strategies import SortStrategy


class _Counted:
    """Значення, що рахує кожне порівняння «<»."""

    def __init__(self, value, owner):
        self.value, self.owner = value, owner

    def __lt__(self, other):
        self.owner.comparisons += 1
        return self.value < other.value


class CountingStrategy(SortStrategy):
    """Strategy-декоратор: сортує через іншу стратегію й рахує порівняння
    (comparisons накопичується між викликами)."""

    def __init__(self, inner):
        """Обгорнути іншу стратегію."""
        if not isinstance(inner, SortStrategy):
            raise TypeError("inner має бути SortStrategy")
        self._inner = inner
        self.comparisons = 0

    def sort(self, items):
        """Відсортувати й додати кількість порівнянь до лічильника."""
        wrapped = [_Counted(item, self) for item in items]
        return [counted.value for counted in self._inner.sort(wrapped)]
