"""Задача 11.1 (частина 2): Library за діаграмою класів."""
from library_errors import BookNotFoundError, MemberNotRegisteredError
from library_models import Book, Loan, Member


class Library:
    """Бібліотека: агрегує книги й читачів, володіє журналом позик
    (композиція Library *-- Loan)."""

    def __init__(self):
        """Створити порожню бібліотеку."""
        self._books, self._members, self._loans = [], [], []

    def add_book(self, book):
        """Додати книгу; назви мають бути унікальні."""
        if not isinstance(book, Book):
            raise TypeError("book має бути Book")
        if any(item.title == book.title for item in self._books):
            raise ValueError(f"книга «{book.title}» уже є")
        self._books.append(book)

    def register(self, member):
        """Зареєструвати читача (двічі — ValueError)."""
        if not isinstance(member, Member):
            raise TypeError("member має бути Member")
        if any(item is member for item in self._members):
            raise ValueError("читача вже зареєстровано")
        self._members.append(member)

    def lend(self, member, title):
        """Видати книгу; повертає Loan або кидає LibraryError."""
        if not any(item is member for item in self._members):
            raise MemberNotRegisteredError(getattr(member, "name", member))
        book = next((b for b in self._books if b.title == title), None)
        if book is None:
            raise BookNotFoundError(title)
        book.check_out()
        loan = Loan(member, book)
        self._loans.append(loan)
        return loan

    def return_book(self, loan):
        """Прийняти книгу назад за позикою цієї бібліотеки."""
        if not any(item is loan for item in self._loans):
            raise ValueError("це не позика цієї бібліотеки")
        loan.close()

    def loans(self):
        """Журнал позик (кортеж, лише для читання)."""
        return tuple(self._loans)
