"""Задача 7.3 (частина 1): інтерфейс сховища, пам'ять і backup()."""
from abc import ABC, abstractmethod

from validators import require_text


class Storage(ABC):
    """Інтерфейс сховища «ключ → значення»."""

    @abstractmethod
    def save(self, key, value):
        """Зберегти значення за ключем (перезаписує наявне)."""

    @abstractmethod
    def load(self, key):
        """Значення за ключем; немає ключа — KeyError."""

    @abstractmethod
    def delete(self, key):
        """Видалити ключ; немає ключа — KeyError."""

    @abstractmethod
    def keys(self):
        """Список усіх ключів."""


class MemoryStorage(Storage):
    """Сховище в пам'яті на основі словника."""

    def __init__(self):
        """Створити порожнє сховище."""
        self._data = {}

    def save(self, key, value):
        """Зберегти значення; ключ — непорожній рядок."""
        self._data[require_text(key, "key")] = value

    def load(self, key):
        """Значення за ключем (KeyError, якщо немає)."""
        return self._data[key]

    def delete(self, key):
        """Видалити ключ (KeyError, якщо немає)."""
        del self._data[key]

    def keys(self):
        """Копія списку ключів у порядку додавання."""
        return list(self._data)


def backup(src, dst):
    """Скопіювати всі пари зі src у dst; повертає кількість скопійованих.

    Працює з будь-якими реалізаціями інтерфейсу Storage.
    """
    for storage in (src, dst):
        if not isinstance(storage, Storage):
            raise TypeError("src і dst мають бути сховищами (Storage)")
    copied = 0
    for key in src.keys():
        dst.save(key, src.load(key))
        copied += 1
    return copied


if __name__ == "__main__":
    source, target = MemoryStorage(), MemoryStorage()
    source.save("a", 1)
    source.save("b", [1, 2])
    print(backup(source, target), target.keys(), target.load("b"))
    # 2 ['a', 'b'] [1, 2]
