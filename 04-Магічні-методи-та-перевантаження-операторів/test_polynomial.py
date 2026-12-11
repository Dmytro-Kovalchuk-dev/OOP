import pytest

from polynomial import Polynomial


@pytest.mark.parametrize("coefficients, text", [
    ([1, 0, 2], "1 + 2x^2"),
    ([0, 1], "x"),
    ([-1, -1], "-1 - x"),
    ([-1, 2, -3], "-1 + 2x - 3x^2"),
    ([0, 0, 1], "x^2"),
    ([5], "5"),
    ([0], "0"),
])
def test_str(coefficients, text):
    assert str(Polynomial(coefficients)) == text


def test_degree_and_trailing_zeros_are_dropped():
    assert Polynomial([1, 2, 3]).degree == 2
    p = Polynomial([1, 2, 0, 0])
    assert p.degree == 1
    assert p.coefficients == (1, 2)


def test_zero_polynomial_has_degree_zero():
    assert Polynomial([0, 0]).degree == 0
    assert Polynomial([0]).coefficients == (0,)


def test_call_evaluates_polynomial():
    p = Polynomial([1, 0, 2])
    assert p(3) == 19
    assert p(0) == 1
    assert p(-1) == 3
    assert p(0.5) == pytest.approx(1.5)


def test_add_with_different_degrees():
    assert Polynomial([1, 2]) + Polynomial([0, 0, 3]) == Polynomial([1, 2, 3])


def test_add_can_lower_the_degree():
    result = Polynomial([1, 2, 3]) + Polynomial([0, 0, -3])
    assert result.degree == 1


def test_multiplication():
    p = Polynomial([1, 1]) * Polynomial([1, -1])
    assert p == Polynomial([1, 0, -1])
    assert Polynomial([1, 2]) * Polynomial([0]) == Polynomial([0])


def test_operands_are_not_changed():
    a, b = Polynomial([1, 2]), Polynomial([3, 4])
    _ = a + b, a * b
    assert (a, b) == (Polynomial([1, 2]), Polynomial([3, 4]))


def test_incompatible_types_return_not_implemented():
    p = Polynomial([1])
    assert p.__add__(1) is NotImplemented
    assert p.__mul__(2) is NotImplemented
    assert p.__eq__([1]) is NotImplemented
    with pytest.raises(TypeError):
        p + 1


def test_equality_hash_and_repr():
    assert Polynomial([1, 2, 0]) == Polynomial([1, 2])
    assert hash(Polynomial([1, 2, 0])) == hash(Polynomial([1, 2]))
    assert repr(Polynomial([1, 0, 2])) == "Polynomial([1, 0, 2])"


def test_empty_coefficients_rejected():
    with pytest.raises(ValueError):
        Polynomial([])


@pytest.mark.parametrize("bad", [["a"], [1, None], "12", 5])
def test_invalid_coefficients_rejected(bad):
    with pytest.raises(TypeError):
        Polynomial(bad)


def test_call_rejects_non_numbers():
    with pytest.raises(TypeError):
        Polynomial([1, 2])("x")
