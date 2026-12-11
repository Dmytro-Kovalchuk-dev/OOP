import gc
import weakref

import pytest

from library import Book, Library, Reader


def test_borrow_moves_book_to_reader():
    library = Library([Book("Кобзар"), Book("Лісова пісня")])
    reader = Reader("Ія")
    book = reader.borrow(library, "Кобзар")
    assert book.title == "Кобзар"
    assert library.titles() == ("Лісова пісня",)
    assert reader.titles() == ("Кобзар",)


def test_give_back_returns_book_to_library():
    library, reader = Library([Book("Кобзар")]), Reader("Ія")
    reader.borrow(library, "Кобзар")
    reader.give_back(library, "Кобзар")
    assert library.titles() == ("Кобзар",) and reader.titles() == ()


def test_borrow_missing_or_already_taken_book_fails():
    library, reader = Library([Book("Кобзар")]), Reader("Ія")
    with pytest.raises(KeyError):
        reader.borrow(library, "Немає")
    reader.borrow(library, "Кобзар")
    with pytest.raises(KeyError):
        Reader("Іван").borrow(library, "Кобзар")


def test_give_back_book_reader_does_not_have():
    with pytest.raises(KeyError):
        Reader("Ія").give_back(Library(), "Кобзар")


def test_books_survive_library_destruction():
    books = [Book("A"), Book("B")]
    library = Library(books)
    library_ref = weakref.ref(library)
    del library
    gc.collect()
    assert library_ref() is None
    assert [book.title for book in books] == ["A", "B"]


def test_book_in_reader_hands_survives_library():
    library, reader = Library([Book("A")]), Reader("Ія")
    reader.borrow(library, "A")
    del library
    gc.collect()
    assert reader.titles() == ("A",)


def test_invalid_arguments_rejected():
    library = Library([Book("A")])
    with pytest.raises(ValueError):
        library.add(library._books[0])
    with pytest.raises(TypeError):
        library.add("A")
    with pytest.raises(TypeError):
        Reader("Ія").borrow("lib", "A")
