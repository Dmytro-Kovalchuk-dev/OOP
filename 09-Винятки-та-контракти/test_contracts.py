import pytest

from contracted import Stack, isqrt
from contracts import ContractError, ensures, requires


@pytest.mark.parametrize("n, root", [(0, 0), (1, 1), (15, 3), (16, 4),
                                     (10 ** 20, 10 ** 10)])
def test_isqrt_values(n, root):
    assert isqrt(n) == root


@pytest.mark.parametrize("n", [-1, 1.5, "4", True])
def test_isqrt_precondition(n):
    with pytest.raises(ContractError) as info:
        isqrt(n)
    assert info.value.kind == "precondition"


def test_stack_pop_precondition():
    stack = Stack()
    with pytest.raises(ContractError) as info:
        stack.pop()
    assert info.value.kind == "precondition"
    assert "не порожній" in info.value.message


def test_stack_pop_works_when_not_empty():
    stack = Stack()
    stack.push(1)
    assert stack.pop() == 1 and stack.size() == 0


def test_ensures_detects_a_buggy_function():
    @ensures(lambda r, n: r * r <= n, "r*r <= n")
    def bad_root(n):
        return n

    assert bad_root(1) == 1
    with pytest.raises(ContractError) as info:
        bad_root(5)
    assert info.value.kind == "postcondition"


def test_requires_blocks_the_call():
    calls = []

    @requires(lambda x: x > 0, "x > 0")
    def work(x):
        calls.append(x)

    with pytest.raises(ContractError):
        work(0)
    assert calls == []


def test_decorators_keep_function_metadata():
    assert isqrt.__name__ == "isqrt" and "квадратний" in isqrt.__doc__


def test_contract_error_is_exception():
    assert issubclass(ContractError, Exception)
