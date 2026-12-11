import pytest

from math_utils import MathUtils


@pytest.mark.parametrize("a, b, expected", [
    (48, 18, 6), (0, 5, 5), (7, 0, 7), (0, 0, 0), (-12, 18, 6),
])
def test_gcd(a, b, expected):
    assert MathUtils.gcd(a, b) == expected


@pytest.mark.parametrize("n, expected", [
    (-7, False), (0, False), (1, False), (2, True), (9, False),
    (97, True), (100, False),
])
def test_is_prime(n, expected):
    assert MathUtils.is_prime(n) is expected


@pytest.mark.parametrize("n, expected", [
    (0, 1), (1, 1), (5, 120), (10, 3628800),
])
def test_factorial(n, expected):
    assert MathUtils.factorial(n) == expected


@pytest.mark.parametrize("n, expected", [
    (0, 0), (1, 1), (2, 1), (10, 55), (50, 12586269025),
])
def test_fibonacci(n, expected):
    assert MathUtils.fibonacci(n) == expected


@pytest.mark.parametrize("method", [MathUtils.factorial, MathUtils.fibonacci])
def test_negative_argument_rejected(method):
    with pytest.raises(ValueError):
        method(-1)


@pytest.mark.parametrize("value", [2.5, "5", None, True])
def test_non_integers_rejected(value):
    with pytest.raises(TypeError):
        MathUtils.is_prime(value)
    with pytest.raises(TypeError):
        MathUtils.gcd(value, 1)
    with pytest.raises(TypeError):
        MathUtils.factorial(value)
