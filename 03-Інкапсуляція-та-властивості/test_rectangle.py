import pytest

from rectangle import Rectangle


def test_area_and_perimeter():
    r = Rectangle(3, 4)
    assert r.area == 12
    assert r.perimeter == 14


def test_area_follows_side_changes():
    r = Rectangle(3, 4)
    r.width = 10
    r.height = 2
    assert (r.area, r.perimeter) == (20, 24)


def test_float_sides():
    assert Rectangle(2.5, 2).area == pytest.approx(5.0)


@pytest.mark.parametrize("value", [0, -1, -0.5])
def test_non_positive_sides_rejected(value):
    r = Rectangle(3, 4)
    with pytest.raises(ValueError):
        r.width = value
    with pytest.raises(ValueError):
        r.height = value
    assert (r.width, r.height) == (3, 4)


def test_invalid_constructor_data_rejected():
    with pytest.raises(ValueError):
        Rectangle(0, 5)
    with pytest.raises(TypeError):
        Rectangle("3", 5)
    with pytest.raises(TypeError):
        Rectangle(3, True)


@pytest.mark.parametrize("name", ["area", "perimeter"])
def test_computed_properties_are_read_only(name):
    with pytest.raises(AttributeError):
        setattr(Rectangle(1, 1), name, 5)


def test_objects_are_independent():
    a, b = Rectangle(1, 1), Rectangle(1, 1)
    a.width = 9
    assert b.width == 1
