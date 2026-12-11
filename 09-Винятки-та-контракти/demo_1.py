"""Демонстрація задач 9.1–9.5. Запуск: python demo_1.py"""
from bank import Account, BankError
from config import ConfigError, load_port
from retry import RetryError, retry
from transaction import Database, Transaction
from validation import ValidationError, collect_errors, validate_user


def demo_bank():
    account = Account(10)
    for action in (lambda: account.withdraw(50), account.close,
                   lambda: account.deposit(5)):
        try:
            action()
        except BankError as error:
            print("9.1", type(error).__name__, "→", error)


def demo_validation():
    data = {"name": "", "age": 200, "email": "x"}
    try:
        validate_user(data)
    except ValidationError as error:
        print("9.2 перша помилка:", error.field)
    print("9.2 усі поля:", [e.field for e in collect_errors(data)])


def demo_config():
    try:
        load_port({"port": "abc"})
    except ConfigError as error:
        print("9.3", error, "| причина:", repr(error.__cause__))


def demo_retry():
    state = {"calls": 0}

    def flaky():
        state["calls"] += 1
        if state["calls"] < 3:
            raise ValueError(f"збій {state['calls']}")
        return "успіх"

    print("9.4", retry(flaky, 5, ValueError), "після", state["calls"])
    try:
        retry(lambda: 1 / 0, 2, ZeroDivisionError)
    except RetryError as error:
        print("9.4", error, len(error.errors))


def demo_transaction():
    db = Database({"a": 1})
    try:
        with Transaction(db):
            db.data["a"] = 99
            raise RuntimeError("збій")
    except RuntimeError:
        print("9.5 після відкату:", db.data)


if __name__ == "__main__":
    for demo in (demo_bank, demo_validation, demo_config, demo_retry,
                 demo_transaction):
        demo()
