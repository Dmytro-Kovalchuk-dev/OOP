"""Задача 7.4: транспорт з абстрактною властивістю max_speed."""
from abc import ABC, abstractmethod

from validators import require_non_negative

CAR_SPEED = 120
BICYCLE_SPEED = 25
PLANE_SPEED = 900


class Vehicle(ABC):
    """Транспорт: max_speed (км/год) задає нащадок, travel_time — спільний."""

    @property
    @abstractmethod
    def max_speed(self):
        """Максимальна швидкість у км/год."""

    def travel_time(self, km):
        """Час у дорозі в годинах на відстань km (>= 0)."""
        distance = require_non_negative(km, "km")
        speed = self.max_speed
        if speed <= 0:
            raise ValueError("max_speed має бути додатною")
        return distance / speed


class Car(Vehicle):
    """Автомобіль: 120 км/год."""

    @property
    def max_speed(self):
        """Швидкість автомобіля."""
        return CAR_SPEED


class Bicycle(Vehicle):
    """Велосипед: 25 км/год."""

    @property
    def max_speed(self):
        """Швидкість велосипеда."""
        return BICYCLE_SPEED


class Plane(Vehicle):
    """Літак: 900 км/год."""

    @property
    def max_speed(self):
        """Швидкість літака."""
        return PLANE_SPEED


if __name__ == "__main__":
    for vehicle in (Car(), Bicycle(), Plane()):
        name = type(vehicle).__name__
        print(name, vehicle.max_speed, vehicle.travel_time(450))
    # Car 120 3.75 / Bicycle 25 18.0 / Plane 900 0.5
