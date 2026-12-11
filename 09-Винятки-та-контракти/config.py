"""Задача 9.3: ConfigError і load_port з ланцюжком винятків."""
MIN_PORT, MAX_PORT = 1, 65535


class ConfigError(Exception):
    """Помилка конфігурації; key — ключ, message — опис."""

    def __init__(self, key, message):
        super().__init__(f"{key}: {message}")
        self.key = key
        self.message = message


def _to_int(raw):
    """Перетворити значення порту на int (float і bool не годяться)."""
    if isinstance(raw, (bool, float)):
        raise TypeError("порт має бути цілим числом")
    return int(raw)


def load_port(config):
    """Прочитати порт із config['port'] і перевірити діапазон.

    KeyError, ValueError, TypeError перетворюються на ConfigError
    через `raise ... from`, тому оригінал доступний у __cause__.
    """
    try:
        port = _to_int(config["port"])
    except KeyError as error:
        raise ConfigError("port", "ключ відсутній") from error
    except (ValueError, TypeError) as error:
        raise ConfigError("port", "некоректне значення") from error
    if not MIN_PORT <= port <= MAX_PORT:
        raise ConfigError(
            "port", f"має бути від {MIN_PORT} до {MAX_PORT}")
    return port
