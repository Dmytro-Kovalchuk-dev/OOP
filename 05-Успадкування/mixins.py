"""Задача 5.8: міксини ReprMixin та EqMixin."""
from validators import (
    require_int, require_number, require_positive, require_text,
)


class ReprMixin:
    """Міксин: __repr__ у вигляді Клас(атрибут=значення, ...)."""

    def __repr__(self):
        """Вигляд, зібраний автоматично з атрибутів екземпляра."""
        fields = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({fields})"


class EqMixin:
    """Міксин: __eq__ за атрибутами; об'єкти нехешовані (змінювані)."""

    def __eq__(self, other):
        """Рівні, якщо один клас і однакові атрибути."""
        if type(self) is not type(other):
            return NotImplemented
        return vars(self) == vars(other)


class Point(ReprMixin, EqMixin):
    """Точка на площині."""

    def __init__(self, x, y):
        """Створити точку зі скінченними координатами."""
        super().__init__()
        self.x = require_number(x, "x")
        self.y = require_number(y, "y")


class Book(ReprMixin, EqMixin):
    """Книга з назвою, автором і кількістю сторінок."""

    def __init__(self, title, author, pages):
        """Створити книгу; сторінок — додатне ціле число."""
        super().__init__()
        self.title = require_text(title, "title").strip()
        self.author = require_text(author, "author").strip()
        self.pages = require_positive(require_int(pages, "pages"), "pages")


if __name__ == "__main__":
    a, b = Point(1, 2), Point(1, 2)
    book = Book("Кобзар", "Т. Шевченко", 200)
    print(a, book)  # Point(x=1, y=2) Book(title='Кобзар', ...)
    print(a == b, a == Point(2, 1), a == book)  # True False False
