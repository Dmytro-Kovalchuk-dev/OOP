import pytest

from course import Course, Enrollment


def test_enroll_creates_enrollment_and_lists_students():
    course = Course("OOP", 2)
    enrollment = course.enroll("Ія")
    assert isinstance(enrollment, Enrollment)
    assert enrollment.student == "Ія" and course.students() == ("Ія",)


def test_duplicate_student_rejected():
    course = Course("OOP", 2)
    course.enroll("Ія")
    with pytest.raises(ValueError):
        course.enroll("Ія")
    assert course.students() == ("Ія",)


def test_overflow_rejected_at_the_boundary():
    course = Course("OOP", 1)
    course.enroll("Ія")
    with pytest.raises(ValueError):
        course.enroll("Іван")
    assert len(course.students()) == 1


def test_students_is_a_read_only_tuple():
    course = Course("OOP", 3)
    course.enroll("Ія")
    students = course.students()
    assert isinstance(students, tuple)
    with pytest.raises(TypeError):
        students[0] = "Хакер"
    assert course.students() == ("Ія",)


@pytest.mark.parametrize("capacity", [0, -1])
def test_invalid_capacity(capacity):
    with pytest.raises(ValueError):
        Course("OOP", capacity)


def test_invalid_student_and_capacity_type():
    with pytest.raises(ValueError):
        Course("OOP", 1).enroll(" ")
    with pytest.raises(TypeError):
        Course("OOP", "1")
