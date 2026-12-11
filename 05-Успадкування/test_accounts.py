import pytest

from accounts import Account, CheckingAccount, SavingsAccount


def test_account_deposit_and_withdraw():
    acc = Account(100)
    acc.deposit(50)
    acc.withdraw(30)
    assert acc.balance == 120


def test_account_cannot_overdraw():
    acc = Account(100)
    with pytest.raises(ValueError):
        acc.withdraw(100.01)
    assert acc.balance == 100


def test_withdraw_exact_balance_is_boundary():
    acc = Account(100)
    acc.withdraw(100)
    assert acc.balance == 0


def test_savings_add_interest():
    acc = SavingsAccount(1000, 5)
    acc.add_interest()
    assert acc.balance == pytest.approx(1050)
    acc.add_interest()
    assert acc.balance == pytest.approx(1102.5)


def test_savings_zero_rate_and_empty_balance():
    acc = SavingsAccount(1000, 0)
    acc.add_interest()
    assert acc.balance == 1000
    empty = SavingsAccount()
    empty.add_interest()
    assert empty.balance == 0


def test_savings_inherits_withdraw_rule():
    acc = SavingsAccount(100, 5)
    acc.withdraw(100)
    with pytest.raises(ValueError):
        acc.withdraw(1)


def test_checking_allows_overdraft_up_to_limit():
    acc = CheckingAccount(100, 50)
    acc.withdraw(150)
    assert acc.balance == -50


def test_checking_rejects_over_the_limit_and_keeps_balance():
    acc = CheckingAccount(100, 50)
    with pytest.raises(ValueError):
        acc.withdraw(150.01)
    assert acc.balance == 100


def test_checking_without_limit_behaves_like_account():
    acc = CheckingAccount(100)
    with pytest.raises(ValueError):
        acc.withdraw(101)


def test_isinstance_checks():
    savings, checking = SavingsAccount(), CheckingAccount()
    assert isinstance(savings, Account) and isinstance(checking, Account)
    assert not isinstance(savings, CheckingAccount)
    assert not isinstance(checking, SavingsAccount)
    assert not isinstance(Account(), SavingsAccount)


def test_parent_constructor_sets_balance_and_validates_it():
    assert SavingsAccount(10, 1).balance == 10
    assert CheckingAccount(10, 1).balance == 10
    with pytest.raises(ValueError):
        SavingsAccount(-1)
    with pytest.raises(ValueError):
        CheckingAccount(-1)


@pytest.mark.parametrize("factory", [
    lambda: SavingsAccount(0, -1), lambda: SavingsAccount(0, 101),
    lambda: CheckingAccount(0, -5), lambda: Account(5).withdraw(0),
    lambda: CheckingAccount(5, 5).withdraw(-1),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        SavingsAccount(100, "5")
    with pytest.raises(TypeError):
        Account("100")
