"""Задача 13.10 (частина 4): команди додавання/видалення (Command)."""
from history import Command


class AddCommand(Command):
    """Додати товар у кошик."""

    def __init__(self, product):
        """Запам'ятати товар."""
        self._product = product

    def execute(self, receiver):
        """Додати."""
        receiver.add(self._product)

    def undo(self, receiver):
        """Прибрати доданий товар."""
        receiver.remove(self._product)


class RemoveCommand(Command):
    """Вилучити товар із кошика."""

    def __init__(self, product):
        """Запам'ятати товар."""
        self._product = product

    def execute(self, receiver):
        """Вилучити."""
        receiver.remove(self._product)

    def undo(self, receiver):
        """Повернути товар."""
        receiver.add(self._product)
