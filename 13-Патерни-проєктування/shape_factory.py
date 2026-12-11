"""Задача 13.2 (частина 2): патерн Factory з реєстром."""
from shapes import Circle, Rect, Shape, Square


class ShapeFactory:
    """Factory: створює фігури за назвою виду з реєстру.

    Новий вид додається через register() без зміни самої фабрики.
    """

    def __init__(self):
        """Створити фабрику з видами circle, rect, square."""
        self._creators = {}
        self.register("circle", Circle)
        self.register("rect", Rect)
        self.register("square", Square)

    def register(self, kind, creator):
        """Додати вид; creator — викликаний об'єкт, що повертає Shape."""
        if not callable(creator):
            raise TypeError("creator має бути викликаним")
        if kind in self._creators:
            raise ValueError(f"вид {kind!r} уже зареєстровано")
        self._creators[kind] = creator

    def create(self, kind, *args):
        """Створити фігуру; невідомий вид — ValueError."""
        if kind not in self._creators:
            raise ValueError(f"невідомий вид фігури: {kind!r}")
        shape = self._creators[kind](*args)
        if not isinstance(shape, Shape):
            raise TypeError("creator мав повернути Shape")
        return shape
