"""Задача 7.10: роздільні інтерфейси Readable і Writable."""
from abc import ABC, abstractmethod


def _require_str(value, name):
    """Повернути value, якщо це рядок (порожній дозволений)."""
    if not isinstance(value, str):
        raise TypeError(f"{name} має бути рядком")
    return value


class Readable(ABC):
    """Інтерфейс «можна прочитати»."""

    @abstractmethod
    def read(self):
        """Повернути весь вміст як рядок."""


class Writable(ABC):
    """Інтерфейс «можна записати»."""

    @abstractmethod
    def write(self, text):
        """Дописати text у кінець."""


class MemoryFile(Readable, Writable):
    """Файл у пам'яті: читається й записується."""

    def __init__(self, content=""):
        """Створити файл із початковим вмістом."""
        self._content = _require_str(content, "content")

    def read(self):
        """Весь вміст файлу."""
        return self._content

    def write(self, text):
        """Дописати text у кінець файлу."""
        self._content += _require_str(text, "text")


class ReadOnlyFile(Readable):
    """Файл лише для читання."""

    def __init__(self, content=""):
        """Створити файл із незмінним вмістом."""
        self._content = _require_str(content, "content")

    def read(self):
        """Весь вміст файлу."""
        return self._content


def copy(src, dst):
    """Скопіювати вміст src у dst; повертає кількість символів.

    Обидва типи перевіряються до читання й запису (інакше TypeError).
    """
    if not isinstance(src, Readable):
        raise TypeError("src має бути Readable")
    if not isinstance(dst, Writable):
        raise TypeError("dst має бути Writable")
    text = src.read()
    dst.write(text)
    return len(text)


if __name__ == "__main__":
    source, target = ReadOnlyFile("привіт"), MemoryFile("> ")
    print(copy(source, target), target.read())  # 6 > привіт
    try:
        copy(target, source)
    except TypeError as error:
        print("Помилка:", error)  # Помилка: dst має бути Writable
