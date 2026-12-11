"""Задача 6.9 (частина 1): елементи документа."""
from validators import require_in_range, require_int, require_text

LEVELS = (1, 6)


class Element:
    """Елемент документа; accept() викликає метод потрібного формату."""

    def accept(self, document):
        """Відтворити елемент у форматі document; реалізує нащадок."""
        raise NotImplementedError("accept() має реалізувати нащадок")


class Heading(Element):
    """Заголовок рівня 1..6."""

    def __init__(self, text, level=1):
        """Створити заголовок."""
        self.text = require_text(text, "text").strip()
        self.level = require_in_range(require_int(level, "level"),
                                      LEVELS, "level")

    def accept(self, document):
        """Передати заголовок документу."""
        return document.heading(self)


class Paragraph(Element):
    """Абзац тексту."""

    def __init__(self, text):
        """Створити абзац."""
        self.text = require_text(text, "text").strip()

    def accept(self, document):
        """Передати абзац документу."""
        return document.paragraph(self)


class BulletList(Element):
    """Маркований список (хоча б один пункт)."""

    def __init__(self, items):
        """Створити список із непорожніх пунктів."""
        self.items = tuple(require_text(i, "item").strip() for i in items)
        if not self.items:
            raise ValueError("список має містити хоча б один пункт")

    def accept(self, document):
        """Передати список документу."""
        return document.bullet_list(self)
