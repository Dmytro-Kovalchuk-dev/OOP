"""Задача 5.2: транспортні засоби."""
from validators import (
    require_in_range, require_int, require_non_negative, require_positive,
    require_text,
)

CAR_WHEELS = 4
BIKE_WHEELS = 2
TRUCK_WHEELS = 6
DOORS_RANGE = (2, 5)


class Vehicle:
    """Транспортний засіб із маркою та швидкістю (км/год)."""

    def __init__(self, brand, speed):
        """Створити засіб; швидкість не може бути від'ємною."""
        self.brand = require_text(brand, "brand").strip()
        self.speed = require_non_negative(speed, "speed")

    def wheels(self):
        """Кількість коліс (у загальному засобі — 0)."""
        return 0

    def describe(self):
        """Короткий опис: марка, швидкість, кількість коліс."""
        return f"{self.brand}: {self.speed} км/год, коліс: {self.wheels()}"


class Car(Vehicle):
    """Легковий автомобіль: 4 колеса й кількість дверей."""

    def __init__(self, brand, speed, doors=4):
        """Створити авто; doors у межах 2..5."""
        super().__init__(brand, speed)
        checked = require_int(doors, "doors")
        self.doors = require_in_range(checked, DOORS_RANGE, "doors")

    def wheels(self):
        """Чотири колеса."""
        return CAR_WHEELS

    def describe(self):
        """Базовий опис плюс кількість дверей."""
        return f"{super().describe()}, дверей: {self.doors}"


class Bike(Vehicle):
    """Велосипед: 2 колеса й кількість передач."""

    def __init__(self, brand, speed, gears=1):
        """Створити велосипед; передач не менше однієї."""
        super().__init__(brand, speed)
        self.gears = require_positive(require_int(gears, "gears"), "gears")

    def wheels(self):
        """Два колеса."""
        return BIKE_WHEELS

    def describe(self):
        """Базовий опис плюс кількість передач."""
        return f"{super().describe()}, передач: {self.gears}"


class Truck(Vehicle):
    """Вантажівка: 6 коліс і вантажопідйомність у тоннах."""

    def __init__(self, brand, speed, capacity):
        """Створити вантажівку; вантажопідйомність додатна."""
        super().__init__(brand, speed)
        self.capacity = require_positive(capacity, "capacity")

    def wheels(self):
        """Шість коліс."""
        return TRUCK_WHEELS

    def describe(self):
        """Базовий опис плюс вантажопідйомність."""
        return f"{super().describe()}, вантажопідйомність: {self.capacity} т"


if __name__ == "__main__":
    for vehicle in (Car("Toyota", 180), Bike("BMX", 25, 3),
                    Truck("MAN", 90, 20)):
        print(vehicle.describe())
