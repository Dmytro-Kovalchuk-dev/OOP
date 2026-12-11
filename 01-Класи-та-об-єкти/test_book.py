import pytest

from book import Book


def make_book(pages=100):
    return Book("Назва", "Автор", pages)


def test_read_and_progress():
    b = make_book()
    b.read(25)
    assert b.current_page == 25
    assert b.progress() == pytest.approx(25.0)


def test_read_stops_at_last_page():
    b = make_book()
    b.read(1000)
    assert b.current_page == 100
    assert b.is_finished()


def test_new_book_boundary():
    b = make_book()
    assert b.progress() == 0
    assert not b.is_finished()


def test_read_zero_pages():
    b = make_book()
    b.read(0)
    assert b.current_page == 0


def test_books_are_independent():
    a, b = make_book(), make_book()
    a.read(10)
    assert b.current_page == 0


def test_negative_read_rejected():
    with pytest.raises(ValueError):
        make_book().read(-1)


@pytest.mark.parametrize("pages", [0, -5])
def test_non_positive_pages_rejected(pages):
    with pytest.raises(ValueError):
        make_book(pages)


@pytest.mark.parametrize("args", [("", "A", 10), ("T", "A", "10")])
def test_invalid_arguments_rejected(args):
    with pytest.raises((ValueError, TypeError)):
        Book(*args)
