"""Задача 4.4: матриця чисел."""
from validators import is_number, require_number


def _normalize(rows):
    """Перевірити таблицю чисел і повернути кортеж кортежів."""
    if not isinstance(rows, (list, tuple)):
        raise TypeError("rows має бути списком рядків")
    table = tuple(tuple(row) for row in rows)
    width = len(table[0]) if table else 0
    if width == 0 or any(len(row) != width for row in table):
        raise ValueError("потрібні непорожні рядки однакової довжини")
    for row in table:
        for value in row:
            require_number(value, "елемент матриці")
    return table


class Matrix:
    """Незмінна матриця; оператори повертають нові матриці.

    Доступ до елемента: m[i, j]; m[i] повертає рядок-кортеж,
    тож працює й m[i][j].
    """

    def __init__(self, rows):
        """Створити матрицю зі списку рядків (прямокутна, не порожня)."""
        self._rows = _normalize(rows)

    @property
    def shape(self):
        """Розміри (рядків, стовпців)."""
        return len(self._rows), len(self._rows[0])

    def __getitem__(self, key):
        """m[i, j] — елемент, m[i] — рядок."""
        if isinstance(key, tuple):
            if len(key) != 2:
                raise TypeError("потрібно два індекси: m[i, j]")
            return self._rows[key[0]][key[1]]
        return self._rows[key]

    def __add__(self, other):
        """Сума матриць однакового розміру."""
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("розміри матриць не збігаються")
        pairs = zip(self._rows, other._rows)
        return Matrix([[a + b for a, b in zip(r1, r2)] for r1, r2 in pairs])

    def __mul__(self, other):
        """Множення на число або на матрицю."""
        if is_number(other):
            return Matrix([[v * other for v in row] for row in self._rows])
        if isinstance(other, Matrix):
            return self._matmul(other)
        return NotImplemented

    def __rmul__(self, k):
        """Множення числа на матрицю: k * m."""
        if not is_number(k):
            return NotImplemented
        return self * k

    def _matmul(self, other):
        """Добуток матриць; потрібно, щоб стовпців = рядків другої."""
        if self.shape[1] != other.shape[0]:
            raise ValueError("кількість стовпців ≠ кількості рядків")
        columns = list(zip(*other._rows))
        return Matrix([[sum(a * b for a, b in zip(row, col))
                        for col in columns] for row in self._rows])

    def __eq__(self, other):
        """Рівність за елементами."""
        if not isinstance(other, Matrix):
            return NotImplemented
        return self._rows == other._rows

    def __hash__(self):
        """Хеш узгоджений з рівністю (матриця незмінна)."""
        return hash(self._rows)

    def __str__(self):
        """Рядки через новий рядок, елементи через пробіл."""
        return "\n".join(" ".join(map(str, row)) for row in self._rows)

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Matrix({[list(row) for row in self._rows]!r})"


if __name__ == "__main__":
    a, b = Matrix([[1, 2], [3, 4]]), Matrix([[5, 6], [7, 8]])
    print(a + b, a * b, 2 * a, sep="\n--\n")
    print(a[1, 0], a[0][1], a == Matrix([[1, 2], [3, 4]]), a.shape)
