"""Задача 2.6: квитки з унікальними зростаючими id."""


class Ticket:
    """Квиток; кожен новий об'єкт отримує id = 1, 2, 3, ...

    Лічильник створених квитків зберігається в атрибуті класу.
    """

    _created = 0

    def __init__(self):
        """Створити квиток і видати йому наступний id."""
        Ticket._created += 1
        self.id = Ticket._created

    @classmethod
    def created(cls):
        """Скільки квитків створено."""
        return cls._created


if __name__ == "__main__":
    a, b, c = Ticket(), Ticket(), Ticket()
    print(a.id, b.id, c.id)  # 1 2 3
    print("Створено квитків:", Ticket.created())  # 3
