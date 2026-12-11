"""Демонстрація задач 10.1–10.5. Запуск: python demo_1.py"""
from dataclasses import asdict, replace

from cart import Cart
from data_classes import Point, Student
from generators import chunks, primes, take, windows
from iterators import Countdown, Fibonacci
from money import Money


def demo_dataclasses():
    points = sorted([Point(2, 1), Point(1, 5), Point(1, 2)])
    print("10.1", points, Point(1, 2) == Point(1, 2))
    student = Student("Ія", grades=[5, 4])
    print("10.1", asdict(student), replace(student, group="КН-22"))


def demo_money():
    total = Money(10).add(Money(5.5))
    print("10.2", total, len({Money(1), Money(1)}))
    try:
        total.amount = 0
    except AttributeError as error:
        print("10.2 помилка:", type(error).__name__)


def demo_cart():
    first, second = Cart(), Cart()
    first.add("чай", 20, 2)
    print("10.3", first.total(), second.items)


def demo_iterators():
    fib, countdown = Fibonacci(6), Countdown(3)
    print("10.4", list(fib), list(fib), list(countdown), list(countdown))


def demo_generators():
    print("10.5", list(chunks(range(5), 2)), list(windows("abcd", 3)))
    print("10.5", list(take(primes(), 8)))


if __name__ == "__main__":
    for demo in (demo_dataclasses, demo_money, demo_cart, demo_iterators,
                 demo_generators):
        demo()
