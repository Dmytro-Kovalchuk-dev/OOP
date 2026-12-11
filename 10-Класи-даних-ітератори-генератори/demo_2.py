"""Демонстрація задач 10.6–10.10. Запуск: python demo_2.py"""
from bst import BST
from employees import Employee, dept_totals, sort_employees, top_n
from inventory import Inventory
from sorted_list import SortedList
from tasks import Priority, Status, Task, by_status, next_task


def demo_sorted_list():
    items = SortedList([5, 1, 3])
    items.add(2)
    print("10.6", items, 3 in items, len(items))


def demo_bst():
    tree = BST()
    for value in (5, 3, 8, 1, 4):
        tree.insert(value)
    print("10.7", list(tree), tree.height(), tree.min(), tree.max())


def demo_tasks():
    tasks = [Task("A", Priority.LOW), Task("B", Priority.HIGH)]
    print("10.8 наступне:", next_task(tasks).title)
    tasks[1].advance()
    print("10.8 у роботі:", by_status(tasks, Status.DOING))


def demo_employees():
    staff = [Employee("Ann", "IT", 100), Employee("Bob", "HR", 50),
             Employee("Cid", "IT", 150)]
    print("10.9", [e.name for e in sort_employees(staff)],
          [e.name for e in top_n(staff, 1)], dept_totals(staff))


def demo_inventory():
    stock = Inventory({"apple": 5})
    stock.update(pear=3)
    print("10.10", stock, stock.total(), stock == {"apple": 5, "pear": 3})


if __name__ == "__main__":
    for demo in (demo_sorted_list, demo_bst, demo_tasks, demo_employees,
                 demo_inventory):
        demo()
