# Лабораторна 03. Інкапсуляція та властивості

Python 3, тести на `pytest`.

| Задача | Клас | Код | Тести |
|--------|------|-----|-------|
| 3.1 | `BankAccount` | `bank_account.py` | `test_bank_account.py` |
| 3.2 | `Temperature` | `temperature.py` | `test_temperature.py` |
| 3.3 | `Person` | `person.py` | `test_person.py` |
| 3.4 | `Password` | `password.py` | `test_password.py` |
| 3.5 | `Rectangle` | `rectangle.py` | `test_rectangle.py` |
| 3.6 | `Thermostat` | `thermostat.py` | `test_thermostat.py` |
| 3.7 | `Inventory` | `inventory.py` | `test_inventory.py` |
| 3.8 | `Student` | `student.py` | `test_student.py` |
| 3.9 | `Circle` | `circle.py` | `test_circle.py` |
| 3.10 | `Email` | `email_address.py` | `test_email_address.py` |

`validators.py` — спільні перевірки вхідних даних (щоб не дублювати код).
Файл `Email` названо `email_address.py`, щоб не затінювати модуль `email`
зі стандартної бібліотеки.

## Запуск

```
pip install pytest
pytest                  # усі тести
python bank_account.py  # демонстрація (так само для решти файлів)
```

## Рішення щодо неоднозначних місць

- Некоректне значення → `ValueError`, некоректний тип → `TypeError`.
  `bool` числом не вважається.
- Усі внутрішні дані зберігаються в `_атрибутах`; «лише читання» —
  це `@property` без сеттера (спроба запису дає `AttributeError`).
- Невдала зміна через сеттер не змінює попереднє значення.
- `BankAccount`: `owner` теж лише для читання; зняти більше за баланс —
  `ValueError`; в історії кортежі `("deposit" | "withdraw", сума)`.
- `Temperature`: Фаренгейт не зберігається, а обчислюється з Цельсія.
- `Password`: PBKDF2-HMAC-SHA256 із випадковою сіллю (100 000 ітерацій);
  `set` щоразу генерує нову сіль. `check` не-рядка кидає `TypeError`.
- `Thermostat`: потрібно `min_t < max_t`; початкова ціль теж обмежується.
- `Inventory`: товар із кількістю 0 зі складу прибирається;
  зняти товар, якого немає, — `ValueError`.
- `Student`: `id` — додатне ціле число, оцінки — 0..100.
- `Circle`: повторне присвоєння того самого радіуса кеш не скидає.
- `Email`: рівно одна `@`, непорожній user, у домені мінімум дві
  непорожні частини через крапку, без пробілів усередині.
