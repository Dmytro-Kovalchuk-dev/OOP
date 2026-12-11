"""Задача 6.9 (частина 2): документ в різних форматах."""
from html import escape

UNDERLINES = {1: "=", 2: "-"}
DEEP_UNDERLINE = "~"


class Document:
    """Документ: render() відтворює елементи у форматі нащадка."""

    separator = "\n\n"

    def render(self, elements):
        """Зібрати текст усіх елементів; чужий об'єкт — TypeError."""
        parts = []
        for element in elements:
            accept = getattr(element, "accept", None)
            if not callable(accept):
                raise TypeError("елемент документа має мати метод accept()")
            parts.append(accept(self))
        return self.separator.join(parts)

    def heading(self, element):
        """Заголовок; реалізує нащадок."""
        raise NotImplementedError("heading() має реалізувати нащадок")

    def paragraph(self, element):
        """Абзац; реалізує нащадок."""
        raise NotImplementedError("paragraph() має реалізувати нащадок")

    def bullet_list(self, element):
        """Список; реалізує нащадок."""
        raise NotImplementedError("bullet_list() має реалізувати нащадок")


class PlainText(Document):
    """Простий текст: заголовки підкреслюються, пункти з «•»."""

    def heading(self, element):
        """Заголовок із підкресленням."""
        mark = UNDERLINES.get(element.level, DEEP_UNDERLINE)
        return f"{element.text}\n{mark * len(element.text)}"

    def paragraph(self, element):
        """Абзац як є."""
        return element.text

    def bullet_list(self, element):
        """Пункти з «•»."""
        return "\n".join(f"• {item}" for item in element.items)


class Markdown(Document):
    """Markdown: «#», абзаци та пункти з «-»."""

    def heading(self, element):
        """Заголовок із «#» за рівнем."""
        return f"{'#' * element.level} {element.text}"

    def paragraph(self, element):
        """Абзац як є."""
        return element.text

    def bullet_list(self, element):
        """Пункти з «-»."""
        return "\n".join(f"- {item}" for item in element.items)


class Html(Document):
    """HTML: теги h1..h6, p, ul/li; спецсимволи екрануються."""

    separator = "\n"

    def heading(self, element):
        """Тег h1..h6."""
        return f"<h{element.level}>{escape(element.text)}</h{element.level}>"

    def paragraph(self, element):
        """Тег p."""
        return f"<p>{escape(element.text)}</p>"

    def bullet_list(self, element):
        """Теги ul/li."""
        items = "".join(f"<li>{escape(i)}</li>" for i in element.items)
        return f"<ul>{items}</ul>"


if __name__ == "__main__":
    from elements import BulletList, Heading, Paragraph

    page = [Heading("Звіт"), Paragraph("Усе <добре>."), BulletList(["а", "б"])]
    for document in (PlainText(), Markdown(), Html()):
        print(document.render(page), end="\n---\n")
