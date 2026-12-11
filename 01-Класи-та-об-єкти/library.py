"""Задача 1.10: бібліотека книг."""
from book import Book


class Library:
    """Бібліотека, що зберігає список об'єктів Book."""

    def __init__(self):
        self._books = []

    def add(self, book):
        """Додати книгу до бібліотеки."""
        if not isinstance(book, Book):
            raise TypeError("book має бути об'єктом Book")
        self._books.append(book)

    def find(self, author):
        """Список книг заданого автора (порожній, якщо немає)."""
        return [b for b in self._books if b.author == author]

    def total_pages(self):
        """Загальна кількість сторінок усіх книг."""
        return sum(b.pages for b in self._books)

    def longest(self):
        """Найоб'ємніша книга (None, якщо бібліотека порожня)."""
        return max(self._books, key=lambda b: b.pages, default=None)


if __name__ == "__main__":
    a, b, c = Library(), Library(), Library()
    a.add(Book("Кобзар", "Т. Шевченко", 200))
    a.add(Book("Гайдамаки", "Т. Шевченко", 150))
    b.add(Book("Лісова пісня", "Леся Українка", 90))
    print(a.total_pages(), b.total_pages(), c.total_pages())  # 350 90 0
    print(a.longest().title, len(a.find("Т. Шевченко")), c.longest())
    # Кобзар 2 None
