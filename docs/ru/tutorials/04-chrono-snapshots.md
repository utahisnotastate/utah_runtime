# Урок 4: Снимки Chrono-State

**Время:** 10 минут  
**Цель:** Сохранять и восстанавливать context при сбое и исцелении.

---

## Что хранится

JSON-совместимый **словарь Python** через `--context`:

- позиции корзины
- id пользователя
- id транзакции
- суммы, флаги

Это **не** полный снимок кучи JavaScript.

---

## Шаг 1: Файл context

`examples/context_checkout.json`:

```json
{
  "cart": ["widget_a", "widget_b"],
  "user_id": "user_23",
  "total": 149.99,
  "transaction_id": "txn_omega_001"
}
```

---

## Шаг 2: Запуск со context

Восстановите сломанный `broken_reference.js` при необходимости.

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

Ищите:

```text
[U.T.A.H. CHRONO] Reverting memory to previous stable checkpoint...
Code healed. Memory restored. Resuming execution (context keys: ...)
```

---

## Шаг 3: Где лежат снимки

| ОС | Путь |
|----|------|
| Windows | `%TEMP%\utah_snapshots\<session>.state` |
| Linux/macOS | `/tmp/utah_snapshots/` |

Формат **pickle** — не редактировать вручную.

---

## Шаг 4: Из Python

```python
from core.chrono_snapshot import ChronoSnapshot

chrono = ChronoSnapshot("my_session")
chrono.capture_state({"cart": ["a"]})
restored = chrono.rewind_state()
chrono.clear_snapshot()
```

---

## Шаг 5: Immortal API

```json
POST /api/v1/immortal
{
  "code": "...",
  "context": { "cart": ["sku-1"], "transaction_id": "txn-99" }
}
```

---

## Совет для продакшена

Синхронизируйте Chrono с **реальным** session store (Redis/БД).

---

## Дальше

[Урок 5: API](05-api-deployment.md)
