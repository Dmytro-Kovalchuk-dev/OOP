"""Задача 13.6 (частина 1): стратегії сортування (використовують лише <)."""
from abc import ABC, abstractmethod


class SortStrategy(ABC):
    """Strategy: інтерфейс алгоритму сортування."""

    @abstractmethod
    def sort(self, items):
        """Повернути новий відсортований список."""


class BubbleSort(SortStrategy):
    """Сортування бульбашкою."""

    def sort(self, items):
        """Відсортувати копію списку."""
        result = list(items)
        for end in range(len(result) - 1, 0, -1):
            for i in range(end):
                if result[i + 1] < result[i]:
                    result[i], result[i + 1] = result[i + 1], result[i]
        return result


class InsertionSort(SortStrategy):
    """Сортування вставками."""

    def sort(self, items):
        """Відсортувати копію списку."""
        result = list(items)
        for i in range(1, len(result)):
            key, j = result[i], i - 1
            while j >= 0 and key < result[j]:
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = key
        return result


class MergeSort(SortStrategy):
    """Сортування злиттям (стабільне)."""

    def sort(self, items):
        """Відсортувати копію списку."""
        if len(items) <= 1:
            return list(items)
        middle = len(items) // 2
        return self._merge(self.sort(items[:middle]),
                           self.sort(items[middle:]))

    @staticmethod
    def _merge(left, right):
        merged, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if right[j] < left[i]:
                merged.append(right[j])
                j += 1
            else:
                merged.append(left[i])
                i += 1
        return merged + left[i:] + right[j:]
