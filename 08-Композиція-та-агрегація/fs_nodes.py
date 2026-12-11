"""Задача 8.9 (частина 1): вузли файлової системи Node і File."""
from abc import ABC, abstractmethod

from validators import require_int, require_text


def _check_name(name):
    """Назва — непорожній рядок без символу «/»."""
    if "/" in require_text(name, "name"):
        raise ValueError("назва не може містити «/»")
    return name


class Node(ABC):
    """Вузол файлової системи: файл або папка."""

    def __init__(self, name):
        self._name = _check_name(name)

    @property
    def name(self):
        """Назва вузла."""
        return self._name

    @abstractmethod
    def total_size(self):
        """Сумарний розмір."""

    @abstractmethod
    def count_files(self):
        """Кількість файлів."""

    @abstractmethod
    def _find(self, name, parent_path):
        """Пошук із відомим шляхом до батька."""

    def find(self, name):
        """Шлях «root/dir/file» першого вузла з такою назвою або None."""
        return self._find(name, "")

    def _path(self, parent_path):
        return f"{parent_path}/{self.name}" if parent_path else self.name


class File(Node):
    """Файл: назва й розмір."""

    def __init__(self, name, size):
        """Створити файл розміром size >= 0 байт."""
        super().__init__(name)
        if require_int(size, "size") < 0:
            raise ValueError("size не може бути від'ємним")
        self._size = size

    def total_size(self):
        return self._size

    def count_files(self):
        return 1

    def _find(self, name, parent_path):
        return self._path(parent_path) if name == self.name else None
