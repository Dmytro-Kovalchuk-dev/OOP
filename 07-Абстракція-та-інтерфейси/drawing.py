"""Задача 7.5: структурна типізація через typing.Protocol."""
from typing import Protocol, runtime_checkable

from validators import require_positive, require_text


@runtime_checkable
class Drawable(Protocol):
    """Протокол: усе, що вміє draw() і повертає рядок.

    Класи не наслідують протокол — досить мати метод draw().
    """

    def draw(self):
        """Намалювати об'єкт і повернути результат як рядок."""


class Circle:
    """Коло; не наслідує Drawable, але відповідає протоколу."""

    def __init__(self, radius):
        """Створити коло з додатним радіусом."""
        self.radius = require_positive(radius, "radius")

    def draw(self):
        """Малюнок кола."""
        return f"(коло r={self.radius})"


class Label:
    """Напис; не наслідує Drawable, але відповідає протоколу."""

    def __init__(self, text):
        """Створити напис із непорожнім текстом."""
        self.text = require_text(text, "text").strip()

    def draw(self):
        """Малюнок напису."""
        return f"[{self.text}]"


def render_all(items):
    """Малює лише об'єкти, що відповідають Drawable; решта пропускаються."""
    return [item.draw() for item in items if isinstance(item, Drawable)]


if __name__ == "__main__":
    scene = [Circle(2), "рядок", Label("Привіт"), 42, Circle(0.5)]
    print(render_all(scene))  # ['(коло r=2)', '[Привіт]', '(коло r=0.5)']
    print(isinstance(Circle(1), Drawable), issubclass(Label, Drawable))
