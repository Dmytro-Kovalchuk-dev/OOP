# Лабораторна 9. Винятки, контекстні менеджери, контракти

Тести: `python -m pytest -q`. Демо: `python demo_1.py`, `python demo_2.py`.

| Задача | Що зроблено | Код | Тести |
|---|---|---|---|
| 9.1 | `BankError` → `InsufficientFundsError`, `AccountClosedError`; `Account` | `bank.py` | `test_bank.py` |
| 9.2 | `ValidationError`, `validate_user`, `collect_errors` | `validation.py` | `test_validation.py` |
| 9.3 | `ConfigError`, `load_port` (`raise ... from`) | `config.py` | `test_config.py` |
| 9.4 | `retry`, `RetryError` | `retry.py` | `test_retry.py` |
| 9.5 | `Database`, `Transaction` | `transaction.py` | `test_transaction.py` |
| 9.6 | `Resource`, `opened` (`@contextmanager`) | `resources.py` | `test_resources.py` |
| 9.7 | `requires`, `ensures`, `ContractError`, `isqrt`, `Stack` | `contracts.py`, `contracted.py` | `test_contracts.py` |
| 9.8 | `Interval`, `InvariantError` | `interval.py` | `test_interval.py` |
| 9.9 | `Result`, `safe_div`, `parse_int` | `result.py` | `test_result.py` |
| 9.10 | `Repository`, `UserService`, `process_all`, `BatchError` | `layers.py` | `test_layers.py` |

## Рішення

- Кожен виняток має дані як атрибути (`balance`, `needed`, `field`,
  `key`, `errors`, `kind`, `lo`/`hi`, `user_id`, `items` тощо).
- 9.2: `validate_user` кидає першу з `collect_errors`; відсутнє поле
  вважається помилкою; `bool` не є віком.
- 9.3: окрім `KeyError` і `ValueError` перетворюється й `TypeError`
  (`None`, список); `float` і `bool` як порт відхиляються.
- 9.4: ловляться лише вказані винятки, решта летить одразу;
  `RetryError.__cause__` — остання помилка. Пауз між спробами немає.
- 9.5: відкат через `deepcopy`-знімок, словник відновлюється «на місці».
- 9.7: `ensures` отримує `(result, *args, **kwargs)`; у `isqrt`
  власний бінарний пошук (не `math.isqrt`), щоб постумова мала сенс.
- 9.8: усі зміни йдуть через `_replace` — атомарно.
- 9.9: `err` приймає лише винятки, `unwrap` кидає саме його.
- 9.10: `BatchError.errors` — винятки, `items` — відповідні елементи;
  ловиться лише `Exception` (`KeyboardInterrupt` не ковтається).
