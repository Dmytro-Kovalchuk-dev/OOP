"""Задача 13.4: патерн Adapter."""
from abc import ABC, abstractmethod

FREEZING_F = 32
RATIO = 5 / 9


class TemperatureSensor(ABC):
    """Цільовий інтерфейс датчика температури."""

    @abstractmethod
    def celsius(self):
        """Температура в градусах Цельсія."""


class Logger(ABC):
    """Цільовий інтерфейс логера."""

    @abstractmethod
    def log(self, msg):
        """Записати повідомлення."""


class FahrenheitSensorAdapter(TemperatureSensor):
    """Adapter: LegacySensor → TemperatureSensor."""

    def __init__(self, legacy):
        """Обгорнути старий датчик."""
        self._legacy = legacy

    def celsius(self):
        """Перерахувати Фаренгейти в Цельсії."""
        return (self._legacy.read_fahrenheit() - FREEZING_F) * RATIO


class OldLoggerAdapter(Logger):
    """Adapter: OldLogger.write_line → Logger.log."""

    def __init__(self, old, level="INFO"):
        """Обгорнути старий логер; level — рівень за замовчуванням."""
        self._old = old
        self._level = level

    def log(self, msg):
        """Записати msg через write_line(level, text)."""
        self._old.write_line(self._level, msg)


def report(sensor, logger):
    """Клієнт: знає лише TemperatureSensor і Logger."""
    if not isinstance(sensor, TemperatureSensor):
        raise TypeError("sensor має бути TemperatureSensor")
    logger.log(f"Температура: {sensor.celsius():.1f} °C")
