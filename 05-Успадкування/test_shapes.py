import pytest

from shapes import Rectangle, Shape, Square


def test_area():
    assert Rectangle(2, 3).area() == 6
    assert Square(4).area() == 16
    assert Rectangle(2.5, 2).area() == pytest.approx(5.0)


def test_square_passes_same_side_to_rectangle_constructor():
    sq = Square(5)
    assert sq.width == sq.height == sq.side == 5


def test_isinstance_chain():
    sq = Square(2)
    assert isinstance(sq, Square)
    assert isinstance(sq, Rectangle)
    assert isinstance(sq, Shape)
    assert not isinstance(Rectangle(1, 2), Square)
    assert not isinstance(Shape("x"), Rectangle)


def test_mro_is_square_rectangle_shape():
    assert Square.__mro__[:3] == (Square, Rectangle, Shape)


def test_describe_extends_through_super():
    assert Rectangle(2, 3).describe() == "прямокутник: площа 6.00"
    assert Square(2).describe() == "квадрат: площа 4.00, сторона 2"


def test_names_are_set_by_parent_constructor():
    assert Rectangle(1, 1).name == "прямокутник"
    assert Square(1).name == "квадрат"
    assert Rectangle(1, 1, "дошка").name == "дошка"


def test_shape_area_is_not_defined():
    with pytest.raises(NotImplementedError):
        Shape("фігура").area()


def test_square_invariant_cannot_be_broken():
    sq = Square(3)
    with pytest.raises(AttributeError):
        sq.width = 10
    assert sq.width == sq.height


@pytest.mark.parametrize("factory", [
    lambda: Rectangle(0, 1), lambda: Rectangle(1, -1),
    lambda: Square(0), lambda: Square(-2), lambda: Shape(""),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


@pytest.mark.parametrize("factory", [
    lambda: Square("2"), lambda: Rectangle(1, None), lambda: Shape(5),
])
def test_wrong_types_rejected(factory):
    with pytest.raises(TypeError):
        factory()
