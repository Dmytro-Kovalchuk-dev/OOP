import pytest

from bank import (Account, AccountClosedError, BankError,
                  InsufficientFundsError)


def test_deposit_and_withdraw():
    account = Account(100)
    account.deposit(50)
    account.withdraw(30)
    assert account.balance == 120


def test_withdraw_exact_balance_is_allowed():
    account = Account(10)
    account.withdraw(10)
    assert account.balance == 0


def test_insufficient_funds_carries_data():
    account = Account(10)
    with pytest.raises(InsufficientFundsError) as info:
        account.withdraw(25)
    assert (info.value.balance, info.value.needed) == (10, 25)
    assert account.balance == 10


def test_closed_account_rejects_operations():
    account = Account(10)
    account.close()
    for call, name in ((lambda: account.deposit(1), "deposit"),
                       (lambda: account.withdraw(1), "withdraw"),
                       (account.close, "close")):
        with pytest.raises(AccountClosedError) as info:
            call()
        assert info.value.operation == name


def test_except_bank_error_catches_everything():
    account = Account(5)
    caught = []
    for action in (lambda: account.withdraw(99), account.close,
                   lambda: account.deposit(1)):
        try:
            action()
        except BankError as error:
            caught.append(type(error))
    assert caught == [InsufficientFundsError, AccountClosedError]


def test_hierarchy():
    assert issubclass(InsufficientFundsError, BankError)
    assert issubclass(AccountClosedError, BankError)
    assert issubclass(BankError, Exception)


@pytest.mark.parametrize("amount, error", [(0, ValueError),
                                           (-5, ValueError),
                                           ("5", TypeError)])
def test_invalid_amounts_rejected(amount, error):
    account = Account(10)
    with pytest.raises(error):
        account.deposit(amount)
    with pytest.raises(error):
        account.withdraw(amount)
    assert account.balance == 10


def test_negative_initial_balance_rejected():
    with pytest.raises(ValueError):
        Account(-1)
