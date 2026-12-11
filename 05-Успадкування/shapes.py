"""Задача 5.4: ієрархія Shape → Rectangle → Square."""
from validators import require_positive, require_text


class Shape:
    """Геометрична фігура з назвою; area() визначають нащадки."""

    def __init__(self, name):
        """Створити фігуру з непорожньою назвою."""
        self._name = require_text(name, "name").strip()

    @property
    def name(self):
        """Назва фігури."""
        return self._name

    def area(self):
        """Площа; у загальній фігурі не визначена."""
        raise NotImplementedError("area() має реалізувати нащадок")

    def describe(self):
        """Назва та площа з двома знаками після коми."""
        return f"{self._name}: площа {self.area():.2f}"


class Rectangle(Shape):
    """Прямокутник; сторони лише для читання, щоб квадрат лишався квадратом."""

    def __init__(self, width, height, name="прямокутник"):
        """Створити прямокутник із додатними сторонами."""
        super().__init__(name)
        self._width = require_positive(width, "width")
        self._height = require_positive(height, "height")

    @property
    def width(self):
        """Ширина."""
        return self._width

    @property
    def height(self):
        """Висота."""
        return self._height

    def area(self):
        """Площа прямокутника."""
        return self._width * self._height


class Square(Rectangle):
    """Квадрат — прямокутник з однаковими сторонами."""

    def __init__(self, side):
        """Створити квадрат: конструктор Rectangle отримує side двічі."""
        super().__init__(side, side, "квадрат")

    @property
    def side(self):
        """Сторона квадрата."""
        return self._width

    def describe(self):
        """Базовий опис плюс сторона."""
        return f"{super().describe()}, сторона {self.side}"


if __name__ == "__main__":
    for shape in (Rectangle(2, 3), Square(4)):
        print(shape.describe(), isinstance(shape, Rectangle))
    print([cls.__name__ for cls in Square.mro()])
