"""Задача 6.6: ситуативний поліморфізм через functools.singledispatch."""
import operator
from functools import reduce, singledispatch


@singledispatch
def describe(x):
    """Опис значення за його типом; за замовчуванням — загальний."""
    return f"об'єкт типу {type(x).__name__}"


@describe.register(bool)
def _describe_bool(x):
    """bool окремо, бо інакше його б описали як ціле число."""
    return f"логічне значення {x}"


@describe.register(int)
def _describe_int(x):
    """Опис цілого числа."""
    return f"ціле число {x}"


@describe.register(float)
def _describe_float(x):
    """Опис дробового числа."""
    return f"дробове число {x}"


@describe.register(str)
def _describe_str(x):
    """Опис рядка."""
    return f"рядок довжини {len(x)}: {x!r}"


@describe.register(list)
def _describe_list(x):
    """Опис списку."""
    return f"список, елементів: {len(x)}"


@describe.register(dict)
def _describe_dict(x):
    """Опис словника."""
    return f"словник, ключів: {len(x)}"


@singledispatch
def _addable(value):
    """Дозволені для додавання значення: за замовчуванням — відмова."""
    raise TypeError(f"додавати можна числа або рядки, а не "
                    f"{type(value).__name__}")


@_addable.register(int)
@_addable.register(float)
@_addable.register(str)
def _allow(value):
    """Число або рядок проходять без змін."""
    return value


@_addable.register(bool)
def _reject_bool(value):
    """bool числом не вважається."""
    raise TypeError("bool не вважається числом")


class Calculator:
    """Калькулятор: add() складає числа або склеює рядки."""

    def add(self, *args):
        """Сума чисел або конкатенація рядків; змішані типи — TypeError."""
        if not args:
            raise ValueError("потрібен хоча б один аргумент")
        return reduce(operator.add, map(_addable, args))


if __name__ == "__main__":
    for sample in (5, 2.5, "hi", [1, 2], {"a": 1}, True, None):
        print(describe(sample))
    calc = Calculator()
    print(calc.add(1, 2, 3.5), calc.add("a", "b", "c"))  # 6.5 abc
