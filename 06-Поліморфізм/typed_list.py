"""Задача 6.8 (частина 2): список із контролем типу елементів."""


class TypedList:
    """Список, що приймає лише елементи заданого типу (isinstance).

    Підкласи заданого типу теж дозволені (наприклад, bool для int).
    """

    def __init__(self, item_type, items=None):
        """Створити список для item_type; початкові елементи перевіряються."""
        if not isinstance(item_type, type):
            raise TypeError("item_type має бути класом")
        self._item_type = item_type
        self._items = []
        self.extend(items or [])

    @property
    def item_type(self):
        """Дозволений тип елементів."""
        return self._item_type

    def _check(self, item):
        """Кинути TypeError, якщо item не відповідає типу списку."""
        if not isinstance(item, self._item_type):
            raise TypeError(f"очікується {self._item_type.__name__}, "
                            f"отримано {type(item).__name__}")

    def append(self, item):
        """Додати елемент потрібного типу."""
        self._check(item)
        self._items.append(item)

    def extend(self, items):
        """Додати всі елементи або жодного, якщо хоч один невідповідний."""
        checked = list(items)
        for item in checked:
            self._check(item)
        self._items.extend(checked)

    def __getitem__(self, index):
        """Елемент за індексом (зріз повертає звичайний список)."""
        return self._items[index]

    def __len__(self):
        """Кількість елементів."""
        return len(self._items)

    def __iter__(self):
        """Обхід елементів."""
        return iter(self._items)

    def __repr__(self):
        """Вигляд TypedList(int, [1, 2])."""
        return f"TypedList({self._item_type.__name__}, {self._items!r})"


if __name__ == "__main__":
    numbers = TypedList(int, [1, 2])
    numbers.append(3)
    try:
        numbers.append("4")
    except TypeError as error:
        print("Помилка:", error)  # Помилка: очікується int, отримано str
    print(numbers, len(numbers), numbers[0])  # TypedList(int, [1, 2, 3]) 3 1
