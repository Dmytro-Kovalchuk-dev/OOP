import math

import pytest

from shapes import Circle, Rect, Shape


def test_shape_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Shape()


def test_abstract_methods_are_area_and_perimeter():
    assert Shape.__abstractmethods__ == frozenset({"area", "perimeter"})


def test_incomplete_subclass_cannot_be_instantiated():
    class OnlyArea(Shape):
        def area(self):
            return 1

    with pytest.raises(TypeError):
        OnlyArea()


def test_complete_custom_subclass_works_with_describe():
    class Unit(Shape):
        def area(self):
            return 1

        def perimeter(self):
            return 4

    assert Unit().describe() == "Unit: площа 1.00, периметр 4.00"


def test_rect_values():
    r = Rect(3, 4)
    assert r.area() == 12
    assert r.perimeter() == 14


def test_circle_values():
    c = Circle(2)
    assert c.area() == pytest.approx(4 * math.pi)
    assert c.perimeter() == pytest.approx(4 * math.pi)


def test_describe_is_shared_and_uses_the_class_name():
    assert Rect(3, 4).describe() == "Rect: площа 12.00, периметр 14.00"
    assert Circle(1).describe() == "Circle: площа 3.14, периметр 6.28"
    assert "describe" not in Rect.__dict__
    assert "describe" not in Circle.__dict__


def test_isinstance_checks():
    for shape in (Rect(1, 1), Circle(1)):
        assert isinstance(shape, Shape)
    assert not isinstance(Rect(1, 1), Circle)


@pytest.mark.parametrize("factory", [
    lambda: Rect(0, 1), lambda: Rect(1, -2), lambda: Circle(0),
    lambda: Circle(-1),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        Rect("3", 4)
    with pytest.raises(TypeError):
        Circle(None)
