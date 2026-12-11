import pytest

from temperature import Temperature


def test_celsius_getter_and_setter():
    t = Temperature(20)
    t.celsius = 30
    assert t.celsius == 30


def test_fahrenheit_is_computed_from_celsius():
    assert Temperature(100).fahrenheit == pytest.approx(212)
    assert Temperature(0).fahrenheit == pytest.approx(32)
    assert Temperature(-40).fahrenheit == pytest.approx(-40)


def test_fahrenheit_setter_updates_celsius():
    t = Temperature()
    t.fahrenheit = 212
    assert t.celsius == pytest.approx(100)


def test_changing_celsius_changes_fahrenheit():
    t = Temperature(0)
    t.celsius = 100
    assert t.fahrenheit == pytest.approx(212)


def test_absolute_zero_is_allowed_boundary():
    t = Temperature(-273.15)
    assert t.celsius == -273.15


@pytest.mark.parametrize("value", [-273.16, -300, -1e9])
def test_below_absolute_zero_rejected_in_setter(value):
    t = Temperature(10)
    with pytest.raises(ValueError):
        t.celsius = value
    assert t.celsius == 10


def test_below_absolute_zero_rejected_in_constructor():
    with pytest.raises(ValueError):
        Temperature(-274)


def test_fahrenheit_below_absolute_zero_rejected():
    t = Temperature(10)
    with pytest.raises(ValueError):
        t.fahrenheit = -460
    assert t.celsius == 10


@pytest.mark.parametrize("value", ["20", None, True])
def test_non_numbers_rejected(value):
    with pytest.raises(TypeError):
        Temperature(value)


def test_nan_rejected():
    with pytest.raises(ValueError):
        Temperature(float("nan"))


def test_objects_are_independent():
    a, b = Temperature(10), Temperature(10)
    a.celsius = 99
    assert b.celsius == 10
