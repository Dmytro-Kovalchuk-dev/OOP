"""Демонстрація задач 9.6–9.10. Запуск: python demo_2.py"""
from contracted import Stack, isqrt
from contracts import ContractError
from interval import Interval, InvariantError
from layers import (BatchError, Repository, UserNotFoundError,
                    UserService, process_all)
from resources import Resource, opened
from result import parse_int, safe_div


def demo_resources():
    log = []
    with Resource("a", log), opened("b", log):
        log.append("робота")
    print("9.6", log)


def demo_contracts():
    print("9.7 isqrt(17) =", isqrt(17))
    try:
        Stack().pop()
    except ContractError as error:
        print("9.7", error)


def demo_interval():
    interval = Interval(0, 4)
    try:
        interval.set_lo(9)
    except InvariantError as error:
        print("9.8", error, "→ лишилось", interval.lo, interval.hi)


def demo_result():
    print("9.9", safe_div(1, 0), safe_div(6, 3), parse_int("x").unwrap_or(0))


def demo_layers():
    service = UserService(Repository({1: "Ія"}))
    try:
        service.get_user(5)
    except UserNotFoundError as error:
        print("9.10", error, "| причина:", repr(error.__cause__))
    try:
        process_all([1, 5, 7], service.get_user)
    except BatchError as error:
        print("9.10 не оброблено:", error.items)


if __name__ == "__main__":
    for demo in (demo_resources, demo_contracts, demo_interval,
                 demo_result, demo_layers):
        demo()
