# Лабораторна 8. Композиція та агрегація

Запуск тестів: `python -m pytest -q`. Демо: `python demo_1.py`,
`python demo_2.py`. Потрібен лише Python 3.9+ і `pytest`.

| Задача | Зв'язок | Код | Тести |
|---|---|---|---|
| 8.1 Car / Engine | композиція | `car.py` | `test_car.py` |
| 8.2 Computer | композиція | `computer.py` | `test_computer.py` |
| 8.3 Library / Book / Reader | агрегація | `library.py` | `test_library.py` |
| 8.4 Employee / Team | агрегація (багато до багатьох) | `team.py` | `test_team.py` |
| 8.5 Order / OrderLine | композиція | `orders.py` | `test_orders.py` |
| 8.6 Stack | делегування (містить list) | `stack.py` | `test_stack.py` |
| 8.7 Transport / Notifier | впровадження залежностей | `notifications.py` | `test_notifications.py` |
| 8.8 Entity + компоненти | композиція | `components.py`, `entities.py` | `test_entities.py` |
| 8.9 File / Folder | рекурсивна композиція | `fs_nodes.py`, `filesystem.py` | `test_filesystem.py` |
| 8.10 Playlist / Song | агрегація, копіювання | `playlist.py` | `test_playlist.py` |

## Ключові рішення

- **Композиція:** «ціле» саме створює частини (`Car` — `Engine`,
  `Computer` — деталі за описами, `Order` — рядки, `Folder` — вузли,
  конструктори `Orc`/`Tower`/`Rock` — компоненти). Частини не
  передаються ззовні, а назовні віддаються лише незмінні об'єкти
  або кортежі.
- **Агрегація:** об'єкти створюються поза «цілим» і живуть без нього
  (тест із `weakref` + `gc.collect()` у `test_library.py`).
- **Захист стану:** лише властивості без сеттерів, кортежі замість
  списків, службові `_join`/`_leave` у `Employee`.
- **8.3:** якщо книг з однаковою назвою кілька, `borrow` бере першу.
- **8.5:** товари рівні, якщо збігаються назва і ціна; рядки незмінні,
  при об'єднанні замінюються новим `OrderLine`.
- **8.7:** `SmtpTransport` у тесті підміняється через `monkeypatch`,
  мережі не потрібно.
- **8.8:** `attack` кидає `TypeError`, якщо немає потрібного компонента.
- **8.9:** `find` шукає і файли, і папки; повертає перший збіг.
- **8.10:** `Playlist` — агрегація, тому `shallow_copy` ділить пісні з
  оригіналом, `deep_copy` створює копії `Song`.
- Файл `filesystem.py` розбито на два через ліміт 100 рядків.
