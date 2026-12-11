import pytest

from reports import InventoryReport, Report, SalesReport


def test_report_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Report()


def test_subclass_with_only_one_hook_cannot_be_instantiated():
    class HeaderOnly(Report):
        def _header(self):
            return "H"

    with pytest.raises(TypeError):
        HeaderOnly()


def test_sales_report_has_total_in_footer():
    report = SalesReport({"Яблука": 100, "Груші": 50.5})
    assert report.build() == (
        "ЗВІТ ПРО ПРОДАЖІ\nЯблука: 100.00\nГруші: 50.50\nРазом: 150.50")


def test_inventory_report_uses_default_footer():
    report = InventoryReport({"Болти": 10, "Гайки": 0})
    assert report.build() == (
        "ЗВІТ ПРО ЗАЛИШКИ\nБолти: 10 шт.\nГайки: 0 шт.\n--- кінець звіту ---")


def test_empty_reports_boundaries():
    assert SalesReport({}).build() == "ЗВІТ ПРО ПРОДАЖІ\nРазом: 0.00"
    assert InventoryReport({}).build() == (
        "ЗВІТ ПРО ЗАЛИШКИ\n--- кінець звіту ---")


def test_build_is_one_shared_template_method():
    assert "build" in Report.__dict__
    assert "build" not in SalesReport.__dict__
    assert "build" not in InventoryReport.__dict__


def test_custom_subclass_gets_default_footer():
    class Minimal(Report):
        def _header(self):
            return "ШАПКА"

        def _rows(self):
            return ["a", "b"]

    assert Minimal().build() == "ШАПКА\na\nb\n--- кінець звіту ---"


def test_reports_copy_the_source_data():
    data = {"Яблука": 1}
    report = SalesReport(data)
    data["Груші"] = 2
    assert "Груші" not in report.build()


def test_isinstance_checks():
    for report in (SalesReport({}), InventoryReport({})):
        assert isinstance(report, Report)
    assert not isinstance(SalesReport({}), InventoryReport)


@pytest.mark.parametrize("factory", [
    lambda: SalesReport({"": 1}), lambda: SalesReport({"а": -1}),
    lambda: InventoryReport({"а": -1}), lambda: InventoryReport({" ": 1}),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


@pytest.mark.parametrize("factory", [
    lambda: SalesReport([("а", 1)]), lambda: SalesReport({"а": "5"}),
    lambda: InventoryReport({"а": 1.5}), lambda: InventoryReport({1: 1}),
])
def test_wrong_types_rejected(factory):
    with pytest.raises(TypeError):
        factory()
