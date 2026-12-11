"""Задача 1.4: книга."""
from validators import require_int, require_positive, require_text

PERCENT = 100


class Book:
    """Книга з назвою, автором, кількістю сторінок і поточною сторінкою.

    Читання починається з нульової сторінки й не виходить за останню.
    """

    def __init__(self, title, author, pages):
        self.title = require_text(title, "title")
        self.author = require_text(author, "author")
        self.pages = require_positive(require_int(pages, "pages"), "pages")
        self.current_page = 0

    def read(self, n):
        """Прочитати n сторінок, але не далі останньої."""
        if require_int(n, "n") < 0:
            raise ValueError("n не може бути від'ємним")
        self.current_page = min(self.pages, self.current_page + n)

    def progress(self):
        """Відсоток прочитаного (0..100)."""
        return self.current_page / self.pages * PERCENT

    def is_finished(self):
        """Чи прочитано книгу повністю."""
        return self.current_page == self.pages


if __name__ == "__main__":
    a = Book("Кобзар", "Т. Шевченко", 200)
    b = Book("Тіні забутих предків", "М. Коцюбинський", 120)
    c = Book("Лісова пісня", "Леся Українка", 90)
    a.read(50)
    b.read(500)  # далі останньої не читаємо
    print(a.progress(), b.progress(), c.progress())  # 25.0 100.0 0.0
    print(a.is_finished(), b.is_finished(), c.is_finished())
