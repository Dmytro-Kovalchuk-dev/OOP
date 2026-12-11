import pytest

from money import Money


def test_str_format():
    assert str(Money(1250)) == "12.50 грн"


@pytest.mark.parametrize("kopecks, text", [
    (0, "0.00 грн"), (5, "0.05 грн"), (100, "1.00 грн"),
])
def test_str_boundaries(kopecks, text):
    assert str(Money(kopecks)) == text


def test_to_float():
    assert Money(1250).to_float() == pytest.approx(12.5)


def test_from_float_avoids_binary_noise():
    assert Money.from_float(0.1 + 0.2).kopecks == 30
    assert Money.from_float(12.5).kopecks == 1250


def test_from_float_rounds_half_up():
    assert Money.from_float(12.505).kopecks == 1251


@pytest.mark.parametrize("text, kopecks", [
    ("12.50", 1250), ("12.5", 1250), ("7", 700), ("0.01", 1),
])
def test_from_string(text, kopecks):
    assert Money.from_string(text).kopecks == kopecks


@pytest.mark.parametrize("text", ["12.505", "abc", "-1", "1,5", ""])
def test_from_string_rejects_bad_text(text):
    with pytest.raises(ValueError):
        Money.from_string(text)


def test_negative_amounts_rejected():
    with pytest.raises(ValueError):
        Money(-1)
    with pytest.raises(ValueError):
        Money.from_float(-0.5)


@pytest.mark.parametrize("value", ["5", 1.5, None, True])
def test_constructor_rejects_non_integers(value):
    with pytest.raises(TypeError):
        Money(value)


def test_objects_are_independent():
    a, b = Money(100), Money(100)
    a.kopecks = 5
    assert b.kopecks == 100
