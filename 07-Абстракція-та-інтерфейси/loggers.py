"""Задача 7.7 (частина 1): інтерфейс Logger та його реалізації."""
from abc import ABC, abstractmethod

from validators import require_text

LEVELS = ("INFO", "WARNING", "ERROR")


class Logger(ABC):
    """Інтерфейс логера: log(level, msg), рівні INFO, WARNING, ERROR."""

    @abstractmethod
    def log(self, level, msg):
        """Записати повідомлення msg із рівнем level."""

    def _entry(self, level, msg):
        """Перевірити дані й повернути рядок «РІВЕНЬ: повідомлення»."""
        if level not in LEVELS:
            raise ValueError(f"level має бути одним із {LEVELS}")
        return f"{level}: {require_text(msg, 'msg')}"


class ListLogger(Logger):
    """Зберігає записи у списку (зручно для тестів)."""

    def __init__(self):
        """Створити порожній логер."""
        self._lines = []

    @property
    def lines(self):
        """Копія списку записів."""
        return list(self._lines)

    def log(self, level, msg):
        """Додати запис до списку."""
        self._lines.append(self._entry(level, msg))


class StreamLogger(Logger):
    """Пише записи в потік (будь-який об'єкт із методом write)."""

    def __init__(self, stream):
        """Створити логер для потоку stream."""
        if not callable(getattr(stream, "write", None)):
            raise TypeError("stream має мати метод write()")
        self._stream = stream

    def log(self, level, msg):
        """Записати рядок у потік."""
        self._stream.write(self._entry(level, msg) + "\n")


class NullLogger(Logger):
    """Нічого не записує, але перевіряє дані так само, як інші логери."""

    def log(self, level, msg):
        """Перевірити запис і відкинути його."""
        self._entry(level, msg)


if __name__ == "__main__":
    import sys

    memory = ListLogger()
    for logger in (memory, StreamLogger(sys.stdout), NullLogger()):
        logger.log("INFO", "старт")
        logger.log("ERROR", "збій")
    print(memory.lines)  # ['INFO: старт', 'ERROR: збій']
