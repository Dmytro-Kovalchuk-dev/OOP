import pytest

from retry import RetryError, retry


class Flaky:
    """Падає fails разів, потім повертає «ok»."""

    def __init__(self, fails, error=ValueError):
        self.fails, self.error, self.calls = fails, error, 0

    def __call__(self):
        self.calls += 1
        if self.calls <= self.fails:
            raise self.error(f"збій {self.calls}")
        return "ok"


def test_success_on_first_try():
    flaky = Flaky(0)
    assert retry(flaky, 3, ValueError) == "ok" and flaky.calls == 1


def test_success_after_failures_stops_calling():
    flaky = Flaky(2)
    assert retry(flaky, 5, ValueError) == "ok" and flaky.calls == 3


def test_exhausted_attempts_collect_all_errors():
    flaky = Flaky(10)
    with pytest.raises(RetryError) as info:
        retry(flaky, 3, ValueError)
    assert [str(e) for e in info.value.errors] == [
        "збій 1", "збій 2", "збій 3"]
    assert info.value.attempts == 3 and flaky.calls == 3
    assert info.value.__cause__ is info.value.errors[-1]


def test_unlisted_exception_is_not_retried():
    flaky = Flaky(5, error=KeyError)
    with pytest.raises(KeyError):
        retry(flaky, 3, ValueError)
    assert flaky.calls == 1


def test_tuple_of_exceptions():
    flaky = Flaky(1, error=KeyError)
    assert retry(flaky, 2, (ValueError, KeyError)) == "ok"


@pytest.mark.parametrize("attempts, error", [(0, ValueError),
                                             (-1, ValueError),
                                             ("3", TypeError)])
def test_invalid_attempts(attempts, error):
    with pytest.raises(error):
        retry(Flaky(0), attempts, ValueError)


@pytest.mark.parametrize("bad", ["ValueError", int, (ValueError, 5)])
def test_invalid_exceptions_argument(bad):
    with pytest.raises(TypeError):
        retry(Flaky(0), 1, bad)
