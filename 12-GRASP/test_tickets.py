import inspect

import pytest

import tickets
from tickets import Adult, Child, Group, Senior, total


def test_prices_by_type():
    assert total([Adult()], 100) == 100
    assert total([Child()], 100) == 50
    assert total([Senior()], 100) == 70


def test_mixed_and_empty_lists():
    assert total([Adult(), Child(), Senior()], 100) == 220
    assert total([], 100) == 0


def test_group_added_without_changing_total():
    assert total([Group(5)], 100) == 450
    assert total([Adult(), Group(2)], 100) == 280


def test_total_has_no_type_checks_or_branches():
    source = inspect.getsource(tickets.total)
    assert "isinstance" not in source and "type(" not in source
    assert " if " not in source and "elif" not in source


def test_invalid_input():
    with pytest.raises(ValueError):
        Group(0)
    with pytest.raises(ValueError):
        total([Adult()], -1)
    with pytest.raises(TypeError):
        Group(2.5)


def test_ticket_is_abstract():
    with pytest.raises(TypeError):
        tickets.Ticket()
