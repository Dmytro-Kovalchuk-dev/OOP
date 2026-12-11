"""Вихідний «поганий» код із завдань. Лише еталон для тестів."""


class Report:
    """11.4: рахує, форматує й зберігає водночас."""

    def __init__(self, values):
        self.values = values

    def sum(self):
        return sum(self.values)

    def avg(self):
        return sum(self.values) / len(self.values)

    def text(self):
        return f"Сума: {self.sum()}\nСереднє: {self.avg():.2f}"

    def save(self, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write(self.text())


def price(kind, amount):
    """11.5: ланцюжок if/elif за типом клієнта."""
    if kind == "regular":
        return amount
    elif kind == "vip":
        return amount * 0.8
    elif kind == "student":
        return amount * 0.9
    raise ValueError(kind)


class Rectangle:
    """11.6: змінний прямокутник."""

    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    """11.6: квадрат ламає очікування Rectangle."""

    def __init__(self, side):
        super().__init__(side, side)

    def __setattr__(self, name, value):
        if name in ("width", "height"):
            self.__dict__["width"] = self.__dict__["height"] = value
        else:
            self.__dict__[name] = value


def stretch(rect):
    """11.6: очікує площу 20."""
    rect.width, rect.height = 5, 4
    return rect.area()


class LegacyEmployee:
    """11.9: «божественний клас»."""

    def __init__(self, name, position, base):
        self.name, self.position, self.base = name, position, base

    def salary(self):
        if self.position == "developer":
            return self.base * 1.5
        elif self.position == "manager":
            return self.base + 1000
        elif self.position == "intern":
            return self.base * 0.5
        raise ValueError(self.position)

    def payslip(self):
        return (f"Розрахунковий лист: {self.name} ({self.position})"
                f" — {self.salary():.2f}")

    def save(self, db):
        db.append((self.name, self.salary()))
