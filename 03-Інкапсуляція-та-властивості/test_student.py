import pytest

from student import Student


def test_basic_fields():
    s = Student(7, "Іваненко", [90, 75])
    assert (s.id, s.name, s.grades) == (7, "Іваненко", (90, 75))


def test_id_is_read_only():
    s = Student(7, "Іваненко")
    with pytest.raises(AttributeError):
        s.id = 8
    assert s.id == 7


def test_grades_is_read_only_tuple():
    s = Student(1, "А", [80])
    assert isinstance(s.grades, tuple)
    with pytest.raises(AttributeError):
        s.grades = (100,)
    with pytest.raises(TypeError):
        s.grades[0] = 100
    assert s.grades == (80,)


def test_add_grade_is_the_way_to_add():
    s = Student(1, "А")
    s.add_grade(60)
    s.add_grade(100)
    assert s.grades == (60, 100)
    assert not hasattr(s.grades, "append")


def test_grade_boundaries_allowed():
    s = Student(1, "А", [0, 100])
    assert s.grades == (0, 100)


@pytest.mark.parametrize("grade", [-1, 101])
def test_grade_out_of_range_rejected(grade):
    s = Student(1, "А")
    with pytest.raises(ValueError):
        s.add_grade(grade)
    assert s.grades == ()


def test_wrong_grade_type_rejected():
    with pytest.raises(TypeError):
        Student(1, "А").add_grade("90")


def test_name_is_stripped_and_validated():
    s = Student(1, "  Іван ")
    assert s.name == "Іван"
    with pytest.raises(ValueError):
        s.name = ""
    assert s.name == "Іван"


@pytest.mark.parametrize("student_id", [0, -3])
def test_non_positive_id_rejected(student_id):
    with pytest.raises(ValueError):
        Student(student_id, "А")


def test_non_integer_id_rejected():
    with pytest.raises(TypeError):
        Student("1", "А")


def test_initial_list_is_copied():
    source = [70]
    s = Student(1, "А", source)
    source.append(100)
    assert s.grades == (70,)


def test_students_are_independent():
    a, b = Student(1, "А"), Student(2, "Б")
    a.add_grade(90)
    assert b.grades == ()
