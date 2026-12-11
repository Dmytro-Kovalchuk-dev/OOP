import pytest

from student import Student


def test_average_and_best():
    s = Student("Іваненко", [80, 100, 60])
    assert s.average() == pytest.approx(80.0)
    assert s.best() == 100


def test_add_grade():
    s = Student("Іваненко")
    s.add_grade(75)
    assert s.grades == [75]


def test_has_debt_boundary_at_60():
    assert not Student("А", [60, 100]).has_debt()
    assert Student("А", [59, 100]).has_debt()


def test_no_grades_means_no_debt():
    assert not Student("А").has_debt()


def test_empty_student_average_and_best_raise():
    s = Student("А")
    with pytest.raises(ValueError):
        s.average()
    with pytest.raises(ValueError):
        s.best()


def test_students_are_independent():
    shared = [70]
    a, b = Student("А", shared), Student("Б", shared)
    a.add_grade(90)
    assert b.grades == [70]
    assert shared == [70]


@pytest.mark.parametrize("grade", [-1, 101])
def test_grade_out_of_range_rejected(grade):
    with pytest.raises(ValueError):
        Student("А").add_grade(grade)


def test_non_number_grade_rejected():
    with pytest.raises(TypeError):
        Student("А").add_grade("90")
