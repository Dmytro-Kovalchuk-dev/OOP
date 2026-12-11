import pytest

from employees import (Employee, dept_totals, group_by, sort_employees,
                       top_n)

STAFF = [Employee("Ann", "IT", 100), Employee("Bob", "HR", 50),
         Employee("Cid", "IT", 150), Employee("Dan", "HR", 70)]


def names(items):
    return [e.name for e in items]


def test_sort_by_dept_then_salary_descending():
    assert names(sort_employees(STAFF)) == ["Dan", "Bob", "Cid", "Ann"]


def test_sort_does_not_change_source():
    sort_employees(STAFF)
    assert names(STAFF) == ["Ann", "Bob", "Cid", "Dan"]


def test_group_by_arbitrary_key():
    groups = group_by(STAFF, lambda e: e.dept)
    assert list(groups) == ["IT", "HR"]
    assert names(groups["IT"]) == ["Ann", "Cid"]
    assert group_by([], len) == {}
    assert group_by(["a", "bb", "c"], len) == {1: ["a", "c"], 2: ["bb"]}


def test_top_n():
    assert names(top_n(STAFF, 2)) == ["Cid", "Ann"]
    assert top_n(STAFF, 0) == []
    assert len(top_n(STAFF, 10)) == 4 and top_n([], 3) == []


def test_dept_totals():
    assert dept_totals(STAFF) == {"IT": 250, "HR": 120}
    assert dept_totals([]) == {}


def test_top_n_invalid_n():
    with pytest.raises(ValueError):
        top_n(STAFF, -1)
    with pytest.raises(TypeError):
        top_n(STAFF, "2")


def test_invalid_employee():
    with pytest.raises(ValueError):
        Employee("", "IT", 1)
    with pytest.raises(ValueError):
        Employee("A", "IT", -1)
    with pytest.raises(TypeError):
        Employee("A", "IT", "много")
