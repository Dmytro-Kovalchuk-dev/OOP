import pytest

from transaction import Database, Transaction


def test_commit_on_success():
    db = Database({"a": 1})
    with Transaction(db) as same:
        same.data["b"] = 2
    assert db.data == {"a": 1, "b": 2}


def test_rollback_on_error_and_exception_propagates():
    db = Database({"a": 1})
    with pytest.raises(RuntimeError):
        with Transaction(db) as tx:
            tx.data["a"] = 100
            tx.data["new"] = 1
            del tx.data["a"]
            raise RuntimeError("збій")
    assert db.data == {"a": 1}


def test_rollback_restores_nested_values():
    db = Database({"list": [1, 2]})
    with pytest.raises(ValueError):
        with Transaction(db):
            db.data["list"].append(3)
            raise ValueError
    assert db.data == {"list": [1, 2]}


def test_rollback_keeps_the_same_dict_object():
    db = Database({"a": 1})
    data = db.data
    with pytest.raises(ValueError):
        with Transaction(db):
            data["a"] = 2
            raise ValueError
    assert db.data is data and data == {"a": 1}


def test_empty_database_and_empty_transaction():
    db = Database()
    with Transaction(db):
        pass
    assert db.data == {}


def test_earlier_commit_survives_later_failure():
    db = Database()
    with Transaction(db):
        db.data["x"] = 1
    with pytest.raises(ValueError):
        with Transaction(db):
            db.data["y"] = 2
            raise ValueError
    assert db.data == {"x": 1}


def test_requires_database():
    with pytest.raises(TypeError):
        Transaction({})


def test_database_copies_initial_data():
    source = {"a": 1}
    db = Database(source)
    source["a"] = 2
    assert db.data == {"a": 1}
