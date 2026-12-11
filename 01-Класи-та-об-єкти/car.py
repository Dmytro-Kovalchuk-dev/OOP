"""Задача 1.9: автомобіль."""
from validators import require_non_negative, require_positive, require_text

LITERS_BASE_KM = 100


class Car:
    """Автомобіль із маркою, баком і витратою пального на 100 км.

    Спочатку бак порожній; заправка обмежена місткістю бака.
    """

    def __init__(self, brand, tank_capacity, consumption):
        self.brand = require_text(brand, "brand")
        self.tank_capacity = require_positive(tank_capacity, "tank_capacity")
        self.consumption = require_positive(consumption, "consumption")
        self.fuel_level = 0

    def refuel(self, l):
        """Залити l літрів; понад місткість бака не вміщається."""
        added = self.fuel_level + require_positive(l, "l")
        self.fuel_level = min(self.tank_capacity, added)

    def drive(self, km):
        """Проїхати km; повертає фактичну відстань (обмежену пальним)."""
        require_non_negative(km, "km")
        driven = min(km, self.range_left())
        spent = driven * self.consumption / LITERS_BASE_KM
        self.fuel_level = max(0, self.fuel_level - spent)
        return driven

    def range_left(self):
        """Скільки кілометрів можна проїхати на поточному пальному."""
        return self.fuel_level / self.consumption * LITERS_BASE_KM


if __name__ == "__main__":
    a = Car("Toyota", 50, 8)
    b = Car("Skoda", 40, 6)
    c = Car("Tesla", 1, 1)
    a.refuel(40)
    b.refuel(100)  # у бак вміщається лише 40
    print(a.range_left(), b.fuel_level, c.fuel_level)  # 500.0 40 0
    print(a.drive(600), a.fuel_level)  # 500.0 0.0
    print(b.drive(100), b.fuel_level)  # 100 34.0
