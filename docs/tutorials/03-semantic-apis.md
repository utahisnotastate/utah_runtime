# Tutorial 3: Semantic APIs (no NPM)

**Time:** 15 minutes  
**Goal:** Call external APIs using `Utah.Service.action` instead of installing SDKs.

---

## Step 1: Read the semantic example

`examples/semantic_stripe.js`:

```javascript
async function checkout() {
  const result = await Utah.Stripe.charge({ amount: 500, currency: "usd" });
  console.log("Semantic call bridged:", JSON.stringify(result));
}
checkout();
```

---

## Step 2: Dry-run (no API key)

```powershell
py main.py examples\semantic_stripe.js
```

Without `UTAH_API_KEY`, the binder returns a **simulated** response:

```json
{"status":"simulated","service":"Stripe","action":"charge","message":"Live network call requires UTAH_API_KEY"}
```

This is safe for learning—no real charges.

---

## Step 3: Live mode (optional, real API)

**Warning:** This hits Stripe’s real API. Use a **test** key only.

```powershell
$env:UTAH_API_KEY = "sk_test_YOUR_KEY"
py main.py examples\semantic_stripe.js
```

The engine pre-resolves the call and injects results into the JS shim.

---

## Step 4: How it works (developer view)

1. `SemanticBinder` finds `Utah.Stripe.charge(...)`.
2. Replaces with `utah_internal_call('Stripe', 'charge', ...)`.
3. Prepends shim with cached JSON results.
4. Node runs the bundled `.utah_exec_*` file.

---

## Step 5: HTTP Gateway (multi-tenant)

Start the API:

```powershell
uvicorn api:app --reload --port 8080
```

```powershell
curl -X POST http://localhost:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_YOUR_KEY" `
  -d '{"service":"Stripe","action":"charge","payload":{"amount":500}}'
```

---

## Built-in registry

| Service | Actions |
|---------|---------|
| Stripe | `charge` |
| Twilio | `sendSMS` |
| SendGrid | `sendSMS` |

Extend via [recipe: add API to registry](../recipes/add-api-to-registry.md).

---

## Exercise

Add a log line that calls:

```javascript
await Utah.Twilio.sendSMS({ To: "+10000000000", Body: "test" });
```

Run in dry-run and confirm simulated output.

---

## Next

[Tutorial 4: Chrono-State](04-chrono-snapshots.md)
