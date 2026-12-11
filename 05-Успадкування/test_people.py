import pytest

from people import Person, Student, Teacher, students_only


def test_info_extends_base_info():
    assert Person("Шевченко", 40).info() == "Шевченко, 40 р."
    assert Student("Коваль", 19, "КН-21").info() == (
        "Коваль, 19 р., група КН-21")
    assert Teacher("Мельник", 50, "ПЗ").info() == (
        "Мельник, 50 р., кафедра ПЗ")


def test_students_only_keeps_order():
    a = Student("А", 18, "1")
    b = Student("Б", 19, "2")
    crowd = [Person("П", 30), a, Teacher("Т", 40, "К"), b]
    assert students_only(crowd) == [a, b]


def test_students_only_boundaries():
    assert students_only([]) == []
    assert students_only([Person("П", 30), Teacher("Т", 40, "К")]) == []


def test_students_only_skips_foreign_objects():
    s = Student("А", 18, "1")
    assert students_only([1, "рядок", None, s]) == [s]


def test_isinstance_checks():
    student, teacher = Student("А", 18, "1"), Teacher("Т", 40, "К")
    assert isinstance(student, Student) and isinstance(student, Person)
    assert not isinstance(student, Teacher)
    assert not isinstance(teacher, Student)
    assert not isinstance(Person("П", 30), Student)


def test_parent_constructor_sets_last_name_and_age():
    for person in (Student(" Коваль ", 19, "1"), Teacher(" Коваль ", 19, "К")):
        assert (person.last_name, person.age) == ("Коваль", 19)


@pytest.mark.parametrize("age", [0, 150])
def test_age_boundaries_allowed(age):
    assert Person("П", age).age == age


@pytest.mark.parametrize("factory", [
    lambda: Person("П", -1), lambda: Student("П", 151, "1"),
    lambda: Student("П", 20, ""), lambda: Teacher("П", 40, "  "),
    lambda: Person("", 20),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


@pytest.mark.parametrize("factory", [
    lambda: Person("П", "20"), lambda: Person("П", 20.5),
    lambda: Student(None, 20, "1"), lambda: Teacher("П", 40, 5),
])
def test_wrong_types_rejected(factory):
    with pytest.raises(TypeError):
        factory()
