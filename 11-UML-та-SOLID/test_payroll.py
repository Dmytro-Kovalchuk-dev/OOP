import pytest

from legacy import LegacyEmployee
from payroll import (MemoryEmployeeRepository, Payroll,
                     PayslipFormatter)
from salary import (DeveloperSalary, Employee, InternSalary,
                    ManagerSalary, SalaryStrategy)


def strategies():
    return {"developer": DeveloperSalary(), "manager": ManagerSalary(),
            "intern": InternSalary()}


def make(table=None):
    repo = MemoryEmployeeRepository()
    return Payroll(table or strategies(), repo, PayslipFormatter()), repo


@pytest.mark.parametrize("position", ["developer", "manager", "intern"])
def test_behavior_is_preserved_against_legacy(position):
    payroll, repo = make()
    old, db = LegacyEmployee("Ann", position, 2000), []
    assert payroll.process(Employee("Ann", position, 2000)) == old.payslip()
    old.save(db)
    assert repo.records == db


def test_new_position_added_without_changing_existing_code():
    class DirectorSalary(SalaryStrategy):
        def calculate(self, base):
            return base * 3

    table = {**strategies(), "director": DirectorSalary()}
    payroll, repo = make(table)
    assert "6000.00" in payroll.process(Employee("Bob", "director", 2000))
    assert repo.records == [("Bob", 6000)]


def test_unknown_position_saves_nothing():
    payroll, repo = make()
    with pytest.raises(ValueError):
        payroll.process(Employee("Ann", "ceo", 1))
    assert repo.records == []


def test_zero_base_salary():
    payroll, repo = make()
    payroll.process(Employee("Ann", "manager", 0))
    assert repo.records == [("Ann", 1000)]


def test_invalid_input():
    payroll, _ = make()
    with pytest.raises(TypeError):
        payroll.process("Ann")
    with pytest.raises(ValueError):
        Employee("Ann", "intern", -1)


def test_formatter_is_independent():
    text = PayslipFormatter().format(Employee("Ann", "intern", 10), 5)
    assert text == "Розрахунковий лист: Ann (intern) — 5.00"
