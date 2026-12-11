"""Задача 6.5: форматувальники тексту та конвеєр."""
import re

from validators import require_text

MASK = "*"


class TextFormatter:
    """Форматувальник: format() перевіряє рядок, _apply() — робота нащадка."""

    def format(self, s):
        """Відформатувати рядок s (не-рядок — TypeError)."""
        if not isinstance(s, str):
            raise TypeError("s має бути рядком")
        return self._apply(s)

    def _apply(self, s):
        """Перетворити рядок; реалізує нащадок."""
        raise NotImplementedError("_apply() має реалізувати нащадок")


class UpperFormatter(TextFormatter):
    """Усі літери великі."""

    def _apply(self, s):
        """Верхній регістр."""
        return s.upper()


class ReverseFormatter(TextFormatter):
    """Символи в зворотному порядку."""

    def _apply(self, s):
        """Рядок навпаки."""
        return s[::-1]


class TrimFormatter(TextFormatter):
    """Прибирає пробіли по краях."""

    def _apply(self, s):
        """Рядок без крайніх пробілів."""
        return s.strip()


class CensorFormatter(TextFormatter):
    """Замінює заборонені слова зірочками (без урахування регістру)."""

    def __init__(self, words):
        """Створити цензора зі списком непорожніх слів."""
        checked = [require_text(w, "word").strip() for w in words]
        options = "|".join(re.escape(word) for word in checked)
        self._pattern = re.compile(rf"\b(?:{options})\b", re.IGNORECASE)
        self._has_words = bool(checked)

    def _apply(self, s):
        """Рядок із замаскованими забороненими словами."""
        if not self._has_words:
            return s
        return self._pattern.sub(lambda m: MASK * len(m.group()), s)


class Pipeline(TextFormatter):
    """Конвеєр форматувальників; сам теж є форматувальником."""

    def __init__(self, formatters):
        """Створити конвеєр зі списку форматувальників."""
        self._formatters = list(formatters)
        for formatter in self._formatters:
            if not isinstance(formatter, TextFormatter):
                raise TypeError("елементи конвеєра мають бути TextFormatter")

    def _apply(self, s):
        """Результат кожного форматувальника йде на вхід наступному."""
        for formatter in self._formatters:
            s = formatter.format(s)
        return s


if __name__ == "__main__":
    steps = [TrimFormatter(), CensorFormatter(["лайка"]), UpperFormatter()]
    pipeline = Pipeline(steps)
    print(pipeline.format("  це Лайка і не лайка  "))  # ЦЕ ***** І НЕ *****
    print(Pipeline([pipeline, ReverseFormatter()]).format(" abc "))  # CBA
