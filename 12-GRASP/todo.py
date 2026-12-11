"""Задача 12.3 (частина 1): модель TodoList, що не знає про UI."""
from validators import require_int, require_text


class TodoList:
    """Список справ. Лише дані та правила; жодного друку чи розбору
    команд — це робота контролера (GRASP: Controller)."""

    def __init__(self):
        """Створити порожній список."""
        self._items = []

    def add(self, text):
        """Додати справу; повертає її номер (з 1)."""
        self._items.append([require_text(text, "text"), False])
        return len(self._items)

    def done(self, number):
        """Позначити справу №number виконаною."""
        if require_int(number, "number") not in range(
                1, len(self._items) + 1):
            raise ValueError(f"немає справи №{number}")
        self._items[number - 1][1] = True

    def entries(self):
        """Кортеж пар (текст, виконано)."""
        return tuple((text, done) for text, done in self._items)
