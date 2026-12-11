import pytest

from legacy import Report
from report import (CsvFormatter, FileSaver, MemorySaver, ReportData,
                    TextFormatter)


def test_behavior_is_preserved_against_legacy():
    values = [1, 2, 3, 4]
    old, data = Report(values), ReportData(values)
    assert (data.sum(), data.avg()) == (old.sum(), old.avg())
    assert TextFormatter().format(data) == old.text()


def test_csv_formatter_is_added_without_changing_data():
    data = ReportData([1, 2])
    assert CsvFormatter().format(data) == "sum,avg\n3,1.50"


def test_memory_saver_receives_text():
    saver = MemorySaver()
    saver.save("r.txt", TextFormatter().format(ReportData([2, 4])))
    assert saver.files == {"r.txt": "Сума: 6\nСереднє: 3.00"}


def test_file_saver_matches_legacy_file(tmp_path):
    old_path, new_path = tmp_path / "old.txt", "new.txt"
    Report([1, 2]).save(old_path)
    FileSaver(str(tmp_path)).save(new_path, TextFormatter().format(
        ReportData([1, 2])))
    assert (tmp_path / new_path).read_text(encoding="utf-8") == (
        old_path.read_text(encoding="utf-8"))


def test_empty_data_and_invalid_values():
    data = ReportData([])
    assert data.sum() == 0
    with pytest.raises(ValueError):
        data.avg()
    with pytest.raises(TypeError):
        ReportData(["1"])


def test_saver_requires_a_name():
    with pytest.raises(ValueError):
        MemorySaver().save("", "x")
