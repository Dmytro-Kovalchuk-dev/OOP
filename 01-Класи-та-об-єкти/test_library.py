import pytest

from book import Book
from library import Library


def make_library():
    lib = Library()
    lib.add(Book("Кобзар", "Шевченко", 200))
    lib.add(Book("Гайдамаки", "Шевченко", 150))
    lib.add(Book("Лісова пісня", "Українка", 90))
    return lib


def test_find_by_author():
    titles = [b.title for b in make_library().find("Шевченко")]
    assert titles == ["Кобзар", "Гайдамаки"]


def test_find_unknown_author_returns_empty_list():
    assert make_library().find("Невідомий") == []


def test_total_pages():
    assert make_library().total_pages() == 440


def test_longest():
    assert make_library().longest().title == "Кобзар"


def test_empty_library_boundaries():
    lib = Library()
    assert lib.total_pages() == 0
    assert lib.longest() is None
    assert lib.find("Будь-хто") == []


def test_libraries_are_independent():
    a, b = make_library(), Library()
    assert b.total_pages() == 0
    assert a.total_pages() == 440


def test_add_rejects_non_book():
    with pytest.raises(TypeError):
        Library().add("Кобзар")
