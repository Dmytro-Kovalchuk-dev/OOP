import pytest

from resources import Resource, opened


def test_resource_opens_and_closes():
    log = []
    with Resource("a", log) as res:
        assert res.is_open and log == ["open a"]
    assert not res.is_open and log == ["open a", "close a"]


def test_nested_resources_close_in_reverse_order():
    log = []
    with Resource("a", log), Resource("b", log):
        log.append("work")
    assert log == ["open a", "open b", "work", "close b", "close a"]


def test_resource_closed_on_error_and_error_propagates():
    log = []
    with pytest.raises(ValueError):
        with Resource("a", log):
            raise ValueError
    assert log == ["open a", "close a"]


def test_opened_generator_version_order():
    log = []
    with opened("a", log) as outer:
        with opened("b", log) as inner:
            assert (outer, inner) == ("a", "b")
    assert log == ["open a", "open b", "close b", "close a"]


def test_opened_closes_on_error():
    log = []
    with pytest.raises(KeyError):
        with opened("a", log):
            with opened("b", log):
                raise KeyError("x")
    assert log == ["open a", "open b", "close b", "close a"]


def test_inner_failure_on_enter_closes_only_opened():
    log = []
    with pytest.raises(ValueError):
        with opened("a", log):
            with opened("", log):
                pass
    assert log == ["open a", "close a"]


def test_invalid_name_rejected():
    with pytest.raises(ValueError):
        Resource("", [])
    with pytest.raises(TypeError):
        Resource(5, [])
