import pytest

from stacks import CountingStack, LimitedStack, Stack, StackFullError


def test_base_stack_is_lifo_and_empty_pop_is_none():
    s = Stack()
    s.push(1)
    s.push(2)
    assert (s.pop(), s.pop(), s.pop()) == (2, 1, None)
    assert s.peek() is None


def test_limited_stack_accepts_exactly_max_size_items():
    s = LimitedStack(2)
    s.push(1)
    s.push(2)
    assert s.size() == 2


def test_limited_stack_overflow_raises_and_keeps_content():
    s = LimitedStack(1)
    s.push(1)
    with pytest.raises(StackFullError):
        s.push(2)
    assert s.size() == 1 and s.peek() == 1


def test_limited_stack_frees_space_after_pop():
    s = LimitedStack(1)
    s.push(1)
    s.pop()
    s.push(2)
    assert s.peek() == 2


def test_counting_stack_counts_push_calls_only():
    s = CountingStack()
    for value in (1, 2, 3):
        s.push(value)
    s.pop()
    s.peek()
    assert s.push_calls == 3 and s.size() == 2


def test_counting_stack_counts_failed_calls_too():
    s = CountingStack()
    with pytest.raises(TypeError):
        s.push("x")
    assert s.push_calls == 1 and s.is_empty()


def test_counters_are_independent_between_objects():
    a, b = CountingStack(), CountingStack()
    a.push(1)
    assert (a.push_calls, b.push_calls) == (1, 0)


def test_isinstance_checks():
    limited, counting = LimitedStack(1), CountingStack()
    assert isinstance(limited, Stack) and isinstance(counting, Stack)
    assert not isinstance(limited, CountingStack)
    assert not isinstance(counting, LimitedStack)
    assert not isinstance(Stack(), LimitedStack)


def test_parent_constructor_creates_empty_stack():
    for s in (LimitedStack(3), CountingStack()):
        assert s.is_empty() and s.size() == 0
    assert LimitedStack(3).max_size == 3


def test_stack_full_error_is_an_exception():
    assert issubclass(StackFullError, Exception)


def test_nested_inheritance_still_validates_items():
    for s in (LimitedStack(2), CountingStack()):
        with pytest.raises(TypeError):
            s.push(1.5)
        with pytest.raises(TypeError):
            s.push(True)


@pytest.mark.parametrize("size", [0, -1])
def test_non_positive_max_size_rejected(size):
    with pytest.raises(ValueError):
        LimitedStack(size)


@pytest.mark.parametrize("size", ["3", 2.5, None])
def test_non_integer_max_size_rejected(size):
    with pytest.raises(TypeError):
        LimitedStack(size)
