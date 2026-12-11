import math

import pytest

from shapes import (
    Circle, Rectangle, Shape, Triangle, largest, sorted_by_area, total_area,
)


def mixed():
    return [Rectangle(3, 4), Circle(1), Triangle(3, 4, 5)]


def test_area_and_perimeter_of_each_shape():
    assert Circle(2).area() == pytest.approx(math.pi * 4)
    assert Circle(2).perimeter() == pytest.approx(4 * math.pi)
    assert Rectangle(3, 4).area() == 12
    assert Rectangle(3, 4).perimeter() == 14
    assert Triangle(3, 4, 5).area() == pytest.approx(6)
    assert Triangle(3, 4, 5).perimeter() == 12


def test_total_area_of_different_shapes():
    assert total_area(mixed()) == pytest.approx(12 + math.pi + 6)


def test_largest_returns_the_shape_with_max_area():
    assert isinstance(largest(mixed()), Rectangle)


def test_largest_picks_first_of_equal_areas():
    first, second = Rectangle(2, 2), Rectangle(1, 4)
    assert largest([first, second]) is first


def test_sorted_by_area_ascending_and_descending():
    asc = [s.area() for s in sorted_by_area(mixed())]
    assert asc == sorted(asc)
    desc = [s.area() for s in sorted_by_area(mixed(), reverse=True)]
    assert desc == sorted(asc, reverse=True)


def test_sorting_does_not_change_the_input():
    shapes = mixed()
    snapshot = list(shapes)
    sorted_by_area(shapes)
    assert shapes == snapshot


def test_empty_collection_boundaries():
    assert total_area([]) == 0
    assert sorted_by_area([]) == []
    with pytest.raises(ValueError):
        largest([])


def test_functions_work_with_any_object_that_has_area():
    class Stub:
        def area(self):
            return 7

    assert total_area([Stub(), Stub()]) == 14
    assert isinstance(largest([Rectangle(1, 1), Stub()]), Stub)


def test_base_shape_is_abstract():
    with pytest.raises(NotImplementedError):
        Shape().area()
    with pytest.raises(NotImplementedError):
        Shape().perimeter()


@pytest.mark.parametrize("factory", [
    lambda: Circle(0), lambda: Rectangle(-1, 2), lambda: Rectangle(2, 0),
    lambda: Triangle(1, 2, 3), lambda: Triangle(1, 1, 5),
    lambda: Triangle(0, 1, 1),
])
def test_invalid_shapes_rejected(factory):
    with pytest.raises(ValueError):
        factory()


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        Circle("1")
    with pytest.raises(TypeError):
        Triangle(3, 4, None)
