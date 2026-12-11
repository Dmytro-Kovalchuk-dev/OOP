# Лабораторна 13. Патерни проєктування

Тести: `python -m pytest -q`. Демо: `python demo_1.py`, `python demo_2.py`.
У кожному тестовому файлі є тест «розширення без зміни існуючого коду»
(новий вид, рецепт, декоратор, спостерігач, команда, стан тощо).

| Задача | Патерн | Код | Тести |
|---|---|---|---|
| 13.1 | Singleton | `config.py` | `test_config.py` |
| 13.2 | Factory | `shapes.py`, `shape_factory.py` | `test_shape_factory.py` |
| 13.3 | Builder | `pizza.py` | `test_pizza.py` |
| 13.4 | Adapter | `legacy_lib.py` (чужий код), `adapters.py` | `test_adapters.py` |
| 13.5 | Decorator | `beverages.py` | `test_beverages.py` |
| 13.6 | Strategy | `sort_strategies.py`, `counting.py`, `sorter.py` | `test_sorting.py` |
| 13.7 | Observer | `stock.py`, `observers.py` | `test_stock.py` |
| 13.8 | Command | `history.py`, `editor.py` | `test_editor.py` |
| 13.9 | State | `states.py`, `order_state.py` | `test_order_state.py` |
| 13.10 | Factory + Observer + Strategy + Decorator + Command | `shop_products.py`, `shop_cart.py`, `shop_pricing.py`, `shop_commands.py`, `history.py` | `test_shop.py`, `test_shop_history.py` |

## Рішення

- 13.1: `AppConfig` — свідомий виняток із правила «без глобального
  стану»; `reset()` очищає значення, але екземпляр лишається той самий.
  Абстракції тут немає, бо Singleton — це один конкретний об'єкт.
- 13.2: реєстр у кожної фабрики свій; `register` відхиляє дублікати.
- 13.3: після `build()` білдер скидається й готовий до нової піци.
- 13.4: `legacy_lib.py` імітує чужий код і не змінюється.
- 13.6: `CountingStrategy` — «стратегія-декоратор»: підміняє значення
  обгорткою з лічильником `<`, тож алгоритми не змінювались (вони
  порівнюють лише через `<`).
- 13.8 і 13.10 діляться одним `history.py` (`Command`, `History`):
  команди отримують отримувача в `execute(receiver)` / `undo(receiver)`.
- 13.9: стани — окремі класи; перехід повертає наступний стан.
  `Order(state)` дозволяє підставити власний стан у тестах.
- 13.10: порожній кошик коштує 0 навіть із пакуванням; `GiftWrap`
  огортає будь-яку знижку.
