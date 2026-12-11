"""Задача 10.8: Status, Priority, Task і функції над списком завдань."""
from dataclasses import dataclass
from enum import Enum, IntEnum

from validators import require_text


class Status(Enum):
    """Стан завдання."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Пріоритет: чим більше число, тим важливіше."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3


NEXT_STATUS = {Status.TODO: Status.DOING, Status.DOING: Status.DONE}


@dataclass
class Task:
    """Завдання. priority і status приводяться до відповідних Enum."""

    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO

    def __post_init__(self):
        require_text(self.title, "title")
        self.priority = Priority(self.priority)
        self.status = Status(self.status)

    def advance(self):
        """Перевести на наступний статус; для done — ValueError."""
        if self.status not in NEXT_STATUS:
            raise ValueError("завдання вже завершене")
        self.status = NEXT_STATUS[self.status]
        return self.status


def by_status(tasks, status):
    """Список завдань із вказаним статусом (порядок збережено)."""
    status = Status(status)
    return [task for task in tasks if task.status is status]


def next_task(tasks):
    """Незавершене завдання з найвищим пріоритетом або None.

    При однакових пріоритетах береться те, що стоїть раніше.
    """
    open_tasks = (t for t in tasks if t.status is not Status.DONE)
    return max(open_tasks, key=lambda task: task.priority, default=None)
