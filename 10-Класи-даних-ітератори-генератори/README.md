# Лабораторна 10. Класи даних, ітератори, генератори, колекції

Тести: `python -m pytest -q`. Демо: `python demo_1.py`, `python demo_2.py`.

| Задача | Що зроблено | Код | Тести |
|---|---|---|---|
| 10.1 | `Point(order=True)`, `Student`, `asdict`, `replace` | `data_classes.py` | `test_data_classes.py` |
| 10.2 | `Money(frozen=True)` | `money.py` | `test_money.py` |
| 10.3 | `Cart`, `CartItem`, `default_factory` | `cart.py` | `test_cart.py` |
| 10.4 | `Fibonacci` (ітератор), `Countdown` (ітерований) | `iterators.py` | `test_iterators.py` |
| 10.5 | `chunks`, `windows`, `take`, `primes` | `generators.py` | `test_generators.py` |
| 10.6 | `SortedList` | `sorted_list.py` | `test_sorted_list.py` |
| 10.7 | `BST` | `bst.py` | `test_bst.py` |
| 10.8 | `Status`, `Priority`, `Task` | `tasks.py` | `test_tasks.py` |
| 10.9 | `Employee`, `sort_employees`, `group_by`, `top_n`, `dept_totals` | `employees.py` | `test_employees.py` |
| 10.10 | `Inventory(MutableMapping)` | `inventory.py` | `test_inventory.py` |

## Рішення

- 10.1/10.2/10.3: валідація в `__post_init__`; `replace` її повторює.
  Тест 10.3 показує `ValueError` для `items: list = []`.
- 10.4: `Fibonacci` — власний ітератор (`__iter__` повертає `self`,
  тому вичерпується); `Countdown.__iter__` — генератор, кожен обхід новий.
- 10.5: `chunks`/`windows` приймають будь-який iterable (навіть
  нескінченний) і віддають кортежі. Аргументи перевіряються одразу,
  дані читаються лише при обході. Лінивість перевіряється тестами
  з журналом прочитаних елементів.
- 10.6: на основі `bisect`; `remove` прибирає одне входження.
- 10.7: дублікати ігноруються; вставка, пошук і висота ітеративні,
  обхід — рекурсивний `yield from` (як у завданні), тому на дуже
  вироджених деревах (глибина >~1000) можливий `RecursionError`.
- 10.8: `Task` приводить значення до `Priority`/`Status`
  (`Task("a", 3, "doing")` теж працює); `next_task` при рівних
  пріоритетах бере перше завдання.
- 10.9: `top_n` — `heapq.nlargest`; `group_by` зберігає порядок.
- 10.10: реалізовано 5 абстрактних методів + `total()`; решту
  дає `MutableMapping`. `update` не атомарний: при помилці на
  середині вже додані пари лишаються (так працює стандартний `update`).
