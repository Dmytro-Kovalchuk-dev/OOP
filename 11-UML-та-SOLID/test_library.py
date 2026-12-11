import pytest

from library import Library
from library_errors import (BookNotFoundError, BookUnavailableError,
                            LibraryError, MemberNotRegisteredError)
from library_models import Book, Member


@pytest.fixture
def setup():
    library, ann = Library(), Member("Ann")
    book = Book("Кобзар", "Шевченко")
    library.add_book(book)
    library.register(ann)
    return library, ann, book


def test_lend_returns_loan_and_marks_book(setup):
    library, ann, book = setup
    loan = library.lend(ann, "Кобзар")
    assert loan.member is ann and loan.book is book and loan.active
    assert not book.is_available() and library.loans() == (loan,)


def test_return_book_makes_it_available_again(setup):
    library, ann, book = setup
    loan = library.lend(ann, "Кобзар")
    library.return_book(loan)
    assert book.is_available() and not loan.active
    assert library.lend(ann, "Кобзар").active


def test_lend_errors(setup):
    library, ann, _ = setup
    with pytest.raises(BookNotFoundError):
        library.lend(ann, "Немає")
    with pytest.raises(MemberNotRegisteredError):
        library.lend(Member("Bob"), "Кобзар")
    library.lend(ann, "Кобзар")
    with pytest.raises(BookUnavailableError) as info:
        library.lend(ann, "Кобзар")
    assert info.value.title == "Кобзар"
    assert issubclass(BookUnavailableError, LibraryError)


def test_double_return_and_foreign_loan_rejected(setup):
    library, ann, _ = setup
    loan = library.lend(ann, "Кобзар")
    library.return_book(loan)
    with pytest.raises(ValueError):
        library.return_book(loan)
    other = Library()
    other.register(ann)
    other.add_book(Book("X", "Y"))
    with pytest.raises(ValueError):
        library.return_book(other.lend(ann, "X"))


def test_duplicates_and_types_rejected(setup):
    library, ann, _ = setup
    with pytest.raises(ValueError):
        library.add_book(Book("Кобзар", "Інший"))
    with pytest.raises(ValueError):
        library.register(ann)
    with pytest.raises(TypeError):
        library.add_book("Кобзар")
    with pytest.raises(TypeError):
        library.register("Ann")


def test_journal_is_read_only_and_keeps_history(setup):
    library, ann, _ = setup
    library.return_book(library.lend(ann, "Кобзар"))
    assert len(library.loans()) == 1 and isinstance(library.loans(), tuple)
