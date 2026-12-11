"""Демонстрація задач 11.1 та 11.4–11.10. Запуск: python demo.py"""
from discounts import PriceCalculator, default_discounts
from employee_discount import EmployeeDiscount
from library import Library
from library_errors import LibraryError
from library_models import Book, Member
from machines import MultiFunction, OldPrinter, run_print_job
from order_service import (FakeNotifier, InMemoryRepository, Order,
                           OrderService)
from payroll import MemoryEmployeeRepository, Payroll, PayslipFormatter
from registration import EmailRule, NameRule, PasswordRule, User
from registration_service import (FakeNotifier as UserNotifier,
                                  InMemoryUserRepository,
                                  RegistrationService)
from report import CsvFormatter, MemorySaver, ReportData, TextFormatter
from salary import DeveloperSalary, Employee
from shapes import Rectangle, Square, stretch, total_area


def demo_library():
    library, ann = Library(), Member("Ann")
    library.add_book(Book("Кобзар", "Шевченко"))
    library.register(ann)
    loan = library.lend(ann, "Кобзар")
    try:
        library.lend(ann, "Кобзар")
    except LibraryError as error:
        print("11.1", error)
    library.return_book(loan)
    print("11.1 активна позика:", loan.active)


def demo_report():
    data, saver = ReportData([1, 2, 3]), MemorySaver()
    saver.save("r.txt", TextFormatter().format(data))
    saver.save("r.csv", CsvFormatter().format(data))
    print("11.4", saver.files)


def demo_discounts():
    table = default_discounts()
    table["employee"] = EmployeeDiscount()
    print("11.5", PriceCalculator(table).price("employee", 100))


def demo_shapes():
    print("11.6", stretch(Rectangle(1, 1)).area(),
          total_area([Rectangle(2, 3), Square(2)]))


def demo_machines():
    print("11.7", run_print_job(OldPrinter(), "a"),
          run_print_job(MultiFunction(), "b"))


def demo_order_service():
    notifier = FakeNotifier()
    OrderService(InMemoryRepository(), notifier).place(Order(7, 100))
    print("11.8", notifier.messages)


def demo_payroll():
    repo = MemoryEmployeeRepository()
    payroll = Payroll({"developer": DeveloperSalary()}, repo,
                      PayslipFormatter())
    print("11.9", payroll.process(Employee("Ann", "developer", 2000)))


def demo_registration():
    repo, notifier = InMemoryUserRepository(), UserNotifier()
    service = RegistrationService(
        [NameRule(), EmailRule(), PasswordRule()], repo, notifier)
    service.register(User("Ія", "ia@example.com", "password1"))
    print("11.10", notifier.sent)


if __name__ == "__main__":
    for demo in (demo_library, demo_report, demo_discounts, demo_shapes,
                 demo_machines, demo_order_service, demo_payroll,
                 demo_registration):
        demo()
