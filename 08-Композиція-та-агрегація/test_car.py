import pytest

from car import Car


def test_new_car_is_stopped_with_zero_mileage():
    car = Car(100)
    assert not car.engine_running and car.mileage == 0 and car.power == 100


def test_start_and_stop_delegate_to_engine():
    car = Car(100)
    car.start()
    assert car.engine_running
    car.stop()
    assert not car.engine_running


def test_drive_accumulates_mileage():
    car = Car(100)
    car.start()
    car.drive(10)
    car.drive(2.5)
    car.drive(0)
    assert car.mileage == 12.5


def test_drive_with_stopped_engine_raises_runtime_error():
    car = Car(100)
    with pytest.raises(RuntimeError):
        car.drive(5)
    assert car.mileage == 0


@pytest.mark.parametrize("km, error", [(-1, ValueError), ("5", TypeError),
                                       (True, TypeError)])
def test_drive_rejects_bad_distance(km, error):
    car = Car(100)
    car.start()
    with pytest.raises(error):
        car.drive(km)


@pytest.mark.parametrize("power", [0, -5])
def test_invalid_power_rejected(power):
    with pytest.raises(ValueError):
        Car(power)


def test_engine_is_not_exposed_and_not_shared():
    first, second = Car(100), Car(100)
    first.start()
    assert not hasattr(first, "engine") and not second.engine_running


def test_mileage_cannot_be_set_from_outside():
    car = Car(100)
    with pytest.raises(AttributeError):
        car.mileage = 999
