"""Демонстрація задач 12.1–12.5. Запуск: python demo_1.py"""
from course import Course
from order import Order, Product
from shipping import Address, City, Customer, Shipping
from todo_controller import TodoController, run_ui
from tools import Calendar, Stats, TextTools


def demo_order():
    order = Order(discount_pct=10)
    order.add(Product("чай", 20), 2)
    order.add(Product("кава", 50), 1)
    print("12.1 разом зі знижкою:", order.total())


def demo_course():
    course = Course("OOP", 1)
    course.enroll("Ія")
    try:
        course.enroll("Іван")
    except ValueError as error:
        print("12.2", error, course.students())


def demo_todo():
    print("12.3")
    run_ui(TodoController(), ["add молоко", "done 1", "list", "oops"])


def demo_shipping():
    customer = Customer("Ія", Address(City("Київ")))
    print("12.4", Shipping("Київ").cost(customer),
          Shipping("Львів").cost(customer))


def demo_tools():
    print("12.5", Stats.median([3, 1, 2]), TextTools.slugify("Привіт Світе"),
          Calendar.days_in_month(2024, 2))


if __name__ == "__main__":
    for demo in (demo_order, demo_course, demo_todo, demo_shipping,
                 demo_tools):
        demo()
