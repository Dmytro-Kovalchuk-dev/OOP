import pytest

from vehicles import Bike, Car, Truck, Vehicle


@pytest.mark.parametrize("vehicle, wheels", [
    (Vehicle("X", 0), 0), (Car("Toyota", 180), 4),
    (Bike("BMX", 25), 2), (Truck("MAN", 90, 20), 6),
])
def test_wheels(vehicle, wheels):
    assert vehicle.wheels() == wheels


def test_describe_in_each_class_extends_the_base_one():
    assert Vehicle("X", 10).describe() == "X: 10 км/год, коліс: 0"
    assert Car("Toyota", 180).describe() == (
        "Toyota: 180 км/год, коліс: 4, дверей: 4")
    assert Bike("BMX", 25, 3).describe() == (
        "BMX: 25 км/год, коліс: 2, передач: 3")
    assert Truck("MAN", 90, 20).describe() == (
        "MAN: 90 км/год, коліс: 6, вантажопідйомність: 20 т")


def test_isinstance_checks():
    truck = Truck("MAN", 90, 20)
    assert isinstance(truck, Truck) and isinstance(truck, Vehicle)
    assert not isinstance(truck, Car)
    assert not isinstance(Vehicle("X", 1), Truck)
    assert all(issubclass(c, Vehicle) for c in (Car, Bike, Truck))


def test_base_attributes_set_by_parent_constructor():
    for vehicle in (Car("A", 1), Bike("A", 1), Truck("A", 1, 1)):
        assert (vehicle.brand, vehicle.speed) == ("A", 1)


def test_zero_speed_is_allowed_boundary():
    assert Car("Toyota", 0).speed == 0


@pytest.mark.parametrize("doors", [2, 5])
def test_door_boundaries_allowed(doors):
    assert Car("A", 1, doors).doors == doors


@pytest.mark.parametrize("factory", [
    lambda: Car("A", -1), lambda: Car("A", 1, 1), lambda: Car("A", 1, 6),
    lambda: Bike("A", 1, 0), lambda: Truck("A", 1, 0),
    lambda: Truck("A", 1, -5), lambda: Vehicle("", 1),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


@pytest.mark.parametrize("factory", [
    lambda: Car("A", "fast"), lambda: Car("A", 1, 4.5),
    lambda: Bike("A", 1, "3"), lambda: Truck("A", 1, None),
    lambda: Vehicle(None, 1),
])
def test_wrong_types_rejected(factory):
    with pytest.raises(TypeError):
        factory()
