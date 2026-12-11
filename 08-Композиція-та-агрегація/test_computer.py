import pytest

from computer import Computer

CPU = ("Ryzen 5", "6 ядер", 5000)
RAM = ("Kingston", "16 ГБ", 1500.5)
DISK = ("Samsung", "1 ТБ SSD", 3000)


def test_total_price_sums_parts():
    assert Computer(CPU, RAM, DISK).total_price() == 9500.5


def test_zero_price_parts_allowed():
    assert Computer(("a", "b", 0), ("c", "d", 0), ("e", "f", 0)
                    ).total_price() == 0


def test_spec_lists_every_part_and_total():
    lines = Computer(CPU, RAM, DISK).spec().splitlines()
    assert lines[0] == "CPU: Ryzen 5 (6 ядер) — 5000.00"
    assert lines[1].startswith("RAM: Kingston")
    assert lines[2].startswith("Disk: Samsung")
    assert lines[3] == "Разом: 9500.50"


def test_parts_are_created_by_computer_in_fixed_order():
    kinds = [type(part).__name__ for part in Computer(CPU, RAM, DISK).parts]
    assert kinds == ["CPU", "RAM", "Disk"]


def test_parts_cannot_be_changed_from_outside():
    computer = Computer(CPU, RAM, DISK)
    with pytest.raises(AttributeError):
        computer.parts[0].price = 1
    with pytest.raises(TypeError):
        computer.parts[0] = None


@pytest.mark.parametrize("bad", [None, "cpu", ("a", "b"), (1, 2, 3, 4)])
def test_bad_part_description_rejected(bad):
    with pytest.raises(TypeError):
        Computer(bad, RAM, DISK)


def test_negative_price_or_empty_name_rejected():
    with pytest.raises(ValueError):
        Computer(("x", "y", -1), RAM, DISK)
    with pytest.raises(ValueError):
        Computer(("", "y", 1), RAM, DISK)
