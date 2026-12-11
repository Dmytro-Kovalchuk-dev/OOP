"""Задача 11.7 — ISP: вузькі інтерфейси замість «товстого» Machine."""
from abc import ABC, abstractmethod


class Printer(ABC):
    """Інтерфейс: уміє друкувати."""

    @abstractmethod
    def print(self, text):
        """Надрукувати text; повертає відбиток."""


class Scanner(ABC):
    """Інтерфейс: уміє сканувати."""

    @abstractmethod
    def scan(self):
        """Повернути відсканований документ."""


class FaxSender(ABC):
    """Інтерфейс: уміє надсилати факс."""

    @abstractmethod
    def fax(self, number, text):
        """Надіслати text на номер number."""


class OldPrinter(Printer):
    """Старий принтер: лише друк (інших методів у нього немає)."""

    def print(self, text):
        """Надрукувати текст."""
        return f"[друк] {text}"


class MultiFunction(Printer, Scanner, FaxSender):
    """БФП: друк, сканування й факс."""

    def print(self, text):
        """Надрукувати текст."""
        return f"[друк БФП] {text}"

    def scan(self):
        """Відсканувати сторінку."""
        return "[скан]"

    def fax(self, number, text):
        """Надіслати факс."""
        return f"[факс {number}] {text}"


def run_print_job(printer, text):
    """Друкує text; потрібен лише Printer, решти можливостей не вимагає."""
    if not isinstance(printer, Printer):
        raise TypeError("printer має вміти друкувати (Printer)")
    return printer.print(text)
