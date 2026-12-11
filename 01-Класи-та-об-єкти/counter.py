"""Задача 1.3: лічильник."""


class Counter:
    """Лічильник, що починається з нуля й ніколи не буває від'ємним."""

    def __init__(self):
        self._count = 0

    def increment(self):
        """Збільшити лічильник на 1."""
        self._count += 1

    def decrement(self):
        """Зменшити лічильник на 1, але не нижче 0."""
        if self._count == 0:
            return
        self._count -= 1

    def reset(self):
        """Обнулити лічильник."""
        self._count = 0

    def value(self):
        """Поточне значення лічильника."""
        return self._count


if __name__ == "__main__":
    a, b, c = Counter(), Counter(), Counter()
    a.increment()
    a.increment()
    b.decrement()  # нижче 0 не опускається
    print("a:", a.value(), "| b:", b.value(), "| c:", c.value())  # 2 0 0
    a.reset()
    c.increment()
    print("a:", a.value(), "| b:", b.value(), "| c:", c.value())  # 0 0 1
