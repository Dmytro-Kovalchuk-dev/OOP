import pytest

from team import Employee, Team


def test_add_member_updates_both_sides():
    team, ann = Team("Dev"), Employee("Ann", 100)
    team.add_member(ann)
    assert team.members == (ann,) and ann.teams == (team,)


def test_employee_can_be_in_several_teams():
    dev, qa, ann = Team("Dev"), Team("QA"), Employee("Ann", 100)
    dev.add_member(ann)
    qa.add_member(ann)
    assert set(ann.teams) == {dev, qa}


def test_remove_member_updates_both_sides():
    dev, qa, ann = Team("Dev"), Team("QA"), Employee("Ann", 100)
    dev.add_member(ann)
    qa.add_member(ann)
    dev.remove_member(ann)
    assert dev.members == () and ann.teams == (qa,)


def test_total_salary():
    team = Team("Dev")
    assert team.total_salary() == 0
    team.add_member(Employee("Ann", 100))
    team.add_member(Employee("Bob", 50.5))
    assert team.total_salary() == 150.5


def test_same_employee_counts_in_each_team():
    dev, qa, ann = Team("Dev"), Team("QA"), Employee("Ann", 100)
    dev.add_member(ann)
    qa.add_member(ann)
    assert dev.total_salary() == qa.total_salary() == 100


def test_duplicate_and_missing_members_rejected():
    team, ann = Team("Dev"), Employee("Ann", 100)
    with pytest.raises(ValueError):
        team.remove_member(ann)
    team.add_member(ann)
    with pytest.raises(ValueError):
        team.add_member(ann)
    assert ann.teams == (team,)


def test_invalid_data_rejected():
    with pytest.raises(TypeError):
        Team("Dev").add_member("Ann")
    with pytest.raises(ValueError):
        Employee("Ann", -1)
    with pytest.raises(ValueError):
        Team(" ")


def test_returned_collections_are_read_only():
    team, ann = Team("Dev"), Employee("Ann", 100)
    team.add_member(ann)
    assert isinstance(team.members, tuple) and isinstance(ann.teams, tuple)
    with pytest.raises(AttributeError):
        team.members = ()
