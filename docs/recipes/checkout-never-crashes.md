# Recipe: Checkout flow with Chrono rewind

**Use when:** A checkout script may fail mid-run and you must preserve cart/session payload across Lazarus retries.

---

## Ingredients

- `checkout.js` (may contain fixable bugs)
- `session/cart.json` — Chrono context

---

## Step 1: Define context

`session/cart.json`:

```json
{
  "cart": [
    { "sku": "WIDGET-A", "qty": 2, "price": 24.99 }
  ],
  "user_id": "usr_8821",
  "total": 49.98,
  "transaction_id": "txn_pending_001",
  "state": "payment_authorizing"
}
```

---

## Step 2: Checkout script (example)

```javascript
// checkout.js
console.log("Starting checkout...");

// Bug: undeclared variable — Lazarus will heal
const tax = subtotal * 0.08;

console.log("Tax:", tax);
console.log("Checkout step complete.");
```

---

## Step 3: Run with Chrono

```powershell
py main.py checkout.js --context session\cart.json
```

**Expected log sequence:**

1. `[U.T.A.H. CHRONO] Capturing memory state...`
2. Failure → Lazarus heal
3. `[U.T.A.H. CHRONO] Reverting memory to previous stable checkpoint...`
4. Success on retry → `[U.T.A.H. CHRONO]` cleared on success

---

## Step 4: Immortal API (microservice style)

```javascript
// POST /api/v1/immortal
{
  "code": "const total = subtotal + tax; console.log(total);",
  "context": {
    "cart": ["item-1"],
    "transaction_id": "txn_99",
    "total": 120.0
  }
}
```

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/immortal `
  -H "Content-Type: application/json" `
  -d "@immortal_request.json"
```

---

## Production wiring

| Layer | Responsibility |
|-------|----------------|
| U.T.A.H. Chrono | Rewind orchestration dict on heal path |
| Your Redis/DB | Source of truth for cart the UI displays |
| Your app | After success, commit txn; on final failure, alert ops |

Chrono **complements** your database—it does not replace transactional ACID guarantees.

---

[Tutorial 4](../tutorials/04-chrono-snapshots.md) · [For CTOs](../for-ctos.md)
