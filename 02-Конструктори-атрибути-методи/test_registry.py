import pytest

from registry import Registry


@pytest.fixture(autouse=True)
def clean_registry():
    Registry.clear()
    yield
    Registry.clear()


def test_all_lists_instances_in_creation_order():
    a, b = Registry("a"), Registry("b")
    assert Registry.all() == [a, b]


def test_find_returns_object_or_none():
    a = Registry("a")
    assert Registry.find("a") is a
    assert Registry.find("zzz") is None


def test_find_returns_first_of_duplicate_names():
    first, _ = Registry("x"), Registry("x")
    assert Registry.find("x") is first


def test_clear_empties_registry():
    Registry("a")
    Registry.clear()
    assert Registry.all() == []
    assert Registry.find("a") is None


def test_all_returns_copy():
    Registry("a")
    Registry.all().clear()
    assert len(Registry.all()) == 1


def test_empty_registry_boundary():
    assert Registry.all() == []
    assert Registry.find("a") is None


def test_each_instance_keeps_its_own_name():
    a, b = Registry("a"), Registry("b")
    a.name = "changed"
    assert b.name == "b"


def test_invalid_name_rejected_and_not_registered():
    with pytest.raises(ValueError):
        Registry("")
    with pytest.raises(TypeError):
        Registry(None)
    assert Registry.all() == []
