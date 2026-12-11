import pytest

from point import Point


def test_distance_to_regular_case():
    assert Point(0, 0).distance_to(Point(3, 4)) == pytest.approx(5.0)


def test_distance_to_same_point_is_zero():
    p = Point(2.5, -1)
    assert p.distance_to(Point(2.5, -1)) == 0


def test_distance_is_symmetric():
    a, b = Point(1, 2), Point(-4, 6)
    assert a.distance_to(b) == pytest.approx(b.distance_to(a))


def test_move_changes_coordinates():
    p = Point(1, 1)
    p.move(2, -3)
    assert (p.x, p.y) == (3, -2)


def test_move_by_zero_keeps_point():
    p = Point(5, 5)
    p.move(0, 0)
    assert (p.x, p.y) == (5, 5)


def test_is_origin_default_point():
    assert Point().is_origin()


def test_is_origin_false_for_other_points():
    assert not Point(0, 1).is_origin()
    assert not Point(1, 0).is_origin()


def test_is_origin_after_move_back():
    p = Point(2, 3)
    p.move(-2, -3)
    assert p.is_origin()


def test_objects_are_independent():
    a, b = Point(1, 1), Point(1, 1)
    a.move(10, 10)
    assert (b.x, b.y) == (1, 1)


@pytest.mark.parametrize("x, y", [("1", 2), (1, None), (True, 0)])
def test_constructor_rejects_non_numbers(x, y):
    with pytest.raises(TypeError):
        Point(x, y)


def test_move_rejects_non_numbers():
    with pytest.raises(TypeError):
        Point().move("a", 1)


def test_distance_rejects_non_point():
    with pytest.raises(TypeError):
        Point().distance_to((1, 2))
