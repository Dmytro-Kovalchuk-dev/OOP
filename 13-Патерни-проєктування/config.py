"""Задача 13.1 — патерн Singleton."""
from validators import require_text


class AppConfig:
    """Singleton: єдиний об'єкт налаштувань застосунку.

    Скільки б разів не викликали AppConfig(), повертається той самий
    екземпляр. Це свідомий виняток із правила «без глобального стану».
    """

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            instance = super().__new__(cls)
            instance._values = {}
            cls._instance = instance
        return cls._instance

    def set(self, key, value):
        """Записати налаштування."""
        self._values[require_text(key, "key")] = value

    def get(self, key, default=None):
        """Прочитати налаштування або default."""
        return self._values.get(key, default)

    def reset(self):
        """Очистити налаштування (для тестів); екземпляр лишається."""
        self._values.clear()
