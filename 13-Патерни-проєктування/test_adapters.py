import pytest

from adapters import (FahrenheitSensorAdapter, Logger, OldLoggerAdapter,
                      TemperatureSensor, report)
from legacy_lib import LegacySensor, OldLogger


@pytest.mark.parametrize("fahrenheit, celsius", [(32, 0), (212, 100),
                                                 (-40, -40)])
def test_sensor_adapter_converts(fahrenheit, celsius):
    sensor = FahrenheitSensorAdapter(LegacySensor(fahrenheit))
    assert isinstance(sensor, TemperatureSensor)
    assert sensor.celsius() == pytest.approx(celsius)


def test_logger_adapter_calls_write_line():
    old = OldLogger()
    logger = OldLoggerAdapter(old, "WARN")
    assert isinstance(logger, Logger)
    logger.log("привіт")
    assert old.lines == ["[WARN] привіт"]


def test_client_depends_only_on_abstractions():
    old = OldLogger()
    report(FahrenheitSensorAdapter(LegacySensor(98.6)), OldLoggerAdapter(old))
    assert old.lines == ["[INFO] Температура: 37.0 °C"]


def test_new_adapter_without_changing_existing_code():
    class KelvinSensor:
        def kelvin(self):
            return 300

    class KelvinAdapter(TemperatureSensor):
        def __init__(self, sensor):
            self._sensor = sensor

        def celsius(self):
            return self._sensor.kelvin() - 273.15

    lines = []

    class ListLogger(Logger):
        def log(self, msg):
            lines.append(msg)

    report(KelvinAdapter(KelvinSensor()), ListLogger())
    assert lines == ["Температура: 26.9 °C"]


def test_client_rejects_non_sensor():
    with pytest.raises(TypeError):
        report(LegacySensor(1), OldLoggerAdapter(OldLogger()))
