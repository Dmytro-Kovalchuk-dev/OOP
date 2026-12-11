import pytest

from invoices import Invoice, InvoiceRepository


def test_save_and_find():
    repo, invoice = InvoiceRepository(), Invoice("A-1", 100)
    repo.save(invoice)
    assert repo.find("A-1") is invoice and repo.find("zzz") is None


def test_same_number_replaces_the_record():
    repo = InvoiceRepository()
    repo.save(Invoice("A-1", 100))
    repo.save(Invoice("A-1", 250))
    assert repo.find("A-1").amount == 250 and repo.total_amount() == 250


def test_total_amount():
    repo = InvoiceRepository()
    assert repo.total_amount() == 0
    repo.save(Invoice("A-1", 100))
    repo.save(Invoice("A-2", 50.5))
    assert repo.total_amount() == 150.5


def test_invoice_cannot_save_itself():
    invoice = Invoice("A-1", 1)
    assert not any(hasattr(invoice, n) for n in ("save", "find", "store"))


def test_invalid_data_rejected():
    with pytest.raises(ValueError):
        Invoice("", 1)
    with pytest.raises(ValueError):
        Invoice("A", -1)
    with pytest.raises(TypeError):
        InvoiceRepository().save("A-1")
