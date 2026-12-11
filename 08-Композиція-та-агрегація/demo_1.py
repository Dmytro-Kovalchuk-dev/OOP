"""Демонстрація задач 8.1–8.5. Запуск: python demo_1.py"""
import gc

from car import Car
from computer import Computer
from library import Book, Library, Reader
from orders import Order, Product
from team import Employee, Team


def demo_car():
    car = Car(150)
    try:
        car.drive(10)
    except RuntimeError as error:
        print("8.1 без запуску:", error)
    car.start()
    car.drive(42.5)
    print("8.1 пробіг:", car.mileage)


def demo_computer():
    pc = Computer(("Ryzen 5", "6 ядер", 5000), ("Kingston", "16 ГБ", 1500),
                  ("Samsung", "1 ТБ", 3000))
    print("8.2\n" + pc.spec())


def demo_library():
    books = [Book("Кобзар"), Book("Тіні забутих предків")]
    library, reader = Library(books), Reader("Ія")
    reader.borrow(library, "Кобзар")
    print("8.3 у читача:", reader.titles(), "у бібліотеці:",
          library.titles())
    del library
    gc.collect()
    print("8.3 бібліотеки немає, книги живуть:", books)


def demo_team():
    dev, qa, ann = Team("Dev"), Team("QA"), Employee("Ann", 100)
    dev.add_member(ann)
    qa.add_member(ann)
    print("8.4 команд у Ann:", len(ann.teams), "ЗП Dev:",
          dev.total_salary())


def demo_order():
    order, tea = Order(), Product("чай", 20)
    order.add(tea, 2)
    order.add(Product("чай", 20), 3)
    print("8.5 рядків:", len(order.lines()), "сума:", order.total())


if __name__ == "__main__":
    for demo in (demo_car, demo_computer, demo_library, demo_team,
                 demo_order):
        demo()
