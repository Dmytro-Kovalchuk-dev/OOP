"""Задача 6.8 (частина 1): параметричний поліморфізм — largest()."""
from validators import require_number


def _identity(value):
    """Ключ за замовчуванням: сам елемент."""
    return value


class Score:
    """Результат із балами; порівнюється лише через __lt__."""

    def __init__(self, points):
        """Створити результат зі скінченною кількістю балів."""
        self.points = require_number(points, "points")

    def __lt__(self, other):
        """Менше за кількістю балів."""
        if not isinstance(other, Score):
            return NotImplemented
        return self.points < other.points

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Score({self.points!r})"


def largest(items, key=None):
    """Найбільший елемент (перший із рівних); порожня колекція — ValueError.

    Працює з будь-якими елементами, що вміють порівнюватися через <.
    """
    if key is not None and not callable(key):
        raise TypeError("key має бути функцією або None")
    pick = key or _identity
    iterator = iter(items)
    try:
        best = next(iterator)
    except StopIteration:
        raise ValueError("колекція порожня") from None
    for item in iterator:
        if pick(best) < pick(item):
            best = item
    return best


if __name__ == "__main__":
    print(largest([3, 9, 4]), largest(["kiwi", "apple", "plum"]))  # 9 plum
    print(largest(["kiwi", "apple", "plum"], key=len))  # apple
    print(largest([Score(5), Score(12), Score(7)]))  # Score(12)
