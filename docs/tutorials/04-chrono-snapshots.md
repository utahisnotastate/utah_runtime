# Tutorial 4: Chrono-State snapshots

**Time:** 10 minutes  
**Goal:** Preserve and restore execution context when a run fails and heals.

---

## What Chrono-State stores

A JSON-compatible **Python dictionary** you pass via `--context`:

- Shopping cart items  
- User id  
- Transaction id  
- Totals, flags, etc.

It does **not** snapshot the entire JavaScript heap—it snapshots **your** orchestration payload.

---

## Step 1: Inspect the context file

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

## Step 2: Run broken script with context

Restore `examples/broken_reference.js` to the broken version if needed:

```javascript
console.log("Before heal");
result = multiplier * 2;
```

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

Look for:

```text
[U.T.A.H. CHRONO] Capturing memory state for session ...
[U.T.A.H. CHRONO] Reverting memory to previous stable checkpoint...
[U.T.A.H. ORCHESTRATOR] Code healed. Memory restored. Resuming execution (context keys: ['cart', 'user_id', 'total', 'transaction_id'])
```

---

## Step 3: Where snapshots live

| OS | Path |
|----|------|
| Windows | `%TEMP%\utah_snapshots\<session_id>.state` |
| Linux/macOS | `/tmp/utah_snapshots/<session_id>.state` |

Files are **pickle** binaries—do not edit by hand.

---

## Step 4: Programmatic use

```python
from core.chrono_snapshot import ChronoSnapshot

chrono = ChronoSnapshot("my_session")
chrono.capture_state({"cart": ["a"]})
restored = chrono.rewind_state()
chrono.clear_snapshot()
```

---

## Step 5: Immortal API

Combines transmute + default checkout context:

```json
POST /api/v1/immortal
{
  "code": "function pay() { total = 5 * 5 return total }",
  "context": { "cart": ["sku-1"], "transaction_id": "txn-99" }
}
```

---

## Exercise

Mutate context in a test script: capture `{"count": 1}`, simulate failure, confirm `rewind_state()` returns `count: 1` not a corrupted value. See `tests/test_chrono_snapshot.py`.

---

## Production tip

Mirror Chrono context with your **real** session store (Redis/DB) so rewind aligns with what the user sees.

---

## Next

[Tutorial 5: Deploy the API](05-api-deployment.md)
