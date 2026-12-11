"""Демонстрація задач 12.6–12.10. Запуск: python demo_2.py"""
from booking_controller import BookingController
from booking_repository import BookingRepository
from chat import ChatRoom, ChatUser
from cinema import Session
from invoices import Invoice, InvoiceRepository
from money import Money
from pricing import Vip
from rates import CachedRates, FixedRates
from tickets import Adult, Child, Group, Senior, total


def demo_tickets():
    print("12.6", total([Adult(), Child(), Senior()], 100),
          total([Group(5)], 100))


def demo_invoices():
    repo = InvoiceRepository()
    repo.save(Invoice("A-1", 100))
    repo.save(Invoice("A-1", 250))
    print("12.7", repo.find("A-1").amount, repo.find("нема"))


def demo_chat():
    room, ann, bob = ChatRoom(), ChatUser("Ann"), ChatUser("Bob")
    room.join(ann)
    room.join(bob)
    ann.say("привіт")
    print("12.8", bob.inbox, ann.inbox)


def demo_money():
    cached = CachedRates(FixedRates({("USD", "UAH"): 40}))
    for _ in range(3):
        result = Money(10, "USD").convert("UAH", cached)
    print("12.9", result, "звернень до джерела:", cached.source_calls)


def demo_cinema():
    controller = BookingController(Session("Дюна", 2, Vip(100)),
                                   BookingRepository())
    print("12.10", controller.book(1), controller.book(1),
          controller.book(9))


if __name__ == "__main__":
    for demo in (demo_tickets, demo_invoices, demo_chat, demo_money,
                 demo_cinema):
        demo()
