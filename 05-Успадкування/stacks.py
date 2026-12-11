"""Задача 5.9: стек, обмежений стек і стек із лічильником."""
from validators import require_int, require_positive


class StackFullError(Exception):
    """Спроба додати елемент у переповнений стек."""


class Stack:
    """Стек цілих чисел; pop() і peek() на порожньому дають None."""

    def __init__(self):
        """Створити порожній стек."""
        self._items = []

    def push(self, x):
        """Покласти ціле число нагору стека."""
        self._items.append(require_int(x, "x"))

    def pop(self):
        """Зняти верхній елемент (None, якщо порожньо)."""
        return None if self.is_empty() else self._items.pop()

    def peek(self):
        """Верхній елемент без зняття (None, якщо порожньо)."""
        return None if self.is_empty() else self._items[-1]

    def size(self):
        """Кількість елементів."""
        return len(self._items)

    def is_empty(self):
        """Чи порожній стек."""
        return not self._items


class LimitedStack(Stack):
    """Стек, що вміщає не більше max_size елементів."""

    def __init__(self, max_size):
        """Створити порожній стек із додатним цілим max_size."""
        super().__init__()
        size = require_int(max_size, "max_size")
        self._max_size = require_positive(size, "max_size")

    @property
    def max_size(self):
        """Максимальна кількість елементів."""
        return self._max_size

    def push(self, x):
        """Додати елемент; на повному стеку — StackFullError."""
        if self.size() >= self._max_size:
            raise StackFullError(f"стек повний: ліміт {self._max_size}")
        super().push(x)


class CountingStack(Stack):
    """Стек, що рахує всі виклики push (навіть невдалі)."""

    def __init__(self):
        """Створити порожній стек із нульовим лічильником."""
        super().__init__()
        self._push_calls = 0

    @property
    def push_calls(self):
        """Скільки разів викликали push."""
        return self._push_calls

    def push(self, x):
        """Порахувати виклик і виконати звичайний push предка."""
        self._push_calls += 1
        super().push(x)


if __name__ == "__main__":
    limited, counting = LimitedStack(2), CountingStack()
    for value in (1, 2):
        limited.push(value)
        counting.push(value)
    try:
        limited.push(3)
    except StackFullError as error:
        print("Помилка:", error)  # Помилка: стек повний: ліміт 2
    print(limited.size(), counting.push_calls, counting.pop())  # 2 2 2
