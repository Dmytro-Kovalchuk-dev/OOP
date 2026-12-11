# Лабораторна 06. Поліморфізм

Python 3, тести на `pytest`.

| Задача | Що демонструє | Код | Тести |
|--------|---------------|-----|-------|
| 6.1 | `Shape` → `Circle`, `Rectangle`, `Triangle`; `total_area`, `largest`, `sorted_by_area` | `shapes.py` | `test_shapes.py` |
| 6.2 | `Notifier` → `EmailNotifier`, `SmsNotifier`, `PushNotifier`; `broadcast` | `notifiers.py` | `test_notifiers.py` |
| 6.3 | duck typing: `Duck`, `Robot`, `Person`; `chorus` | `duck_typing.py` | `test_duck_typing.py` |
| 6.4 | `Card`, `PayPal`, `Crypto`; `cheapest` | `payments.py` | `test_payments.py` |
| 6.5 | форматувальники та `Pipeline` | `formatters.py` | `test_formatters.py` |
| 6.6 | `singledispatch`: `describe`, `Calculator.add` | `dispatch.py` | `test_dispatch.py` |
| 6.7 | `Song`, `Podcast`, `Video`; `MediaQueue` | `media.py` | `test_media.py` |
| 6.8 | `largest(items, key)`, `TypedList` | `generic.py`, `typed_list.py` | `test_generic.py`, `test_typed_list.py` |
| 6.9 | `PlainText`, `Markdown`, `Html` | `elements.py`, `documents.py` | `test_documents.py` |
| 6.10 | `Warrior`, `Mage`, `Archer`; `battle` | `characters.py` | `test_characters.py` |

`validators.py` — спільні перевірки вхідних даних. `test_no_type_checks.py` —
мета-тест: він розбирає код модулів і перевіряє, що ніде немає порівнянь
виду `type(x) == ...` (вимога 1 лабораторної).

## Запуск

```
pip install pytest
pytest                 # усі тести
python shapes.py       # демонстрація (так само для решти файлів)
```

## Рішення щодо неоднозначних місць

- Помилки: некоректне значення — `ValueError`, некоректний тип — `TypeError`.
  `bool` числом не вважається.
- Базові класи (`Shape`, `Notifier`, `PaymentMethod` тощо) кидають
  `NotImplementedError`: абстрактні класи з'являються лише в розділі 7.
- Де потрібна спільна перевірка вхідних даних, використано шаблонний метод:
  публічний метод (`send`, `pay`, `format`) перевіряє дані й викликає
  захищений `_compose`, `_fee`, `_apply`, який перевизначають нащадки.
- 6.1: `largest` на порожньому списку кидає `ValueError`; трикутник має
  задовольняти строгу нерівність трикутника.
- 6.3: об'єкт, чий `quote` не є викликаним (наприклад, рядок), пропускається.
- 6.4: комісія округлюється до копійки; `cheapest` порівнює комісії з
  `pay()` і при рівності бере перший метод.
- 6.5: `Pipeline` сам є форматувальником, тому конвеєри вкладаються.
  `CensorFormatter` маскує лише цілі слова, без урахування регістру.
- 6.6: `bool` зареєстровано окремо, інакше `describe(True)` описало б його
  як ціле число. `Calculator.add` приймає лише числа й рядки; змішані
  типи, `bool`, списки тощо — `TypeError`; без аргументів — `ValueError`.
- 6.7: тривалість — у секундах; `MediaQueue.add` приймає лише `Media`.
- 6.8: `largest` використовує лише `<`, тож працює з класами, що мають
  тільки `__lt__`; порожня колекція — `ValueError`. `TypedList` перевіряє
  через `isinstance`, тому підкласи (зокрема `bool` для `int`) дозволені;
  `extend` або додає все, або нічого.
- 6.9: елементи документа викликають метод формату (`heading`, `paragraph`,
  `bullet_list`) — так один набір елементів виводиться в різних форматах
  без жодних перевірок типу. `render` приймає й власні об'єкти з `accept()`.
- 6.10: кубик — функція без аргументів, що повертає число 0..1; кидок
  менший за 0.25 — промах. `battle` змінює ману магів і зупиняється з
  `RuntimeError`, якщо ворога не знищено за `max_rounds` (за замовчуванням
  1000) раундів; `hp = 0` потребує 0 раундів.
