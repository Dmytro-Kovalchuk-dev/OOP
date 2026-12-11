"""Задача 2.4: набір математичних функцій у статичних методах."""
import math

from validators import require_int, require_non_negative


def _require_natural(n, name):
    """Повернути n, якщо це ціле число не менше нуля."""
    return require_non_negative(require_int(n, name), name)


class MathUtils:
    """Статичні математичні утиліти; створювати об'єкти не потрібно."""

    @staticmethod
    def gcd(a, b):
        """Найбільший спільний дільник (алгоритм Евкліда)."""
        a, b = abs(require_int(a, "a")), abs(require_int(b, "b"))
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def is_prime(n):
        """Чи є n простим числом."""
        if require_int(n, "n") < 2:
            return False
        return all(n % i for i in range(2, math.isqrt(n) + 1))

    @staticmethod
    def factorial(n):
        """Факторіал n (n >= 0)."""
        result = 1
        for factor in range(2, _require_natural(n, "n") + 1):
            result *= factor
        return result

    @staticmethod
    def fibonacci(n):
        """n-те число Фібоначчі (F0 = 0, F1 = 1)."""
        previous, current = 0, 1
        for _ in range(_require_natural(n, "n")):
            previous, current = current, previous + current
        return previous


if __name__ == "__main__":
    print(MathUtils.gcd(48, 18), MathUtils.gcd(0, 5))  # 6 5
    print(MathUtils.is_prime(97), MathUtils.is_prime(1))  # True False
    print(MathUtils.factorial(5), MathUtils.factorial(0))  # 120 1
    print([MathUtils.fibonacci(i) for i in range(8)])
    # [0, 1, 1, 2, 3, 5, 8, 13]
