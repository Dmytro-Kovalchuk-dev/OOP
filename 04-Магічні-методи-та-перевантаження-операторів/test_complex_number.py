import pytest

from complex_number import Complex


def test_add_sub_mul():
    a, b = Complex(1, 2), Complex(3, -4)
    assert a + b == Complex(4, -2)
    assert a - b == Complex(-2, 6)
    assert a * b == Complex(11, 2)
    assert Complex(1, 2) * Complex(3, 4) == Complex(-5, 10)


def test_operations_with_real_numbers_on_both_sides():
    c = Complex(1, 2)
    assert c + 2 == Complex(3, 2)
    assert 2 + c == Complex(3, 2)
    assert c - 2 == Complex(-1, 2)
    assert 2 - c == Complex(1, -2)
    assert c * 2 == Complex(2, 4)
    assert 2 * c == Complex(2, 4)
    assert 0.5 + c == Complex(1.5, 2)


def test_abs_and_conjugate():
    assert abs(Complex(3, 4)) == pytest.approx(5.0)
    assert abs(Complex()) == 0
    assert Complex(3, 4).conjugate() == Complex(3, -4)
    assert Complex(3).conjugate() == Complex(3, 0)


def test_operands_are_not_changed():
    a, b = Complex(1, 2), Complex(3, 4)
    _ = a + b, a - b, a * b, a.conjugate()
    assert (a, b) == (Complex(1, 2), Complex(3, 4))


def test_equality_with_real_numbers():
    assert Complex(2, 0) == 2
    assert 2 == Complex(2, 0)
    assert Complex(2, 1) != 2
    assert Complex(0, 0) == 0.0


def test_hash_matches_equality_and_builtin_complex():
    assert hash(Complex(2, 0)) == hash(2)
    assert hash(Complex(1, 2)) == hash(complex(1, 2))
    assert len({Complex(1, 2), Complex(1, 2)}) == 1


def test_str_and_repr():
    assert str(Complex(3, 4)) == "3+4i"
    assert str(Complex(3, -4)) == "3-4i"
    assert str(Complex(2.5, 0)) == "2.5+0i"
    assert repr(Complex(1, -2)) == "Complex(1, -2)"


def test_incompatible_types_return_not_implemented():
    c = Complex(1, 2)
    for method in (c.__add__, c.__radd__, c.__sub__, c.__rsub__,
                   c.__mul__, c.__rmul__, c.__eq__):
        assert method("2") is NotImplemented
    assert c.__add__(True) is NotImplemented
    with pytest.raises(TypeError):
        c + "2"
    with pytest.raises(TypeError):
        "2" * c


def test_equality_with_unrelated_types_is_false():
    assert Complex(1, 2) != "1+2i"
    assert Complex(1, 2) != (1, 2)


@pytest.mark.parametrize("real, imag", [("1", 0), (0, None), (True, 1)])
def test_constructor_rejects_non_numbers(real, imag):
    with pytest.raises(TypeError):
        Complex(real, imag)


@pytest.mark.parametrize("bad", [float("nan"), float("inf")])
def test_constructor_rejects_non_finite_values(bad):
    with pytest.raises(ValueError):
        Complex(bad, 0)
