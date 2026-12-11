# Лабораторна 05. Успадкування

Python 3, тести на `pytest`.

| Задача | Ієрархія | Код | Тести |
|--------|----------|-----|-------|
| 5.1 | `Animal` → `Dog`, `Cat`, `Cow` | `animals.py` | `test_animals.py` |
| 5.2 | `Vehicle` → `Car`, `Bike`, `Truck` | `vehicles.py` | `test_vehicles.py` |
| 5.3 | `Employee` → `Manager`, `Developer` | `employees.py` | `test_employees.py` |
| 5.4 | `Shape` → `Rectangle` → `Square` | `shapes.py` | `test_shapes.py` |
| 5.5 | `Account` → `SavingsAccount`, `CheckingAccount` | `accounts.py` | `test_accounts.py` |
| 5.6 | `Person` → `Student`, `Teacher` | `people.py` | `test_people.py` |
| 5.7 | `Flyer`, `Swimmer`, `Walker` → `Duck` | `movers.py` | `test_movers.py` |
| 5.8 | `ReprMixin`, `EqMixin` → `Point`, `Book` | `mixins.py` | `test_mixins.py` |
| 5.9 | `Stack` → `LimitedStack`, `CountingStack` | `stacks.py` | `test_stacks.py` |
| 5.10 | `Item` → `Weapon`, `Potion`, `Armor`; `Inventory` | `items.py`, `inventory.py` | `test_items.py`, `test_inventory.py` |

`validators.py` — спільні перевірки вхідних даних. Ієрархію з кількох
малих класів тримаю в одному модулі (так читається як одне ціле); у задачі
5.10 її розділено на два файли, щоб не перевищити 100 рядків.

## Запуск

```
pip install pytest
pytest                # усі тести
python animals.py     # демонстрація (так само для решти файлів)
```

## Рішення щодо неоднозначних місць

- Усі нащадки викликають `super().__init__(...)`. Там, де умова не задає
  власних даних (`Dog`, `Cat`, `Cow`, `Car`, `Bike`), я додав невеликі
  доменні атрибути (порода, колір, надій, двері, передачі), щоб у
  конструкторі нащадка було що додати до атрибутів предка.
- Розширення методів через `super().method()`: `Dog.intro`,
  `Vehicle.describe` у всіх нащадках, `Manager.pay`, `Developer.pay`,
  `Square.describe`, `Student.info`, `Teacher.info`, `Weapon.describe` тощо.
- `CheckingAccount.withdraw` перевизначає метод повністю, без `super()`:
  правило предка («не більше за баланс») тут навмисно інше (баланс + ліміт).
- `Shape.area()` кидає `NotImplementedError`, бо абстрактні класи
  з'являються лише в розділі 7. Сторони `Rectangle` — лише для читання, щоб
  `Square` не міг стати неквадратним (принцип підстановки Лісков).
- 5.7: спільний предок `Mover.move()` повертає `[]` і завершує ланцюжок
  `super()`; кожен із `Flyer`, `Swimmer`, `Walker` додає свій спосіб
  пересування перед результатом наступного класу в MRO. Порядок
  `Duck.__mro__`: `Duck, Flyer, Swimmer, Walker, Mover, object`.
- 5.8: `EqMixin` вважає рівними об'єкти лише одного класу з однаковими
  атрибутами; об'єкти нехешовані, бо змінювані.
- 5.9: `CountingStack` рахує всі виклики `push`, зокрема й невдалі.
  `LimitedStack` при переповненні кидає власний `StackFullError`.
- `total_payroll` і `Inventory.add` відхиляють об'єкти не того типу
  (`TypeError`); `students_only` просто пропускає всі, що не `Student`.
- Помилки: некоректне значення — `ValueError`, некоректний тип — `TypeError`.
