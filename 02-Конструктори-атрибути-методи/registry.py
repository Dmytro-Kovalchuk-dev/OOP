"""Задача 2.10: реєстр усіх створених екземплярів."""
from validators import require_text


class Registry:
    """Об'єкт з ім'ям; усі екземпляри зберігаються в списку класу.

    Реєстр тримає посилання на об'єкти, тому Registry.clear()
    потрібно викликати, коли вони більше не потрібні.
    """

    _instances = []

    def __init__(self, name):
        """Створити об'єкт і додати його до реєстру."""
        self.name = require_text(name, "name")
        Registry._instances.append(self)

    @classmethod
    def all(cls):
        """Копія списку всіх екземплярів у порядку створення."""
        return list(cls._instances)

    @classmethod
    def find(cls, name):
        """Перший екземпляр із таким ім'ям або None."""
        return next((r for r in cls._instances if r.name == name), None)

    @classmethod
    def clear(cls):
        """Очистити реєстр."""
        cls._instances.clear()


if __name__ == "__main__":
    a, b, c = Registry("alpha"), Registry("beta"), Registry("gamma")
    print([r.name for r in Registry.all()])  # ['alpha', 'beta', 'gamma']
    print(Registry.find("beta") is b, Registry.find("zeta"))  # True None
    Registry.clear()
    print(len(Registry.all()), c.name)  # 0 gamma
