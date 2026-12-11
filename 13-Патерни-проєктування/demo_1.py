"""Демонстрація задач 13.1–13.5. Запуск: python demo_1.py"""
from adapters import FahrenheitSensorAdapter, OldLoggerAdapter, report
from beverages import Caramel, Espresso, Milk, Sugar
from config import AppConfig
from legacy_lib import LegacySensor, OldLogger
from pizza import PizzaBuilder, PizzaDirector
from shape_factory import ShapeFactory


def demo_singleton():
    AppConfig().set("debug", True)
    print("13.1", AppConfig() is AppConfig(), AppConfig().get("debug"))


def demo_factory():
    factory = ShapeFactory()
    print("13.2", factory.create("rect", 2, 3).area(),
          round(factory.create("circle", 1).area(), 2))


def demo_builder():
    print("13.3", PizzaDirector().pepperoni(PizzaBuilder()))


def demo_adapter():
    old = OldLogger()
    report(FahrenheitSensorAdapter(LegacySensor(98.6)),
           OldLoggerAdapter(old))
    print("13.4", old.lines)


def demo_decorator():
    drink = Sugar(Sugar(Caramel(Milk(Espresso()))))
    print("13.5", drink.description(), drink.cost())


if __name__ == "__main__":
    for demo in (demo_singleton, demo_factory, demo_builder,
                 demo_adapter, demo_decorator):
        demo()
