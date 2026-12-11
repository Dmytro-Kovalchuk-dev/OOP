import math

import pytest

from shape_factory import ShapeFactory
from shapes import Circle, Rect, Shape


def test_builtin_kinds():
    factory = ShapeFactory()
    assert factory.create("circle", 1).area() == pytest.approx(math.pi)
    assert factory.create("rect", 2, 3).area() == 6
    assert factory.create("square", 3).area() == 9
    assert isinstance(factory.create("rect", 1, 1), Rect)


def test_unknown_kind_raises_value_error():
    with pytest.raises(ValueError):
        ShapeFactory().create("hexagon", 1)


def test_new_kind_registered_without_changing_factory():
    class Triangle(Shape):
        def __init__(self, base, height):
            self._base, self._height = base, height

        def area(self):
            return self._base * self._height / 2

    factory = ShapeFactory()
    factory.register("triangle", Triangle)
    assert factory.create("triangle", 4, 3).area() == 6


def test_registries_are_independent():
    first = ShapeFactory()
    first.register("dot", lambda: Circle(1))
    with pytest.raises(ValueError):
        ShapeFactory().create("dot")


def test_duplicate_and_bad_creator_rejected():
    factory = ShapeFactory()
    with pytest.raises(ValueError):
        factory.register("circle", Circle)
    with pytest.raises(TypeError):
        factory.register("x", "не функція")


def test_invalid_arguments_and_wrong_result():
    factory = ShapeFactory()
    with pytest.raises(ValueError):
        factory.create("circle", -1)
    factory.register("bad", lambda: 42)
    with pytest.raises(TypeError):
        factory.create("bad")
