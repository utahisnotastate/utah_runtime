# Oppaus 3: Semanttiset API:t

```powershell
py main.py examples\semantic_stripe.js
```

Ilman `UTAH_API_KEY` → `simulated`.

```powershell
$env:UTAH_API_KEY = "sk_test_..."
py main.py examples\semantic_stripe.js
```

Gateway:

```powershell
uvicorn api:app --reload --port 8080
curl -X POST http://localhost:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_..." `
  -d '{"service":"Stripe","action":"charge","payload":{"amount":500}}'
```

Rekisteri: Stripe `charge`, Twilio `sendSMS`, SendGrid `sendSMS`.

[Oppaus 4](04-chrono-snapshots.md)
