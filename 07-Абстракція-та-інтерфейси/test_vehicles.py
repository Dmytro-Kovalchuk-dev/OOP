import pytest

from vehicles import Bicycle, Car, Plane, Vehicle


def test_vehicle_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Vehicle()


def test_subclass_without_max_speed_cannot_be_instantiated():
    class Broken(Vehicle):
        pass

    with pytest.raises(TypeError):
        Broken()


@pytest.mark.parametrize("vehicle, speed", [
    (Car(), 120), (Bicycle(), 25), (Plane(), 900),
])
def test_max_speed_of_each_vehicle(vehicle, speed):
    assert vehicle.max_speed == speed


def test_travel_time():
    assert Car().travel_time(240) == pytest.approx(2.0)
    assert Bicycle().travel_time(50) == pytest.approx(2.0)
    assert Plane().travel_time(450) == pytest.approx(0.5)


def test_zero_distance_takes_no_time():
    for vehicle in (Car(), Bicycle(), Plane()):
        assert vehicle.travel_time(0) == 0


def test_same_distance_is_faster_by_plane():
    times = [v.travel_time(900) for v in (Bicycle(), Car(), Plane())]
    assert times == sorted(times, reverse=True)


def test_max_speed_is_read_only():
    with pytest.raises(AttributeError):
        Car().max_speed = 200


def test_custom_vehicle_uses_the_shared_travel_time():
    class Rocket(Vehicle):
        @property
        def max_speed(self):
            return 28000

    assert Rocket().travel_time(28000) == pytest.approx(1.0)
    assert isinstance(Rocket(), Vehicle)


def test_non_positive_max_speed_rejected():
    class Stuck(Vehicle):
        @property
        def max_speed(self):
            return 0

    with pytest.raises(ValueError):
        Stuck().travel_time(10)


def test_negative_distance_rejected():
    with pytest.raises(ValueError):
        Car().travel_time(-1)


def test_wrong_distance_type_rejected():
    with pytest.raises(TypeError):
        Car().travel_time("100")
    with pytest.raises(TypeError):
        Plane().travel_time(None)
