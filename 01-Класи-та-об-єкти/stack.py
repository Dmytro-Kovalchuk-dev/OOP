"""Задача 1.7: стек цілих чисел."""
from validators import require_int


class Stack:
    """Стек цілих чисел (останній прийшов — перший пішов).

    pop() і peek() на порожньому стеку повертають None.
    """

    def __init__(self):
        self._items = []

    def push(self, x):
        """Покласти ціле число нагору стека."""
        self._items.append(require_int(x, "x"))

    def pop(self):
        """Зняти й повернути верхній елемент (None, якщо порожньо)."""
        if self.is_empty():
            return None
        return self._items.pop()

    def peek(self):
        """Верхній елемент без зняття (None, якщо порожньо)."""
        if self.is_empty():
            return None
        return self._items[-1]

    def size(self):
        """Кількість елементів у стеку."""
        return len(self._items)

    def is_empty(self):
        """Чи порожній стек."""
        return not self._items


if __name__ == "__main__":
    a, b, c = Stack(), Stack(), Stack()
    a.push(1)
    a.push(2)
    b.push(10)
    print(a.peek(), a.size(), b.peek(), b.size())  # 2 2 10 1
    print(a.pop(), a.pop(), a.pop())  # 2 1 None
    print(b.size(), c.is_empty())  # 1 True
