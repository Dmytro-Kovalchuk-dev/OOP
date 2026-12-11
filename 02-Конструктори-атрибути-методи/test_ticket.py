import pytest

from ticket import Ticket


@pytest.fixture(autouse=True)
def reset_counter(monkeypatch):
    monkeypatch.setattr(Ticket, "_created", 0)


def test_no_tickets_at_start():
    assert Ticket.created() == 0


def test_first_id_is_one_and_ids_grow():
    a, b, c = Ticket(), Ticket(), Ticket()
    assert (a.id, b.id, c.id) == (1, 2, 3)


def test_created_counts_tickets():
    Ticket()
    Ticket()
    assert Ticket.created() == 2


def test_ids_are_unique():
    ids = {Ticket().id for _ in range(50)}
    assert len(ids) == 50


def test_id_of_old_ticket_does_not_change():
    a = Ticket()
    Ticket()
    assert a.id == 1
