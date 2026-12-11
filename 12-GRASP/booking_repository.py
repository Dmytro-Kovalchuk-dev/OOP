"""Задача 12.10 (частина 3): BookingRepository."""
from cinema import Booking


class BookingRepository:
    """Pure Fabrication: штучний клас для зберігання бронювань,
    щоб Session і Booking не відповідали за сховище."""

    def __init__(self):
        """Створити порожнє сховище."""
        self._bookings = {}

    def add(self, booking):
        """Зберегти бронювання; повертає його номер (з 1)."""
        if not isinstance(booking, Booking):
            raise TypeError("booking має бути Booking")
        booking_id = len(self._bookings) + 1
        self._bookings[booking_id] = booking
        return booking_id

    def get(self, booking_id):
        """Бронювання за номером; KeyError, якщо немає."""
        return self._bookings[booking_id]

    def revenue(self):
        """Сума всіх бронювань."""
        return sum(b.price for b in self._bookings.values())
