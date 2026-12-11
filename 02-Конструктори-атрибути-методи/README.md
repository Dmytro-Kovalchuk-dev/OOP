# Лабораторна 02. Конструктори, атрибути, методи

Python 3, тести на `pytest`.

| Задача | Клас | Код | Тести |
|--------|------|-----|-------|
| 2.1 | `Employee` | `employee.py` | `test_employee.py` |
| 2.2 | `Temperature` | `temperature.py` | `test_temperature.py` |
| 2.3 | `Date` | `date.py` | `test_date.py` |
| 2.4 | `MathUtils` | `math_utils.py` | `test_math_utils.py` |
| 2.5 | `Config` | `config.py` | `test_config.py` |
| 2.6 | `Ticket` | `ticket.py` | `test_ticket.py` |
| 2.7 | `Money` | `money.py` | `test_money.py` |
| 2.8 | `Person` | `person.py` | `test_person.py` |
| 2.9 | `Pizza` | `pizza.py` | `test_pizza.py` |
| 2.10 | `Registry` | `registry.py` | `test_registry.py` |

`validators.py` — спільні перевірки вхідних даних (щоб не дублювати код).

## Запуск

```
pip install pytest
pytest                # усі тести
python employee.py    # демонстрація (так само для решти файлів)
```

## Рішення щодо неоднозначних місць

- Некоректний тип → `TypeError`, некоректне значення → `ValueError`.
  `bool` числом не вважається.
- Усі екземплярні атрибути створюються в `__init__`; атрибути класу
  (`Employee.count`, `Ticket._created`, `Config.defaults`,
  `Registry._instances`) оголошені в тілі класу, як того вимагає умова.
- `Employee`: невдале створення (некоректні дані) не збільшує `count`.
- `Temperature`: нижче -273.15 °C — `ValueError`.
- `Date`: рік ≥ 1, формат рядка строго `РРРР-ММ-ДД`.
- `MathUtils`: `fibonacci(0) = 0`, `factorial(0) = 1`, `gcd(0, 0) = 0`;
  від'ємні `n` для факторіала й Фібоначчі — `ValueError`.
- `Config.get` для невідомого ключа кидає `KeyError`.
- `Money`: сума не від'ємна; `from_float` округлює half-up до копійки,
  `from_string` приймає не більше двох знаків після крапки.
- `Pizza`: допустимі розміри 25/30/35/40 см (базова ціна 120/150/180/210),
  добавка коштує 10. Ціни умова не задає, тому це моє припущення.
- `Registry.find` повертає перший збіг або `None`; `all()` — копію списку.
- `MathUtils` не створює об'єктів, тому демонстрація — це виклики методів.
