"""Задача 8.6: Stack делегує роботу внутрішньому списку."""


class Stack:
    """Стек (LIFO), що містить список, а не успадковує його.

    Зв'язок: композиція. Список прихований, тому методів списку
    (append, insert, sort тощо) у стека немає.
    """

    def __init__(self):
        """Створити порожній стек."""
        self._items = []

    def push(self, item):
        """Покласти елемент нагору стека."""
        self._items.append(item)

    def pop(self):
        """Зняти й повернути верхній елемент; IndexError, якщо порожньо."""
        if not self._items:
            raise IndexError("стек порожній")
        return self._items.pop()

    def peek(self):
        """Повернути верхній елемент, не знімаючи його."""
        if not self._items:
            raise IndexError("стек порожній")
        return self._items[-1]

    def size(self):
        """Кількість елементів."""
        return len(self._items)
