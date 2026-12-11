import pytest

from todo import TodoList
from todo_controller import TodoController, run_ui


def test_model_has_no_ui_knowledge():
    todo = TodoList()
    assert todo.add("молоко") == 1
    todo.done(1)
    assert todo.entries() == (("молоко", True),)


def test_controller_commands():
    controller = TodoController()
    assert controller.handle("add купити хліб") == "Додано №1: купити хліб"
    assert controller.handle("add кава") == "Додано №2: кава"
    assert controller.handle("done 1") == "Виконано №1"
    assert controller.handle("list") == "1. [x] купити хліб\n2. [ ] кава"


def test_controller_errors_become_text():
    controller = TodoController()
    assert controller.handle("list") == "Список порожній"
    assert controller.handle("done 5").startswith("Помилка:")
    assert controller.handle("done x") == "Помилка: N має бути числом"
    assert controller.handle("add").startswith("Помилка:")
    assert controller.handle("jump") == "Невідома команда: jump"
    assert controller.handle("") == "Невідома команда: (порожня)"


def test_ui_only_forwards_lines():
    output = []
    run_ui(TodoController(), ["add а", "list", "bad"], output.append)
    assert output == ["Додано №1: а", "1. [ ] а", "Невідома команда: bad"]


def test_ui_with_no_lines_prints_nothing():
    output = []
    run_ui(TodoController(), [], output.append)
    assert output == []


def test_controller_uses_given_model_and_checks_type():
    todo = TodoList()
    TodoController(todo).handle("add х")
    assert todo.entries() == (("х", False),)
    with pytest.raises(TypeError):
        TodoController().handle(None)
