import pytest

from machines import (FaxSender, MultiFunction, OldPrinter, Printer,
                      Scanner, run_print_job)


def test_run_print_job_works_with_any_printer():
    assert run_print_job(OldPrinter(), "a") == "[друк] a"
    assert run_print_job(MultiFunction(), "a") == "[друк БФП] a"


def test_old_printer_has_only_what_it_can_do():
    old = OldPrinter()
    assert not hasattr(old, "scan") and not hasattr(old, "fax")
    assert not isinstance(old, (Scanner, FaxSender))


def test_multifunction_implements_every_interface():
    device = MultiFunction()
    assert isinstance(device, (Printer, Scanner, FaxSender))
    assert device.scan() == "[скан]" and device.fax("123", "hi") == (
        "[факс 123] hi")


def test_interfaces_are_abstract():
    for interface in (Printer, Scanner, FaxSender):
        with pytest.raises(TypeError):
            interface()


def test_job_rejects_non_printers():
    class OnlyScanner(Scanner):
        def scan(self):
            return "x"

    for bad in (OnlyScanner(), "принтер", None):
        with pytest.raises(TypeError):
            run_print_job(bad, "a")


def test_empty_text_is_still_printed():
    assert run_print_job(OldPrinter(), "") == "[друк] "
