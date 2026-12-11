"""Задача 12.3 (частина 2): TodoController і тонкий UI."""
from todo import TodoList


class TodoController:
    """Controller: перший об'єкт за межами UI, що приймає команди
    «add текст», «done N», «list» і звертається до моделі TodoList."""

    def __init__(self, todo=None):
        """Працювати з наданим списком або створити новий."""
        self._todo = todo if todo is not None else TodoList()
        self._handlers = {"add": self._add, "done": self._done,
                          "list": self._list}

    def handle(self, command):
        """Виконати команду й повернути текст відповіді."""
        if not isinstance(command, str):
            raise TypeError("command має бути рядком")
        name, _, argument = command.strip().partition(" ")
        handler = self._handlers.get(name)
        if handler is None:
            return f"Невідома команда: {name or '(порожня)'}"
        try:
            return handler(argument.strip())
        except ValueError as error:
            return f"Помилка: {error}"

    def _add(self, text):
        return f"Додано №{self._todo.add(text)}: {text}"

    def _done(self, argument):
        if not argument.isdigit():
            raise ValueError("N має бути числом")
        self._todo.done(int(argument))
        return f"Виконано №{argument}"

    def _list(self, _argument):
        rows = [f"{n}. [{'x' if done else ' '}] {text}"
                for n, (text, done) in enumerate(self._todo.entries(), 1)]
        return "\n".join(rows) or "Список порожній"


def run_ui(controller, lines, write=print):
    """Тонкий UI: передає кожен рядок контролеру, відповідь — у write."""
    for line in lines:
        write(controller.handle(line))
