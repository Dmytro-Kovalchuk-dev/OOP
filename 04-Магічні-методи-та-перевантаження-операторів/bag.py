"""Задача 4.10: мультимножина (мішок)."""
from validators import require_int, require_non_negative


class Bag:
    """Мультимножина: кожен елемент має кількість входжень.

    bag["a"] дає кількість (0, якщо немає); bag["a"] = n задає її.
    Об'єкт змінюваний, тому нехешований.
    """

    def __init__(self, items=None):
        """Створити мішок з ітерованого набору елементів (з повторами)."""
        self._counts = {}
        for item in items or ():
            self[item] += 1

    def __getitem__(self, item):
        """Кількість елемента (0, якщо його немає)."""
        return self._counts.get(item, 0)

    def __setitem__(self, item, count):
        """Задати кількість; 0 прибирає елемент, від'ємна — ValueError."""
        if require_non_negative(require_int(count, "count"), "count") == 0:
            self._counts.pop(item, None)
        else:
            self._counts[item] = count

    def __len__(self):
        """Сума всіх кількостей."""
        return sum(self._counts.values())

    def __contains__(self, item):
        """Чи є елемент хоча б раз."""
        return item in self._counts

    def __iter__(self):
        """Обхід елементів із повторами."""
        for item, count in self._counts.items():
            yield from [item] * count

    def __add__(self, other):
        """Новий мішок: кількості обох мішків додаються."""
        if not isinstance(other, Bag):
            return NotImplemented
        merged = Bag()
        merged._counts = dict(self._counts)
        for item, count in other._counts.items():
            merged[item] += count
        return merged

    def __eq__(self, other):
        """Рівність: однакові кількості кожного елемента."""
        if not isinstance(other, Bag):
            return NotImplemented
        return self._counts == other._counts

    __hash__ = None  # змінюваний об'єкт не можна хешувати

    def __str__(self):
        """Вигляд Bag(a×2, b×1)."""
        parts = (f"{item}×{count}" for item, count in self._counts.items())
        return f"Bag({', '.join(parts)})"

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Bag({list(self)!r})"


if __name__ == "__main__":
    a, b = Bag("aab"), Bag(["b", "c"])
    a["z"] = 5
    a["z"] = 0  # нуль прибирає елемент
    print(a, b, a + b, a["a"], a["x"], len(a + b))  # ... 2 0 5
    print("c" in a, "c" in a + b, sorted(a + b), a == Bag("baa"))
