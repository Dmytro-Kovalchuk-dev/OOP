from counter import Counter


def test_starts_at_zero():
    assert Counter().value() == 0


def test_increment_and_decrement():
    c = Counter()
    c.increment()
    c.increment()
    c.decrement()
    assert c.value() == 1


def test_decrement_does_not_go_below_zero():
    c = Counter()
    c.decrement()
    c.decrement()
    assert c.value() == 0


def test_reset():
    c = Counter()
    c.increment()
    c.reset()
    assert c.value() == 0


def test_counters_are_independent():
    a, b = Counter(), Counter()
    a.increment()
    assert (a.value(), b.value()) == (1, 0)
