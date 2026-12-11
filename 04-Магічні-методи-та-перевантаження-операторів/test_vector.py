import pytest

from vector import Vector


def test_add_sub_neg():
    a, b = Vector(1, 2), Vector(3, 5)
    assert a + b == Vector(4, 7)
    assert b - a == Vector(2, 3)
    assert -a == Vector(-1, -2)


def test_multiplication_by_number_on_both_sides():
    v = Vector(1, -2)
    assert v * 3 == Vector(3, -6)
    assert 3 * v == Vector(3, -6)
    assert 0.5 * v == Vector(0.5, -1)
    assert v * 0 == Vector(0, 0)


def test_operators_return_new_objects_and_keep_operands():
    a, b = Vector(1, 2), Vector(3, 4)
    result = a + b
    assert result is not a and result is not b
    assert (a, b) == (Vector(1, 2), Vector(3, 4))
    _ = -a, a * 5, a - b
    assert a == Vector(1, 2)


def test_abs_and_dot():
    assert abs(Vector(3, 4)) == pytest.approx(5.0)
    assert abs(Vector()) == 0
    assert Vector(1, 2).dot(Vector(3, 4)) == 11
    assert Vector(1, 0).dot(Vector(0, 1)) == 0


def test_incompatible_types_return_not_implemented():
    v = Vector(1, 2)
    assert v.__add__(5) is NotImplemented
    assert v.__sub__("a") is NotImplemented
    assert v.__mul__(Vector(1, 1)) is NotImplemented
    assert v.__mul__("2") is NotImplemented
    assert v.__eq__((1, 2)) is NotImplemented


def test_incompatible_types_raise_type_error_for_users():
    v = Vector(1, 2)
    with pytest.raises(TypeError):
        v + 5
    with pytest.raises(TypeError):
        v * v
    with pytest.raises(TypeError):
        v.dot((1, 2))


def test_equality_and_hash():
    assert Vector(1, 2) == Vector(1.0, 2.0)
    assert Vector(1, 2) != Vector(2, 1)
    assert Vector(1, 2) != (1, 2)
    assert len({Vector(1, 2), Vector(1, 2), Vector(0, 0)}) == 2


def test_str_and_repr():
    v = Vector(1, 2.5)
    assert str(v) == "(1, 2.5)"
    assert repr(v) == "Vector(1, 2.5)"
    assert eval(repr(v)) == v


@pytest.mark.parametrize("x, y", [("1", 2), (1, None), (True, 0)])
def test_constructor_rejects_non_numbers(x, y):
    with pytest.raises(TypeError):
        Vector(x, y)


@pytest.mark.parametrize("bad", [float("nan"), float("inf")])
def test_constructor_rejects_non_finite_values(bad):
    with pytest.raises(ValueError):
        Vector(bad, 0)


def test_coordinates_are_read_only():
    with pytest.raises(AttributeError):
        Vector(1, 2).x = 5
