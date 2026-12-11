from dataclasses import asdict, replace

import pytest

from data_classes import Point, Student


def test_point_eq_and_repr_are_generated():
    assert Point(1, 2) == Point(1, 2) and Point(1, 2) != Point(2, 1)
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"


def test_points_sort_by_x_then_y():
    points = [Point(2, 1), Point(1, 5), Point(1, 2)]
    assert sorted(points) == [Point(1, 2), Point(1, 5), Point(2, 1)]
    assert Point(0, 9) < Point(1, 0) and max(points) == Point(2, 1)


def test_points_are_not_comparable_with_tuples():
    with pytest.raises(TypeError):
        Point(1, 2) < (1, 3)


def test_asdict_and_replace():
    student = Student("Ія", grades=[5, 4])
    assert asdict(student) == {"name": "Ія", "group": "КН-21",
                               "grades": [5, 4]}
    moved = replace(student, group="КН-22")
    assert moved.group == "КН-22" and student.group == "КН-21"
    assert asdict(replace(Point(1, 2), y=9)) == {"x": 1, "y": 9}


def test_student_defaults_and_independent_grade_lists():
    first, second = Student("А"), Student("Б")
    first.grades.append(5)
    assert second.grades == [] and first.group == "КН-21"


def test_student_average():
    assert Student("А", grades=[5, 4]).average() == 4.5
    assert Student("А").average() == 0.0


@pytest.mark.parametrize("name", ["", "  "])
def test_invalid_student_name(name):
    with pytest.raises(ValueError):
        Student(name)


@pytest.mark.parametrize("x", ["1", None, True, float("nan")])
def test_invalid_point_rejected(x):
    with pytest.raises((TypeError, ValueError)):
        Point(x, 0)
