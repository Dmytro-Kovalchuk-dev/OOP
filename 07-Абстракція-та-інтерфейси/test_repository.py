import pytest

from repository import InMemoryRepository, Repository
from student import Student


def test_repository_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Repository()


def test_incomplete_repository_cannot_be_instantiated():
    class Partial(Repository):
        def add(self, entity):
            pass

    with pytest.raises(TypeError):
        Partial()


def test_add_and_get():
    repo = InMemoryRepository()
    ivan = Student(1, "Іваненко")
    repo.add(ivan)
    assert repo.get(1) is ivan


def test_all_keeps_adding_order_and_returns_a_copy():
    repo = InMemoryRepository()
    second, first = Student(2, "Б"), Student(1, "А")
    repo.add(second)
    repo.add(first)
    result = repo.all()
    assert result == [second, first]
    result.clear()
    assert len(repo.all()) == 2


def test_empty_repository_boundary():
    repo = InMemoryRepository()
    assert repo.all() == []
    with pytest.raises(KeyError):
        repo.get(1)


def test_duplicate_id_rejected_even_with_another_name():
    repo = InMemoryRepository()
    repo.add(Student(1, "Іваненко"))
    with pytest.raises(ValueError):
        repo.add(Student(1, "Петренко"))
    assert len(repo.all()) == 1
    assert repo.get(1).name == "Іваненко"


def test_remove_returns_entity_and_frees_the_id():
    repo = InMemoryRepository()
    ivan = Student(1, "Іваненко")
    repo.add(ivan)
    assert repo.remove(1) is ivan
    assert repo.all() == []
    repo.add(Student(1, "Новий"))
    assert repo.get(1).name == "Новий"


def test_remove_missing_id_raises_key_error():
    with pytest.raises(KeyError):
        InMemoryRepository().remove(5)


def test_only_students_can_be_added():
    for bad in ("студент", 1, None, {"id": 1}):
        with pytest.raises(TypeError):
            InMemoryRepository().add(bad)


def test_isinstance_and_independence():
    a, b = InMemoryRepository(), InMemoryRepository()
    a.add(Student(1, "А"))
    assert isinstance(a, Repository)
    assert b.all() == []


@pytest.mark.parametrize("args", [(0, "А"), (-1, "А"), (1, ""), (1, "  ")])
def test_invalid_student_rejected(args):
    with pytest.raises(ValueError):
        Student(*args)


@pytest.mark.parametrize("args", [("1", "А"), (1.5, "А"), (1, None)])
def test_wrong_student_types_rejected(args):
    with pytest.raises(TypeError):
        Student(*args)


def test_student_repr():
    assert repr(Student(1, " Іван ")) == "Student(1, 'Іван')"
