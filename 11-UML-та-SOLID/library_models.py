"""Задача 11.1 (частина 1): моделі бібліотеки та помилки."""
from library_errors import BookUnavailableError
from validators import require_text


class Book:
    """Книга з приватним станом «доступна»."""

    def __init__(self, title, author):
        """Створити доступну книгу."""
        self._title = require_text(title, "title")
        self._author = require_text(author, "author")
        self._available = True

    @property
    def title(self):
        """Назва."""
        return self._title

    @property
    def author(self):
        """Автор."""
        return self._author

    def is_available(self):
        """True, якщо книгу можна видати."""
        return self._available

    def check_out(self):
        """Позначити видану; BookUnavailableError, якщо вже видана."""
        if not self._available:
            raise BookUnavailableError(self._title)
        self._available = False

    def check_in(self):
        """Позначити повернену."""
        self._available = True


class Member:
    """Читач бібліотеки."""

    def __init__(self, name):
        """Створити читача."""
        self._name = require_text(name, "name")

    @property
    def name(self):
        """Ім'я читача."""
        return self._name


class Loan:
    """Позика: читач узяв книгу. Живе в журналі бібліотеки."""

    def __init__(self, member, book):
        """Зафіксувати позику."""
        self._member, self._book, self._open = member, book, True

    @property
    def member(self):
        """Читач."""
        return self._member

    @property
    def book(self):
        """Книга."""
        return self._book

    @property
    def active(self):
        """True, доки книгу не повернуто."""
        return self._open

    def close(self):
        """Повернути книгу; повторне закриття — ValueError."""
        if not self._open:
            raise ValueError("позику вже закрито")
        self._book.check_in()
        self._open = False
