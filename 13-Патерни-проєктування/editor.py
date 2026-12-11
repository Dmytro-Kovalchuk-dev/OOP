"""Задача 13.8: TextEditor і команди (патерн Command)."""
from history import Command
from validators import require_int, require_text


class TextEditor:
    """Receiver: текст, який змінюють команди."""

    def __init__(self, text=""):
        """Створити редактор з початковим текстом."""
        self._text = text

    @property
    def text(self):
        """Поточний текст."""
        return self._text

    def insert(self, pos, text):
        """Вставити text на позицію pos (0..len)."""
        if require_int(pos, "pos") not in range(len(self._text) + 1):
            raise ValueError("pos поза текстом")
        self._text = self._text[:pos] + text + self._text[pos:]

    def delete(self, pos, length):
        """Видалити length символів з pos; повертає видалене."""
        if require_int(pos, "pos") < 0 or require_int(length, "length") < 0:
            raise ValueError("pos і length не можуть бути від'ємними")
        if pos + length > len(self._text):
            raise ValueError("діапазон виходить за текст")
        removed = self._text[pos:pos + length]
        self._text = self._text[:pos] + self._text[pos + length:]
        return removed


class InsertCommand(Command):
    """Вставка тексту."""

    def __init__(self, pos, text):
        """Запам'ятати позицію й текст."""
        self._pos, self._text = pos, require_text(text, "text")

    def execute(self, receiver):
        """Вставити."""
        receiver.insert(self._pos, self._text)

    def undo(self, receiver):
        """Видалити вставлене."""
        receiver.delete(self._pos, len(self._text))


class DeleteCommand(Command):
    """Видалення фрагмента (запам'ятовує видалене для undo)."""

    def __init__(self, pos, length):
        """Запам'ятати діапазон."""
        self._pos, self._length, self._removed = pos, length, ""

    def execute(self, receiver):
        """Видалити й запам'ятати текст."""
        self._removed = receiver.delete(self._pos, self._length)

    def undo(self, receiver):
        """Повернути видалене."""
        receiver.insert(self._pos, self._removed)
