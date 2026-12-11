import pytest

from fraction import Fraction


@pytest.mark.parametrize("args, expected", [
    ((2, 4), (1, 2)), ((-2, 4), (-1, 2)), ((2, -4), (-1, 2)),
    ((-2, -4), (1, 2)), ((0, 5), (0, 1)), ((7,), (7, 1)),
])
def test_reduction_and_sign_normalization(args, expected):
    f = Fraction(*args)
    assert (f.numerator, f.denominator) == expected


def test_zero_denominator_rejected():
    with pytest.raises(ValueError):
        Fraction(1, 0)


@pytest.mark.parametrize("args", [(1.5, 2), (1, "2"), (True, 1)])
def test_non_integers_rejected(args):
    with pytest.raises(TypeError):
        Fraction(*args)


def test_arithmetic():
    a, b = Fraction(1, 2), Fraction(1, 3)
    assert a + b == Fraction(5, 6)
    assert a - b == Fraction(1, 6)
    assert a * b == Fraction(1, 6)
    assert a / b == Fraction(3, 2)


def test_results_are_reduced_and_operands_unchanged():
    a, b = Fraction(1, 2), Fraction(1, 2)
    assert str(a + b) == "1"
    assert (a, b) == (Fraction(1, 2), Fraction(1, 2))


def test_division_by_zero_fraction():
    with pytest.raises(ZeroDivisionError):
        Fraction(1, 2) / Fraction(0)


def test_equality_and_hash():
    assert Fraction(1, 2) == Fraction(2, 4)
    assert Fraction(1, 2) != Fraction(1, 3)
    assert hash(Fraction(1, 2)) == hash(Fraction(3, 6))
    assert len({Fraction(1, 2), Fraction(2, 4)}) == 1


def test_ordering_via_total_ordering():
    small, big = Fraction(1, 3), Fraction(1, 2)
    assert small < big and small <= big
    assert big > small and big >= small
    assert small <= Fraction(2, 6) and small >= Fraction(2, 6)
    assert sorted([big, Fraction(-1), small]) == [Fraction(-1), small, big]


def test_negative_fractions_compare_correctly():
    assert Fraction(-1, 2) < Fraction(-1, 3)


def test_float_conversion():
    assert float(Fraction(1, 4)) == 0.25
    assert float(Fraction(-1, 2)) == -0.5


def test_incompatible_types_return_not_implemented():
    f = Fraction(1, 2)
    for method in (f.__add__, f.__sub__, f.__mul__, f.__truediv__,
                   f.__eq__, f.__lt__):
        assert method(0.5) is NotImplemented
    with pytest.raises(TypeError):
        f + 1
    with pytest.raises(TypeError):
        f < 1


def test_str_and_repr():
    assert str(Fraction(3, -6)) == "-1/2"
    assert str(Fraction(4, 2)) == "2"
    assert repr(Fraction(1, 2)) == "Fraction(1, 2)"
