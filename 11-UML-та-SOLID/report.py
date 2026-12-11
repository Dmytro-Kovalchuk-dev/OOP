"""Задача 11.4 — SRP: дані, форматування й збереження розділено."""
import os
from abc import ABC, abstractmethod

from validators import require_number, require_text


class ReportData:
    """Єдина відповідальність: числові дані та їхня статистика."""

    def __init__(self, values):
        """Прийняти числа (перевіряє кожне)."""
        self._values = [require_number(v, "value") for v in values]

    def sum(self):
        """Сума значень."""
        return sum(self._values)

    def avg(self):
        """Середнє; ValueError для порожніх даних."""
        if not self._values:
            raise ValueError("немає даних для середнього")
        return sum(self._values) / len(self._values)


class TextFormatter:
    """Єдина відповідальність: подати статистику як текст."""

    def format(self, data):
        """Текст «Сума / Середнє»."""
        return f"Сума: {data.sum()}\nСереднє: {data.avg():.2f}"


class CsvFormatter:
    """Єдина відповідальність: подати статистику як CSV."""

    def format(self, data):
        """Два рядки CSV: заголовок і значення."""
        return f"sum,avg\n{data.sum()},{data.avg():.2f}"


class Saver(ABC):
    """Інтерфейс збереження тексту під іменем."""

    @abstractmethod
    def save(self, name, text):
        """Зберегти text під іменем name."""


class MemorySaver(Saver):
    """Зберігає в пам'яті (для тестів)."""

    def __init__(self):
        """Створити порожнє сховище."""
        self.files = {}

    def save(self, name, text):
        """Запам'ятати текст."""
        self.files[require_text(name, "name")] = text


class FileSaver(Saver):
    """Єдина відповідальність: записати текст у файл каталогу."""

    def __init__(self, directory):
        """Запам'ятати каталог."""
        self._directory = directory

    def save(self, name, text):
        """Записати файл UTF-8."""
        path = os.path.join(self._directory, require_text(name, "name"))
        with open(path, "w", encoding="utf-8") as file:
            file.write(text)
