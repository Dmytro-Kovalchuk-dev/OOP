# Лабораторна 01. Класи та об'єкти

Python 3, тести на `pytest`.

| Задача | Клас | Код | Тести |
|--------|------|-----|-------|
| 1.1 | `Point` | `point.py` | `test_point.py` |
| 1.2 | `Rectangle` | `rectangle.py` | `test_rectangle.py` |
| 1.3 | `Counter` | `counter.py` | `test_counter.py` |
| 1.4 | `Book` | `book.py` | `test_book.py` |
| 1.5 | `Student` | `student.py` | `test_student.py` |
| 1.6 | `LightSwitch` | `light_switch.py` | `test_light_switch.py` |
| 1.7 | `Stack` | `stack.py` | `test_stack.py` |
| 1.8 | `Product` | `product.py` | `test_product.py` |
| 1.9 | `Car` | `car.py` | `test_car.py` |
| 1.10 | `Library` | `library.py` | `test_library.py` |

`validators.py` — спільні перевірки вхідних даних (щоб не дублювати код).

## Запуск

```
pip install pytest
pytest                # усі тести
python point.py       # демонстрація з трьома незалежними об'єктами
```

## Рішення щодо крайніх випадків

- Некоректний тип даних → `TypeError`, некоректне значення → `ValueError`.
  `bool` числом не вважається.
- `Stack.pop()` і `Stack.peek()` на порожньому стеку повертають `None`.
- `Library.longest()` у порожній бібліотеці повертає `None`.
- `Student.average()` і `best()` без оцінок кидають `ValueError`.
- `Car` починає з порожнім баком; заправка обмежена місткістю бака.
