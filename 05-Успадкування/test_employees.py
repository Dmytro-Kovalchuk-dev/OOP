import pytest

from employees import Developer, Employee, Manager, total_payroll


def test_pay_of_each_class():
    assert Employee("Іван", 10000).pay() == 10000
    assert Manager("Олена", 20000, 5000).pay() == 25000
    assert Developer("Петро", 15000, "senior").pay() == 20000


@pytest.mark.parametrize("level, extra", [
    ("junior", 0), ("middle", 2000), ("senior", 5000),
])
def test_developer_allowance_by_level(level, extra):
    assert Developer("Д", 10000, level).pay() == 10000 + extra


def test_defaults_are_neutral():
    assert Developer("Д", 10000).pay() == 10000
    assert Manager("М", 10000).pay() == 10000


def test_total_payroll():
    staff = [Employee("А", 100), Manager("Б", 200, 50),
             Developer("В", 300, "middle")]
    assert total_payroll(staff) == 100 + 250 + 2300


def test_total_payroll_of_empty_list_is_zero():
    assert total_payroll([]) == 0


def test_total_payroll_rejects_foreign_objects():
    with pytest.raises(TypeError):
        total_payroll([Employee("А", 100), "не працівник"])


def test_isinstance_checks():
    manager = Manager("М", 1)
    assert isinstance(manager, Manager) and isinstance(manager, Employee)
    assert not isinstance(manager, Developer)
    assert not isinstance(Employee("А", 1), Manager)


def test_parent_constructor_sets_name_and_rate():
    dev = Developer("  Петро ", 15000)
    assert (dev.name, dev.rate) == ("Петро", 15000)


def test_zero_rate_is_allowed_boundary():
    assert Employee("А", 0).pay() == 0


@pytest.mark.parametrize("factory", [
    lambda: Employee("А", -1), lambda: Manager("А", 1, -1),
    lambda: Developer("А", 1, "lead"), lambda: Employee("", 1),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        Employee("А", "100")
    with pytest.raises(TypeError):
        Manager(None, 1)
