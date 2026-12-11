"""Задача 8.3: Library, Book, Reader (агрегація)."""
from validators import require_text


class Book:
    """Книга. Існує незалежно від бібліотеки та читача."""

    def __init__(self, title):
        """Створити книгу з назвою title."""
        self._title = require_text(title, "title")

    @property
    def title(self):
        """Назва книги."""
        return self._title

    def __repr__(self):
        return f"Book({self._title!r})"


class Library:
    """Бібліотека, що зберігає посилання на книги.

    Зв'язок: агрегація. Книги створюються поза бібліотекою й
    переживають її знищення.
    """

    def __init__(self, books=()):
        """Створити бібліотеку з початковими книгами."""
        self._books = []
        for book in books:
            self.add(book)

    def add(self, book):
        """Додати книгу; та сама книга двічі — ValueError."""
        if not isinstance(book, Book):
            raise TypeError("book має бути Book")
        if any(item is book for item in self._books):
            raise ValueError("ця книга вже є в бібліотеці")
        self._books.append(book)

    def take(self, title):
        """Видати першу книгу з назвою title; KeyError, якщо немає."""
        for book in self._books:
            if book.title == title:
                self._books.remove(book)
                return book
        raise KeyError(title)

    def titles(self):
        """Назви наявних книг (кортеж)."""
        return tuple(book.title for book in self._books)


class Reader:
    """Читач, який позичає книги в бібліотеки та повертає їх."""

    def __init__(self, name):
        """Створити читача з іменем name."""
        self._name = require_text(name, "name")
        self._books = []

    def titles(self):
        """Назви книг, які зараз у читача."""
        return tuple(book.title for book in self._books)

    def borrow(self, library, title):
        """Перенести книгу з бібліотеки до читача."""
        if not isinstance(library, Library):
            raise TypeError("library має бути Library")
        book = library.take(title)
        self._books.append(book)
        return book

    def give_back(self, library, title):
        """Повернути книгу до бібліотеки; KeyError, якщо її немає."""
        for book in self._books:
            if book.title == title:
                library.add(book)
                self._books.remove(book)
                return
        raise KeyError(title)
