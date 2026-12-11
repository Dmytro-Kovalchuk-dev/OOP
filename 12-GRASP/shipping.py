"""Задача 12.4 — GRASP: Low Coupling (Shipping не знає про Address)."""
LOCAL_COST = 50
REMOTE_COST = 120


class City:
    """Місто з назвою."""

    def __init__(self, name):
        """Створити місто."""
        self.name = name


class Address:
    """Адреса. Приховує місто за делегатом city_name()."""

    def __init__(self, city):
        """Створити адресу в місті city."""
        self._city = city

    def city_name(self):
        """Назва міста цієї адреси."""
        return self._city.name


class Customer:
    """Клієнт. Low Coupling: делегує city_name() адресі, тож
    зовнішній код не ходить ланцюжком customer.address.city.name."""

    def __init__(self, name, address):
        """Створити клієнта з адресою."""
        self._name = name
        self._address = address

    def city_name(self):
        """Назва міста клієнта (делегат до Address)."""
        return self._address.city_name()


class Shipping:
    """Low Coupling: знає лише метод city_name() і працює з будь-яким
    об'єктом, який його має (утиная типізація)."""

    def __init__(self, home_city):
        """Запам'ятати місто складу."""
        self._home_city = home_city

    def cost(self, customer):
        """Вартість доставки: у місті складу дешевше."""
        if customer.city_name() == self._home_city:
            return LOCAL_COST
        return REMOTE_COST
