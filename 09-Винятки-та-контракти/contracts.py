"""Задача 9.7 (частина 1): декоратори requires / ensures."""
import functools


class ContractError(Exception):
    """Порушення контракту: kind — «precondition» або «postcondition»."""

    def __init__(self, kind, message):
        super().__init__(f"{kind}: {message}")
        self.kind = kind
        self.message = message


def requires(pred, msg):
    """Передумова: pred(*args, **kwargs) має бути істинним."""
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            if not pred(*args, **kwargs):
                raise ContractError("precondition", msg)
            return fn(*args, **kwargs)
        return wrapper
    return decorator


def ensures(pred, msg):
    """Постумова: pred(result, *args, **kwargs) має бути істинним."""
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            result = fn(*args, **kwargs)
            if not pred(result, *args, **kwargs):
                raise ContractError("postcondition", msg)
            return result
        return wrapper
    return decorator
