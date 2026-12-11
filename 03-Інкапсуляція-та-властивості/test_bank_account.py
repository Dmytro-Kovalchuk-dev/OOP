import pytest

from bank_account import BankAccount


def test_deposit_and_withdraw_change_balance():
    acc = BankAccount("Іван", 100)
    acc.deposit(50)
    acc.withdraw(30)
    assert acc.balance == 120


def test_new_account_starts_empty_by_default():
    acc = BankAccount("Іван")
    assert acc.balance == 0
    assert acc.history() == []


def test_balance_is_read_only():
    acc = BankAccount("Іван", 100)
    with pytest.raises(AttributeError):
        acc.balance = 1_000_000
    assert acc.balance == 100


def test_withdraw_all_money_is_allowed_boundary():
    acc = BankAccount("Іван", 100)
    acc.withdraw(100)
    assert acc.balance == 0


def test_withdraw_more_than_balance_rejected():
    acc = BankAccount("Іван", 100)
    with pytest.raises(ValueError):
        acc.withdraw(100.01)
    assert acc.balance == 100
    assert acc.history() == []


@pytest.mark.parametrize("amount", [0, -5])
def test_non_positive_amounts_rejected(amount):
    acc = BankAccount("Іван", 100)
    with pytest.raises(ValueError):
        acc.deposit(amount)
    with pytest.raises(ValueError):
        acc.withdraw(amount)


def test_history_records_operations_in_order():
    acc = BankAccount("Іван")
    acc.deposit(50)
    acc.withdraw(20)
    assert acc.history() == [("deposit", 50), ("withdraw", 20)]


def test_history_returns_copy():
    acc = BankAccount("Іван")
    acc.deposit(10)
    acc.history().append(("hack", 999))
    assert acc.history() == [("deposit", 10)]


def test_invalid_constructor_data_rejected():
    with pytest.raises(ValueError):
        BankAccount("", 0)
    with pytest.raises(ValueError):
        BankAccount("Іван", -1)
    with pytest.raises(TypeError):
        BankAccount("Іван", "100")


def test_accounts_are_independent():
    a, b = BankAccount("А", 10), BankAccount("Б", 10)
    a.deposit(5)
    assert (b.balance, b.history()) == (10, [])
