import pytest

from thermostat import Thermostat


def test_target_inside_range_is_kept():
    t = Thermostat(10, 30, 22)
    assert t.target == 22


@pytest.mark.parametrize("value, expected", [
    (5, 10), (-100, 10), (31, 30), (1000, 30),
])
def test_target_is_clamped_not_rejected(value, expected):
    t = Thermostat(10, 30)
    t.target = value
    assert t.target == expected


@pytest.mark.parametrize("value", [10, 30])
def test_range_boundaries_are_allowed(value):
    t = Thermostat(10, 30)
    t.target = value
    assert t.target == value


def test_constructor_clamps_initial_target():
    assert Thermostat(15, 25, 40).target == 25


def test_heating_needed():
    t = Thermostat(10, 30, 20)
    assert t.heating_needed(19.9)
    assert not t.heating_needed(20)
    assert not t.heating_needed(25)


def test_heating_depends_on_clamped_target():
    t = Thermostat(10, 30)
    t.target = 100
    assert t.heating_needed(29)
    assert not t.heating_needed(30)


def test_range_is_read_only():
    t = Thermostat()
    with pytest.raises(AttributeError):
        t.min_t = 0
    with pytest.raises(AttributeError):
        t.max_t = 100


@pytest.mark.parametrize("min_t, max_t", [(30, 10), (20, 20)])
def test_invalid_range_rejected(min_t, max_t):
    with pytest.raises(ValueError):
        Thermostat(min_t, max_t)


def test_non_numbers_rejected():
    with pytest.raises(TypeError):
        Thermostat("10", 30)
    with pytest.raises(TypeError):
        Thermostat().target = "20"
    with pytest.raises(TypeError):
        Thermostat().heating_needed(None)


def test_thermostats_are_independent():
    a, b = Thermostat(), Thermostat()
    a.target = 12
    assert b.target == 20
