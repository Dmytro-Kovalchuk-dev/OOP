import pytest

from counting import CountingStrategy
from sort_strategies import (BubbleSort, InsertionSort, MergeSort,
                             SortStrategy)
from sorter import Sorter

STRATEGIES = [BubbleSort, InsertionSort, MergeSort]


@pytest.mark.parametrize("strategy", STRATEGIES)
@pytest.mark.parametrize("data", [[], [1], [3, 1, 2], [2, 2, 1, 1],
                                  list(range(10, 0, -1)), ["б", "а"]])
def test_all_strategies_sort_correctly(strategy, data):
    assert Sorter(strategy()).sort(data) == sorted(data)


def test_source_list_is_not_changed():
    data = [3, 1, 2]
    Sorter(BubbleSort()).sort(data)
    assert data == [3, 1, 2]


def test_strategy_can_be_changed_at_runtime():
    sorter = Sorter(BubbleSort())
    first = sorter.sort([2, 1])
    sorter.set_strategy(MergeSort())
    assert first == sorter.sort([2, 1]) == [1, 2]


def test_counting_strategy_added_without_changing_others():
    counting = CountingStrategy(InsertionSort())
    assert Sorter(counting).sort([3, 2, 1]) == [1, 2, 3]
    assert counting.comparisons == 3


def test_counting_shows_algorithm_differences():
    data = list(range(32, 0, -1))
    counts = {}
    for strategy in STRATEGIES:
        counting = CountingStrategy(strategy())
        counting.sort(data)
        counts[strategy.__name__] = counting.comparisons
    assert counts["MergeSort"] < counts["BubbleSort"]


def test_counting_on_sorted_and_empty_input():
    counting = CountingStrategy(BubbleSort())
    counting.sort([])
    assert counting.comparisons == 0
    counting.sort([1, 2, 3])
    assert counting.comparisons == 3


def test_invalid_strategy():
    with pytest.raises(TypeError):
        Sorter("bubble")
    with pytest.raises(TypeError):
        CountingStrategy(object())
    with pytest.raises(TypeError):
        SortStrategy()
