import pytest

from tasks import Priority, Status, Task, by_status, next_task


def test_advance_goes_through_all_statuses():
    task = Task("A")
    assert task.status is Status.TODO
    assert task.advance() is Status.DOING
    assert task.advance() is Status.DONE


def test_advance_of_finished_task_fails():
    task = Task("A", status=Status.DONE)
    with pytest.raises(ValueError):
        task.advance()
    assert task.status is Status.DONE


def test_by_status():
    tasks = [Task("a"), Task("b", status=Status.DONE), Task("c")]
    assert [t.title for t in by_status(tasks, Status.TODO)] == ["a", "c"]
    assert by_status(tasks, "done")[0].title == "b"
    assert by_status([], Status.TODO) == []


def test_next_task_picks_highest_open_priority():
    tasks = [Task("a", Priority.LOW), Task("b", Priority.HIGH),
             Task("c", Priority.HIGH, Status.DONE)]
    assert next_task(tasks).title == "b"
    tasks[1].advance()
    assert next_task(tasks).title == "b"


def test_next_task_ties_and_empty_cases():
    tasks = [Task("a", Priority.HIGH), Task("b", Priority.HIGH)]
    assert next_task(tasks).title == "a"
    assert next_task([]) is None
    assert next_task([Task("x", status=Status.DONE)]) is None


def test_priority_is_an_int_enum():
    assert Priority.HIGH > Priority.LOW and Priority.HIGH == 3
    assert sorted([Priority.HIGH, Priority.LOW]) == [Priority.LOW,
                                                     Priority.HIGH]


def test_values_are_coerced_to_enums():
    task = Task("a", 3, "doing")
    assert task.priority is Priority.HIGH and task.status is Status.DOING


@pytest.mark.parametrize("priority, status", [(7, "todo"), (1, "x")])
def test_invalid_enum_values_rejected(priority, status):
    with pytest.raises(ValueError):
        Task("a", priority, status)


def test_empty_title_rejected():
    with pytest.raises(ValueError):
        Task(" ")
