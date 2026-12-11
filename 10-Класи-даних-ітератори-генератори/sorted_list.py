"""Задача 10.6: SortedList."""
from bisect import bisect_left, insort


class SortedList:
    """Колекція, що завжди лишається відсортованою.

    Елементи мають бути порівнянними між собою (інакше TypeError).
    """

    def __init__(self, iterable=()):
        """Створити список із елементів iterable."""
        self._items = sorted(iterable)

    def add(self, value):
        """Вставити значення на правильне місце."""
        insort(self._items, value)

    def _find(self, value):
        """Індекс значення або -1 (двійковий пошук)."""
        index = bisect_left(self._items, value)
        if index < len(self._items) and self._items[index] == value:
            return index
        return -1

    def remove(self, value):
        """Видалити одне входження; ValueError, якщо його немає."""
        index = self._find(value)
        if index < 0:
            raise ValueError(f"{value!r} немає у списку")
        del self._items[index]

    def __contains__(self, value):
        return self._find(value) >= 0

    def __len__(self):
        return len(self._items)

    def __getitem__(self, index):
        return self._items[index]

    def __iter__(self):
        return iter(self._items)

    def __repr__(self):
        return f"SortedList({self._items!r})"
