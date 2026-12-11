import pytest

from mixins import Book, EqMixin, Point, ReprMixin


def test_repr_is_built_from_attributes():
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"
    book = Book("Кобзар", "Т. Шевченко", 200)
    assert repr(book) == (
        "Book(title='Кобзар', author='Т. Шевченко', pages=200)")


def test_repr_follows_attribute_changes():
    p = Point(1, 2)
    p.x = 10
    assert repr(p) == "Point(x=10, y=2)"


def test_equality_by_attributes():
    assert Point(1, 2) == Point(1.0, 2.0)
    assert Point(1, 2) != Point(2, 1)
    assert Book("А", "Б", 1) == Book("А", "Б", 1)
    assert Book("А", "Б", 1) != Book("А", "Б", 2)


def test_different_classes_are_never_equal():
    assert Point(1, 2).__eq__(Book("А", "Б", 1)) is NotImplemented
    assert Point(1, 2) != Book("А", "Б", 1)
    assert Point(1, 2) != (1, 2)


def test_equality_changes_with_attributes():
    a, b = Point(1, 2), Point(1, 2)
    b.y = 5
    assert a != b


def test_instances_are_unhashable_because_they_are_mutable():
    with pytest.raises(TypeError):
        hash(Point(1, 2))


def test_isinstance_and_mro():
    p = Point(1, 2)
    assert isinstance(p, ReprMixin) and isinstance(p, EqMixin)
    assert not isinstance(p, Book)
    assert Point.__mro__[1:3] == (ReprMixin, EqMixin)


def test_mixins_work_for_any_new_class():
    class Dummy(ReprMixin, EqMixin):
        def __init__(self):
            self.a = 1
            self.b = "x"

    assert repr(Dummy()) == "Dummy(a=1, b='x')"
    assert Dummy() == Dummy()


@pytest.mark.parametrize("factory", [
    lambda: Book("", "А", 1), lambda: Book("Т", " ", 1),
    lambda: Book("Т", "А", 0), lambda: Point(float("nan"), 0),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


@pytest.mark.parametrize("factory", [
    lambda: Point("1", 2), lambda: Book("Т", "А", 1.5),
    lambda: Book(None, "А", 1),
])
def test_wrong_types_rejected(factory):
    with pytest.raises(TypeError):
        factory()
