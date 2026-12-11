"""Допоміжні функції для класу Money."""
import math
import re
from decimal import ROUND_HALF_UP, Decimal

from validators import require_text

CURRENCY_PATTERN = re.compile(r"[A-Z]{3}")


def normalize_currency(currency):
    """Код валюти у верхньому регістрі (три латинські літери)."""
    code = require_text(currency, "currency").strip().upper()
    if CURRENCY_PATTERN.fullmatch(code) is None:
        raise ValueError(f"некоректна валюта: {currency!r}")
    return code


def scale_kopecks(kopecks, factor):
    """Помножити копійки на число з округленням half-up."""
    if isinstance(factor, float) and not math.isfinite(factor):
        raise ValueError("множник має бути скінченним")
    exact = Decimal(kopecks) * Decimal(str(factor))
    return int(exact.quantize(Decimal(1), rounding=ROUND_HALF_UP))
