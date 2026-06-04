# Рецепт: Checkout с откатом Chrono

**Когда:** Скрипт оплаты может упасть, но корзина и session должны пережить heal.

---

## session/cart.json

```json
{
  "cart": [{ "sku": "WIDGET-A", "qty": 2, "price": 24.99 }],
  "user_id": "usr_8821",
  "total": 49.98,
  "transaction_id": "txn_pending_001",
  "state": "payment_authorizing"
}
```

---

## checkout.js

```javascript
console.log("Starting checkout...");
const tax = subtotal * 0.08;
console.log("Tax:", tax);
```

---

## Запуск

```powershell
py main.py checkout.js --context session\cart.json
```

---

## Immortal API

```json
POST /api/v1/immortal
{
  "code": "const total = subtotal + tax;",
  "context": { "cart": ["item-1"], "transaction_id": "txn_99" }
}
```

---

## Продакшен

| Слой | Роль |
|------|------|
| Chrono | Откат dict при heal |
| Redis/БД | Источник правды для UI |
| Приложение | Commit txn после успеха |

Chrono **дополняет** ACID БД, не заменяет.

---

[Урок 4](../tutorials/04-chrono-snapshots.md)
