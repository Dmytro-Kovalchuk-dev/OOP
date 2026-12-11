import pytest

from counting_storage import CountingStorage
from storage import MemoryStorage, Storage, backup


def test_storage_interface_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Storage()


def test_incomplete_storage_cannot_be_instantiated():
    class Partial(Storage):
        def save(self, key, value):
            pass

    with pytest.raises(TypeError):
        Partial()


def test_save_load_and_overwrite():
    s = MemoryStorage()
    s.save("a", 1)
    assert s.load("a") == 1
    s.save("a", [1, 2])
    assert s.load("a") == [1, 2]


def test_load_and_delete_of_missing_key_raise_key_error():
    s = MemoryStorage()
    with pytest.raises(KeyError):
        s.load("немає")
    with pytest.raises(KeyError):
        s.delete("немає")


def test_delete_removes_key():
    s = MemoryStorage()
    s.save("a", 1)
    s.delete("a")
    assert s.keys() == []
    with pytest.raises(KeyError):
        s.load("a")


def test_keys_keeps_order_and_returns_a_copy():
    s = MemoryStorage()
    for key in ("b", "a", "c"):
        s.save(key, 0)
    keys = s.keys()
    assert keys == ["b", "a", "c"]
    keys.clear()
    assert len(s.keys()) == 3


def test_invalid_keys_rejected():
    with pytest.raises(ValueError):
        MemoryStorage().save("", 1)
    with pytest.raises(TypeError):
        MemoryStorage().save(5, 1)


def test_storages_are_independent():
    a, b = MemoryStorage(), MemoryStorage()
    a.save("x", 1)
    assert b.keys() == []


def test_backup_copies_everything_and_keeps_source():
    src, dst = MemoryStorage(), MemoryStorage()
    src.save("a", 1)
    src.save("b", 2)
    dst.save("a", 999)
    assert backup(src, dst) == 2
    assert (dst.load("a"), dst.load("b")) == (1, 2)
    assert src.keys() == ["a", "b"]


def test_backup_of_empty_storage():
    dst = MemoryStorage()
    assert backup(MemoryStorage(), dst) == 0
    assert dst.keys() == []


def test_backup_works_with_any_implementation():
    src = CountingStorage(MemoryStorage())
    src.save("a", 1)
    dst = CountingStorage(MemoryStorage())
    assert backup(src, dst) == 1
    assert dst.load("a") == 1


def test_backup_checks_argument_types():
    with pytest.raises(TypeError):
        backup({}, MemoryStorage())
    with pytest.raises(TypeError):
        backup(MemoryStorage(), None)
