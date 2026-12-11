"""Задача 5.1: тварини та поліморфний метод speak()."""
from validators import require_non_negative, require_text

SILENCE = "..."


class Animal:
    """Тварина з ім'ям; нащадки перевизначають speak()."""

    def __init__(self, name):
        """Створити тварину з непорожнім ім'ям."""
        self.name = require_text(name, "name").strip()

    def speak(self):
        """Звук тварини (у базовому класі — тиша)."""
        return SILENCE

    def intro(self):
        """Представлення; звук бере зі speak() конкретного нащадка."""
        return f"Я {self.name} і кажу: {self.speak()}"


class Dog(Animal):
    """Собака; крім імені має породу."""

    def __init__(self, name, breed="дворняга"):
        """Створити собаку; ім'я обробляє конструктор предка."""
        super().__init__(name)
        self.breed = require_text(breed, "breed").strip()

    def speak(self):
        """Собака гавкає."""
        return "Гав!"

    def intro(self):
        """Розширює базове представлення породою."""
        return f"{super().intro()} Порода: {self.breed}."


class Cat(Animal):
    """Кіт; крім імені має колір."""

    def __init__(self, name, color="сірий"):
        """Створити кота; ім'я обробляє конструктор предка."""
        super().__init__(name)
        self.color = require_text(color, "color").strip()

    def speak(self):
        """Кіт нявкає."""
        return "Мяу!"


class Cow(Animal):
    """Корова; крім імені має добовий надій у літрах."""

    def __init__(self, name, milk_per_day=0):
        """Створити корову; ім'я обробляє конструктор предка."""
        super().__init__(name)
        self.milk_per_day = require_non_negative(milk_per_day, "milk_per_day")

    def speak(self):
        """Корова мукає."""
        return "Му!"


if __name__ == "__main__":
    herd = [Dog("Рекс", "вівчарка"), Cat("Мурка"), Cow("Зорька", 20)]
    for animal in herd:
        print(animal.intro())
    print(isinstance(herd[0], Animal), isinstance(herd[0], Cat))  # True False
