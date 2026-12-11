import pytest

from editor import DeleteCommand, InsertCommand, TextEditor
from history import Command, History, HistoryError


def test_execute_undo_redo_cycle():
    editor = TextEditor("Привіт")
    history = History(editor)
    history.execute(InsertCommand(6, ", світе"))
    assert editor.text == "Привіт, світе"
    history.undo()
    assert editor.text == "Привіт"
    history.redo()
    assert editor.text == "Привіт, світе"


def test_delete_undo_restores_removed_text():
    editor = TextEditor("абвгд")
    history = History(editor)
    history.execute(DeleteCommand(1, 3))
    assert editor.text == "ад"
    history.undo()
    assert editor.text == "абвгд"


def test_new_command_clears_redo():
    editor = TextEditor("")
    history = History(editor)
    history.execute(InsertCommand(0, "a"))
    history.undo()
    history.execute(InsertCommand(0, "b"))
    with pytest.raises(HistoryError):
        history.redo()
    assert editor.text == "b"


def test_empty_history_errors():
    history = History(TextEditor())
    with pytest.raises(HistoryError):
        history.undo()
    with pytest.raises(HistoryError):
        history.redo()


def test_failed_command_is_not_recorded():
    editor, history = TextEditor("ab"), History(TextEditor("ab"))
    with pytest.raises(ValueError):
        history.execute(InsertCommand(10, "x"))
    with pytest.raises(HistoryError):
        history.undo()
    assert editor.text == "ab"


def test_boundaries():
    editor = TextEditor("ab")
    editor.insert(0, "<")
    editor.insert(3, ">")
    assert editor.text == "<ab>"
    assert editor.delete(0, 0) == "" and editor.delete(0, 4) == "<ab>"
    with pytest.raises(ValueError):
        editor.delete(0, 1)


def test_new_command_without_changing_existing_code():
    class ReplaceCommand(Command):
        def __init__(self, pos, length, text):
            self._delete = DeleteCommand(pos, length)
            self._insert = InsertCommand(pos, text)

        def execute(self, receiver):
            self._delete.execute(receiver)
            self._insert.execute(receiver)

        def undo(self, receiver):
            self._insert.undo(receiver)
            self._delete.undo(receiver)

    editor = TextEditor("кіт спить")
    history = History(editor)
    history.execute(ReplaceCommand(0, 3, "пес"))
    assert editor.text == "пес спить"
    history.undo()
    assert editor.text == "кіт спить"
