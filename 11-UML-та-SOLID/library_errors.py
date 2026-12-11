"""Задача 11.1 (частина 0): помилки бібліотеки."""


class LibraryError(Exception):
    """Базова помилка бібліотеки."""


class BookNotFoundError(LibraryError):
    """Книги з такою назвою немає; title — шукана назва."""

    def __init__(self, title):
        super().__init__(f"книгу «{title}» не знайдено")
        self.title = title


class BookUnavailableError(LibraryError):
    """Книгу вже видано; title — її назва."""

    def __init__(self, title):
        super().__init__(f"книгу «{title}» уже видано")
        self.title = title


class MemberNotRegisteredError(LibraryError):
    """Читача не зареєстровано; name — його ім'я."""

    def __init__(self, name):
        super().__init__(f"читача {name!r} не зареєстровано")
        self.name = name
