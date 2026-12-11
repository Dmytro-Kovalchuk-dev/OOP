import pytest

from legacy import Rectangle as OldRectangle
from legacy import Square as OldSquare
from legacy import stretch as old_stretch
from shapes import Rectangle, Shape, Square, stretch, total_area


def test_legacy_square_breaks_stretch():
    assert old_stretch(OldRectangle(1, 1)) == 20
    assert old_stretch(OldSquare(2)) != 20


def test_new_stretch_always_gives_area_20():
    for rect in (Rectangle(1, 1), Rectangle(7, 2)):
        assert stretch(rect).area() == 20


def test_square_is_not_a_rectangle_so_substitution_is_safe():
    assert not isinstance(Square(2), Rectangle)
    with pytest.raises(TypeError):
        stretch(Square(2))


def test_all_shapes_substitute_where_shape_is_expected():
    shapes = [Rectangle(2, 3), Square(2)]
    assert all(isinstance(s, Shape) for s in shapes)
    assert total_area(shapes) == 10 and total_area([]) == 0


def test_shapes_are_immutable():
    rect, square = Rectangle(2, 3), Square(2)
    with pytest.raises(AttributeError):
        rect.width = 5
    with pytest.raises(AttributeError):
        square.side = 5
    assert rect.resized(1, 1).area() == 1 and rect.area() == 6


@pytest.mark.parametrize("value", [0, -1])
def test_invalid_sizes(value):
    with pytest.raises(ValueError):
        Rectangle(value, 1)
    with pytest.raises(ValueError):
        Square(value)
