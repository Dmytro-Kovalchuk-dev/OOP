"""Спільні перевірки вхідних даних для класів лабораторної."""
import math


def require_number(value, name):
    """Повернути value, якщо це скінченне число (bool не підходить)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} має бути числом")
    if not math.isfinite(value):
        raise ValueError(f"{name} має бути скінченним числом")
    return value


def require_int(value, name):
    """Повернути value, якщо це ціле число (bool не підходить)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} має бути цілим числом")
    return value


def require_positive(value, name):
    """Повернути value, якщо це число більше нуля."""
    if require_number(value, name) <= 0:
        raise ValueError(f"{name} має бути додатним")
    return value


def require_non_negative(value, name):
    """Повернути value, якщо це число не менше нуля."""
    if require_number(value, name) < 0:
        raise ValueError(f"{name} не може бути від'ємним")
    return value


def require_in_range(value, bounds, name):
    """Повернути value, якщо воно в межах bounds = (low, high)."""
    low, high = bounds
    if not low <= value <= high:
        raise ValueError(f"{name} має бути в межах {low}..{high}")
    return value


def require_text(value, name):
    """Повернути value, якщо це непорожній рядок."""
    if not isinstance(value, str):
        raise TypeError(f"{name} має бути рядком")
    if not value.strip():
        raise ValueError(f"{name} не може бути порожнім")
    return value
