import pytest

from booking_controller import BookingController
from booking_repository import BookingRepository
from cinema import SeatError, Session
from pricing import PriceRule, Standard, Vip


def make(rule=None, seats=3):
    session = Session("Дюна", seats, rule or Standard(100))
    repo = BookingRepository()
    return BookingController(session, repo), session, repo


def test_successful_booking_response_and_storage():
    controller, session, repo = make()
    assert controller.book(2) == {"ok": True, "booking_id": 1, "price": 100}
    assert repo.get(1).seat == 2 and session.free_count() == 2
    assert repo.revenue() == 100


def test_vip_rule_changes_price_without_other_changes():
    controller, _, repo = make(Vip(100))
    assert controller.book(1)["price"] == 150
    assert repo.revenue() == 150


@pytest.mark.parametrize("seat, text", [(2, "зайняте"), (0, "немає"),
                                        (4, "немає"), ("2", "немає"),
                                        (True, "немає")])
def test_bad_seat_becomes_error_response(seat, text):
    controller, session, repo = make()
    controller.book(2)
    reply = controller.book(seat)
    assert reply["ok"] is False and text in reply["error"]
    assert session.free_count() == 2 and repo.revenue() == 100


def test_session_raises_seat_error_with_data():
    _, session, _ = make()
    session.reserve(1)
    with pytest.raises(SeatError) as info:
        session.reserve(1)
    assert info.value.seat == 1 and "зайняте" in info.value.reason


def test_last_seat_and_full_hall():
    controller, session, _ = make(seats=1)
    assert controller.book(1)["ok"] and session.free_count() == 0
    assert controller.book(1)["ok"] is False


def test_new_rule_plugs_in_and_types_are_checked():
    class Cheap(PriceRule):
        def price(self, seat):
            return 1

    controller, _, _ = make(Cheap(50))
    assert controller.book(1)["price"] == 1
    with pytest.raises(TypeError):
        Session("x", 1, "правило")
    with pytest.raises(ValueError):
        Session("x", 0, Standard(1))
