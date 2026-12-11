# Лабораторна 12. GRASP

Тести: `python -m pytest -q`. Демо: `python demo_1.py`, `python demo_2.py`.
Перевірки — звичайні `assert` у `pytest` (≥3 на задачу). Окремий
`test_principles.py` стежить, щоб docstring класів називав принцип.

| Задача | Принцип | Код | Тести |
|---|---|---|---|
| 12.1 | Information Expert | `order.py` | `test_order.py` |
| 12.2 | Creator | `course.py` | `test_course.py` |
| 12.3 | Controller | `todo.py`, `todo_controller.py` | `test_todo.py` |
| 12.4 | Low Coupling | `shipping.py` | `test_shipping.py` |
| 12.5 | High Cohesion | `tools.py` | `test_tools.py` |
| 12.6 | Polymorphism | `tickets.py` | `test_tickets.py` |
| 12.7 | Pure Fabrication | `invoices.py` | `test_invoices.py` |
| 12.8 | Indirection | `chat.py` | `test_chat.py` |
| 12.9 | Protected Variations | `money.py`, `rates.py` | `test_money.py` |
| 12.10 | усі разом | `pricing.py`, `cinema.py`, `booking_repository.py`, `booking_controller.py` | `test_cinema.py` |

Таблиця «відповідальність → клас → принцип» для 12.10 — коментар
на початку `booking_controller.py`.

## Рішення

- 12.1: у `Product` немає геттера ціни — він сам рахує `cost_of(qty)`;
  зовнішнього «калькулятора» немає.
- 12.5: класи `Stats`, `TextTools`, `Calendar` описані одним реченням
  без сполучника «і» (перевіряє тест); принцип названо в docstring модуля,
  щоб не порушити цю вимогу. `Helper` не залишено (мертвий код).
- 12.6: «Child (50 %)» і «Senior (70 %)» прочитано як частку базової
  ціни (дитина платить 50 %, пільговий 70 %). Якщо треба знижку 70 %,
  змініть константу `SENIOR_RATE` на 0.3. `Group(size)` — нове
  правило ціни без змін `total`.
- 12.3: `run_ui(controller, lines, write=print)` лише передає рядки
  контролеру; помилки команд контролер повертає текстом.
- 12.8: користувачі не зберігають посилань один на одного, лише на
  кімнату; кімната передає ім'я відправника, а не об'єкт.
- 12.9: `CachedRates.source_calls` рахує звернення до справжнього
  джерела; клієнтський код однаковий для обох провайдерів.
- 12.10: помилки місця (`SeatError`) контролер перетворює на
  `{"ok": False, "error": ...}`; успіх — `{"ok": True, "booking_id", "price"}`.
