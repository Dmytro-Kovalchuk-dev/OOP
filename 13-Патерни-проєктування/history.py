"""Спільна історія команд (патерн Command) для 13.8 і 13.10."""
from abc import ABC, abstractmethod


class HistoryError(Exception):
    """Немає чого скасовувати або повторювати."""


class Command(ABC):
    """Command: дія над отримувачем із можливістю скасування."""

    @abstractmethod
    def execute(self, receiver):
        """Виконати дію."""

    @abstractmethod
    def undo(self, receiver):
        """Скасувати дію."""


class History:
    """Invoker: виконує команди та веде стеки undo / redo."""

    def __init__(self, receiver):
        """Прив'язати історію до отримувача команд."""
        self._receiver = receiver
        self._done, self._undone = [], []

    def execute(self, command):
        """Виконати команду; нова команда скидає redo."""
        command.execute(self._receiver)
        self._done.append(command)
        self._undone.clear()

    def undo(self):
        """Скасувати останню команду."""
        if not self._done:
            raise HistoryError("нічого скасовувати")
        command = self._done.pop()
        command.undo(self._receiver)
        self._undone.append(command)

    def redo(self):
        """Повторити останню скасовану команду."""
        if not self._undone:
            raise HistoryError("нічого повторювати")
        command = self._undone.pop()
        command.execute(self._receiver)
        self._done.append(command)
