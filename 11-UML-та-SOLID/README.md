# Лабораторна 11. UML і SOLID

Тести: `python -m pytest -q`. Демо: `python demo.py`.
Діаграми 11.2 і 11.3 — у файлі `розв'язки-діаграми.md` (Mermaid;
перевірено, що обидві діаграми рендеряться).

| Задача | Принцип | Код | Тести |
|---|---|---|---|
| 11.1 | діаграма → код | `library_errors.py`, `library_models.py`, `library.py` | `test_library.py` |
| 11.2, 11.3 | діаграми | `розв'язки-діаграми.md` | — |
| 11.4 | S | `report.py` | `test_report.py` |
| 11.5 | O | `discounts.py`, `employee_discount.py` | `test_discounts.py` |
| 11.6 | L | `shapes.py` | `test_shapes.py` |
| 11.7 | I | `machines.py` | `test_machines.py` |
| 11.8 | D | `order_service.py` | `test_order_service.py` |
| 11.9 | S + O | `salary.py`, `payroll.py` | `test_payroll.py` |
| 11.10 | S O L I D | `registration.py`, `registration_service.py` | `test_registration.py` |

`legacy.py` — вихідний «поганий» код із завдань. Це еталон лише для
тестів: вони доводять, що нова поведінка збігається зі старою
(11.4, 11.5, 11.9) і що старий дизайн ламався (11.6).

## Рішення

- 11.1: `Book` має приватний `_available`; `Loan` створює лише
  `Library` (композиція, журнал `loans()`). Помилки: `BookNotFoundError`,
  `BookUnavailableError`, `MemberNotRegisteredError` (база `LibraryError`).
- 11.5: «розширення без змін» — `EmployeeDiscount` у новому файлі, а
  таблицю «тип → знижка» передають у `PriceCalculator` (глобального
  реєстру немає).
- 11.6: `Square` більше не нащадок `Rectangle`; обидві фігури незмінні й
  мають спільний `Shape`. `stretch` приймає лише `Rectangle`.
- 11.7: методи названо як у завданні (`print`, `scan`, `fax`).
- 11.9, 11.10: нові посади й правила додаються в таблицю/список без
  зміни `Payroll` та `RegistrationService` (є тести з новими класами).
