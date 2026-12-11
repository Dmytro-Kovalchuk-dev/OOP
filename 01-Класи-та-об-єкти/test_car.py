import pytest

from car import Car


def make_car():
    return Car("Toyota", 50, 8)


def test_new_car_has_empty_tank():
    car = make_car()
    assert car.fuel_level == 0
    assert car.range_left() == 0


def test_refuel_and_range():
    car = make_car()
    car.refuel(40)
    assert car.range_left() == pytest.approx(500)


def test_refuel_capped_by_tank_capacity():
    car = make_car()
    car.refuel(1000)
    assert car.fuel_level == 50


def test_drive_within_range():
    car = make_car()
    car.refuel(40)
    assert car.drive(100) == 100
    assert car.fuel_level == pytest.approx(32)


def test_drive_limited_by_fuel():
    car = make_car()
    car.refuel(8)
    assert car.drive(500) == pytest.approx(100)
    assert car.fuel_level == pytest.approx(0)


def test_drive_with_empty_tank_and_zero_km():
    car = make_car()
    assert car.drive(50) == 0
    car.refuel(10)
    assert car.drive(0) == 0
    assert car.fuel_level == 10


def test_cars_are_independent():
    a, b = make_car(), make_car()
    a.refuel(10)
    assert b.fuel_level == 0


@pytest.mark.parametrize("liters", [0, -5])
def test_refuel_rejects_non_positive(liters):
    with pytest.raises(ValueError):
        make_car().refuel(liters)


def test_drive_rejects_negative_distance():
    with pytest.raises(ValueError):
        make_car().drive(-1)


def test_invalid_constructor_data():
    with pytest.raises(ValueError):
        Car("Toyota", 0, 8)
    with pytest.raises(TypeError):
        Car("Toyota", 50, "8")
