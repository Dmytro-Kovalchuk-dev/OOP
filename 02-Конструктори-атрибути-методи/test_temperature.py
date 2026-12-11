import pytest

from temperature import Temperature


def test_default_is_zero_celsius():
    assert Temperature().celsius == 0


def test_from_fahrenheit():
    assert Temperature.from_fahrenheit(212).celsius == pytest.approx(100)
    assert Temperature.from_fahrenheit(32).celsius == pytest.approx(0)
    assert Temperature.from_fahrenheit(-40).celsius == pytest.approx(-40)


def test_from_kelvin():
    assert Temperature.from_kelvin(300).celsius == pytest.approx(26.85)


def test_absolute_zero_is_allowed_boundary():
    assert Temperature.from_kelvin(0).celsius == -273.15


def test_to_fahrenheit():
    assert Temperature(100).to_fahrenheit() == pytest.approx(212)
    assert Temperature(-40).to_fahrenheit() == pytest.approx(-40)


def test_is_valid_boundaries_and_junk():
    assert Temperature.is_valid(-273.15)
    assert not Temperature.is_valid(-273.16)
    assert not Temperature.is_valid("20")
    assert not Temperature.is_valid(True)
    assert not Temperature.is_valid(float("nan"))


def test_below_absolute_zero_rejected():
    with pytest.raises(ValueError):
        Temperature(-300)
    with pytest.raises(ValueError):
        Temperature.from_kelvin(-1)


def test_non_numbers_rejected():
    with pytest.raises(TypeError):
        Temperature("20")
    with pytest.raises(TypeError):
        Temperature.from_fahrenheit(None)


def test_objects_are_independent():
    a, b = Temperature(10), Temperature(10)
    a.celsius = 99
    assert b.celsius == 10
