# Лабораторна 07. Абстракція та інтерфейси

Python 3, тести на `pytest`.

| Задача | Абстракція → реалізації | Код | Тести |
|--------|-------------------------|-----|-------|
| 7.1 | `Shape(ABC)` → `Rect`, `Circle` | `shapes.py` | `test_shapes.py` |
| 7.2 | `Report(ABC)` → `SalesReport`, `InventoryReport` | `reports.py` | `test_reports.py` |
| 7.3 | `Storage(ABC)` → `MemoryStorage`, `CountingStorage`; `backup` | `storage.py`, `counting_storage.py` | `test_storage.py`, `test_counting_storage.py` |
| 7.4 | `Vehicle(ABC)` → `Car`, `Bicycle`, `Plane` | `vehicles.py` | `test_vehicles.py` |
| 7.5 | `Drawable(Protocol)`; `Circle`, `Label`; `render_all` | `drawing.py` | `test_drawing.py` |
| 7.6 | `Repository(ABC)` → `InMemoryRepository`; `Student` | `repository.py`, `student.py` | `test_repository.py` |
| 7.7 | `Logger(ABC)` → `ListLogger`, `StreamLogger`, `NullLogger`; `OrderService` | `loggers.py`, `orders.py` | `test_loggers.py`, `test_orders.py` |
| 7.8 | `Countdown(Sequence)` | `countdown.py` | `test_countdown.py` |
| 7.9 | `Plugin(ABC)`, `PluginManager` | `plugin.py`, `sample_plugins.py` | `test_plugin.py`, `test_plugin_run.py` |
| 7.10 | `Readable`, `Writable` → `MemoryFile`, `ReadOnlyFile`; `copy` | `files.py` | `test_files.py` |

`validators.py` — спільні перевірки вхідних даних. Задачі, що не вмістилися
у 100 рядків, розділені на два файли (абстракція й реалізації окремо від
клієнтського коду).

## Запуск

```
pip install pytest
pytest                 # усі тести
python shapes.py       # демонстрація (так само для решти файлів)
```

## Рішення щодо неоднозначних місць

- Помилки: некоректне значення — `ValueError`, некоректний тип — `TypeError`.
  Спроба створити абстрактний клас (або клас із нереалізованими абстрактними
  методами) дає `TypeError`; те саме для `Protocol`.
- 7.2: `build()` — шаблонний метод; нащадки реалізують захищені хуки
  `_header()` і `_rows()`, а `_footer()` має значення за замовчуванням.
- 7.3: `delete` неіснуючого ключа, як і `load`, дає `KeyError`.
  `CountingStorage` рахує всі виклики, зокрема й невдалі; `backup`
  повертає кількість скопійованих пар і приймає будь-які `Storage`.
- 7.4: швидкості — константи класів (км/год); час у годинах.
- 7.5: `isinstance` з `runtime_checkable`-протоколом перевіряє лише
  наявність атрибута `draw`, а не те, що він викликається.
- 7.6: `get` і `remove` неіснуючого id дають `KeyError`; `remove` повертає
  видалену сутність; `all()` повертає копію списку.
- 7.7: `log` — абстрактний метод; перевірку рівня (`INFO`, `WARNING`,
  `ERROR`) і тексту робить спільний захищений `_entry`, тож усі реалізації
  (зокрема `NullLogger`) поводяться однаково на некоректних даних.
  `OrderService` логує і відхилені замовлення (`ERROR`, помилка
  передається далі), і успішні (`INFO`).
- 7.8: `Countdown(n)` дає `n, n-1, ..., 1` (для `0` — порожній);
  зрізи не підтримуються (`TypeError`).
- 7.9: `register` повертає клас (тож працює як декоратор), відхиляє не
  класи, не підкласи `Plugin` і абстрактні класи (зокрема сам `Plugin`);
  повторне ім'я — `ValueError`. Плагіни створюються без аргументів.
- 7.10: `copy` спершу перевіряє обидва типи й лише потім читає та пише.
