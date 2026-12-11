"""Задача 7.3 (частина 2): обгортка, що рахує операції."""
from storage import MemoryStorage, Storage, backup


class CountingStorage(Storage):
    """Обгортка над будь-яким Storage: рахує виклики save/load/delete/keys.

    Рахуються всі виклики, зокрема й невдалі (наприклад, load без ключа).
    """

    def __init__(self, inner):
        """Обгорнути сховище inner (має бути Storage)."""
        if not isinstance(inner, Storage):
            raise TypeError("inner має бути сховищем (Storage)")
        self._inner = inner
        self._counts = {"save": 0, "load": 0, "delete": 0, "keys": 0}

    @property
    def counts(self):
        """Копія лічильників за видами операцій."""
        return dict(self._counts)

    @property
    def total(self):
        """Загальна кількість викликів."""
        return sum(self._counts.values())

    def save(self, key, value):
        """Порахувати виклик і зберегти у внутрішньому сховищі."""
        self._counts["save"] += 1
        self._inner.save(key, value)

    def load(self, key):
        """Порахувати виклик і прочитати з внутрішнього сховища."""
        self._counts["load"] += 1
        return self._inner.load(key)

    def delete(self, key):
        """Порахувати виклик і видалити з внутрішнього сховища."""
        self._counts["delete"] += 1
        self._inner.delete(key)

    def keys(self):
        """Порахувати виклик і повернути ключі внутрішнього сховища."""
        self._counts["keys"] += 1
        return self._inner.keys()


if __name__ == "__main__":
    counting = CountingStorage(MemoryStorage())
    counting.save("a", 1)
    counting.save("b", 2)
    target = MemoryStorage()
    print(backup(counting, target), counting.counts, counting.total)
    # 2 {'save': 2, 'load': 2, 'delete': 0, 'keys': 1} 5
