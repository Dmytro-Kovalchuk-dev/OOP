import math

import pytest

from circle import Circle


def test_area_value():
    assert Circle(2).area == pytest.approx(math.pi * 4)


def test_nothing_computed_until_area_requested():
    assert Circle(2).compute_count == 0


def test_area_is_cached():
    c = Circle(2)
    first, second = c.area, c.area
    assert first == second
    assert c.compute_count == 1


def test_area_recomputed_after_radius_change():
    c = Circle(1)
    c.area
    c.radius = 3
    assert c.area == pytest.approx(math.pi * 9)
    assert c.compute_count == 2


def test_setting_same_radius_keeps_cache():
    c = Circle(2)
    c.area
    c.radius = 2
    c.area
    assert c.compute_count == 1


def test_rejected_radius_keeps_cache_and_value():
    c = Circle(2)
    c.area
    with pytest.raises(ValueError):
        c.radius = -1
    assert c.radius == 2
    c.area
    assert c.compute_count == 1


@pytest.mark.parametrize("radius", [0, -0.1])
def test_non_positive_radius_rejected(radius):
    with pytest.raises(ValueError):
        Circle(radius)


def test_wrong_radius_type_rejected():
    with pytest.raises(TypeError):
        Circle("2")


@pytest.mark.parametrize("name", ["area", "compute_count"])
def test_computed_properties_are_read_only(name):
    with pytest.raises(AttributeError):
        setattr(Circle(1), name, 5)


def test_circles_have_independent_caches():
    a, b = Circle(1), Circle(1)
    a.area
    assert b.compute_count == 0
