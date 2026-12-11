"""Задача 6.3: duck typing — класи без спільного предка."""
from validators import require_text


class Duck:
    """Качка; крякає."""

    def quote(self):
        """Цитата качки."""
        return "Кря-кря!"


class Robot:
    """Робот із моделлю; говорить по-роботськи."""

    def __init__(self, model):
        """Створити робота з непорожньою моделлю."""
        self.model = require_text(model, "model").strip()

    def quote(self):
        """Цитата робота."""
        return f"{self.model}: БІП-БУП"


class Person:
    """Людина з улюбленою фразою."""

    def __init__(self, name, phrase):
        """Створити людину; ім'я та фраза непорожні."""
        self.name = require_text(name, "name").strip()
        self.phrase = require_text(phrase, "phrase").strip()

    def quote(self):
        """Цитата людини."""
        return f"{self.name}: «{self.phrase}»"


def chorus(objs):
    """Цитати всіх об'єктів, що мають метод quote(); решта пропускаються."""
    quotes = []
    for obj in objs:
        quote = getattr(obj, "quote", None)
        if callable(quote):
            quotes.append(quote())
    return quotes


if __name__ == "__main__":
    class Stone:
        """Камінь мовчить: quote() немає."""

    crowd = [Duck(), Robot("R2"), Stone(), Person("Іван", "Привіт")]
    print(chorus(crowd))  # ['Кря-кря!', 'R2: БІП-БУП', 'Іван: «Привіт»']
