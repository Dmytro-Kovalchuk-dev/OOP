"""Задача 2.5: налаштування зі значеннями за замовчуванням."""


class Config:
    """Налаштування: власні значення екземпляра та спільні defaults.

    Атрибут класу defaults ніколи не змінюється через екземпляр.
    """

    defaults = {"theme": "light", "language": "uk", "font_size": 14}

    def __init__(self, settings=None):
        """Створити налаштування; передані значення копіюються."""
        self.settings = dict(settings or {})

    def get(self, key):
        """Значення екземпляра, інакше з defaults; або KeyError."""
        if key in self.settings:
            return self.settings[key]
        if key in self.defaults:
            return self.defaults[key]
        raise KeyError(key)

    def set(self, key, value):
        """Задати власне значення лише для цього екземпляра."""
        self.settings[key] = value


if __name__ == "__main__":
    a, b, c = Config(), Config({"theme": "dark"}), Config()
    a.set("language", "en")
    print(a.get("language"), b.get("language"), c.get("language"))
    # en uk uk
    print(a.get("theme"), b.get("theme"), c.get("theme"))
    # light dark light
    print(Config.defaults)  # defaults не змінились
