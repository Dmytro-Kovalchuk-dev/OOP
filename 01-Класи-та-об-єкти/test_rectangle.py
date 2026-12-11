import pytest

from rectangle import Rectangle


def test_area_and_perimeter():
    r = Rectangle(3, 4)
    assert r.area() == 12
    assert r.perimeter() == 14


def test_is_square_true_and_false():
    assert Rectangle(5, 5).is_square()
    assert not Rectangle(5, 6).is_square()


def test_float_sides():
    assert Rectangle(2.5, 2).area() == pytest.approx(5.0)


def test_objects_are_independent():
    a, b = Rectangle(1, 2), Rectangle(1, 2)
    a.width = 10
    assert b.area() == 2


@pytest.mark.parametrize("w, h", [(0, 1), (1, 0), (-1, 2), (2, -2)])
def test_non_positive_sides_rejected(w, h):
    with pytest.raises(ValueError):
        Rectangle(w, h)


@pytest.mark.parametrize("w, h", [("3", 4), (3, None), (True, 1)])
def test_non_numbers_rejected(w, h):
    with pytest.raises(TypeError):
        Rectangle(w, h)
