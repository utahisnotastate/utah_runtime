# Recipe: Stripe charge without NPM

**Use when:** You want to charge (or test charging) without `npm install stripe`.

---

## Ingredients

- U.T.A.H. installed
- Stripe **test** secret key
- `checkout.js`

---

## Step 1: Write intent-based code

```javascript
// checkout.js
async function main() {
  const payload = { amount: 500, currency: "usd" };
  const result = await Utah.Stripe.charge(payload);
  console.log(JSON.stringify(result, null, 2));
}
main();
```

---

## Step 2: Simulated run (no key)

```powershell
py main.py checkout.js
```

**Expected result:** Console JSON includes `"status":"simulated"` and a message that `UTAH_API_KEY` is required for live calls.

---

## Step 3: Live test key

```powershell
$env:UTAH_API_KEY = "sk_test_51..."
py main.py checkout.js
```

Or:

```powershell
py main.py checkout.js --api-key sk_test_51...
```

**Expected result:** Stripe API JSON on success, or binder `error` payload with HTTP code on failure (bad key, wrong mode, etc.).

---

## Step 4: Gateway-only (no JS file)

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_51..." `
  -d "{\"service\":\"Stripe\",\"action\":\"charge\",\"payload\":{\"amount\":500,\"currency\":\"usd\"}}"
```

---

## NPM comparison

| NPM | U.T.A.H. |
|-----|----------|
| `npm install stripe` | None |
| `require("stripe")(key)` | `UTAH_API_KEY` env |
| `stripe.charges.create(...)` | `Utah.Stripe.charge(...)` |

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| HTTP 401 | Invalid or live key in test mode |
| Service not recognized | Typo: `Utah.Stripe.charge` (case-sensitive service name) |

[Tutorial 3](../tutorials/03-semantic-apis.md)
