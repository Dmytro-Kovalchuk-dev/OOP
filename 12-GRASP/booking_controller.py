"""Задача 12.10 (частина 4): BookingController і таблиця GRASP."""
from cinema import SeatError

# Таблиця «відповідальність → клас → принцип GRASP»
# ----------------------------------------------------------------------
# знає місця та зайняті          -> Session           -> Information Expert
# створює Booking при резервації -> Session           -> Creator
# рахує ціну місця               -> PriceRule         -> Polymorphism
# нова формула ціни без змін     -> Standard, Vip     -> Protected Variations
# зберігає бронювання            -> BookingRepository -> Pure Fabrication
# приймає запит, дає відповідь   -> BookingController -> Controller
# знає лише Session і Repository -> BookingController -> Low Coupling
# одна тема на клас              -> усі               -> High Cohesion


class BookingController:
    """Controller: приймає запит на бронювання й повертає словник
    {"ok": ..., ...}; помилки місця стають відповіддю, а не винятком."""

    def __init__(self, session, repository):
        """Прийняти сеанс і сховище бронювань."""
        self._session = session
        self._repository = repository

    def book(self, seat):
        """Забронювати місце; результат — словник відповіді."""
        try:
            booking = self._session.reserve(seat)
        except SeatError as error:
            return {"ok": False, "error": str(error)}
        booking_id = self._repository.add(booking)
        return {"ok": True, "booking_id": booking_id,
                "price": booking.price}
