import pytest

from employee import Employee


@pytest.fixture(autouse=True)
def reset_count(monkeypatch):
    monkeypatch.setattr(Employee, "count", 0)


def test_default_salary():
    assert Employee("Іван").salary == 10000


def test_count_tracks_created_objects():
    assert Employee.count == 0
    Employee("А")
    Employee("Б", 500)
    assert Employee.count == 2


def test_raise_salary():
    e = Employee("А", 20000)
    e.raise_salary(10)
    assert e.salary == pytest.approx(22000)


def test_raise_salary_zero_percent_keeps_salary():
    e = Employee("А")
    e.raise_salary(0)
    assert e.salary == 10000


def test_employees_have_independent_salaries():
    a, b = Employee("А"), Employee("Б")
    a.raise_salary(50)
    assert b.salary == 10000


def test_failed_creation_does_not_increase_count():
    with pytest.raises(ValueError):
        Employee("А", -1)
    assert Employee.count == 0


def test_negative_percent_rejected():
    with pytest.raises(ValueError):
        Employee("А").raise_salary(-5)


@pytest.mark.parametrize("name, salary", [("", 1), (5, 1), ("А", "100")])
def test_invalid_arguments_rejected(name, salary):
    with pytest.raises((TypeError, ValueError)):
        Employee(name, salary)
