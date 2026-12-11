from light_switch import LightSwitch


def test_starts_off_with_zero_switches():
    s = LightSwitch()
    assert not s.is_on()
    assert s.switches() == 0


def test_toggle_changes_state():
    s = LightSwitch()
    s.toggle()
    assert s.is_on()
    s.toggle()
    assert not s.is_on()


def test_switches_counts_every_toggle():
    s = LightSwitch()
    for _ in range(5):
        s.toggle()
    assert s.switches() == 5


def test_switches_are_independent():
    a, b = LightSwitch(), LightSwitch()
    a.toggle()
    assert (b.is_on(), b.switches()) == (False, 0)
