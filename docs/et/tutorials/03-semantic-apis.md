# Õpetus 3: Semantilised API-d (ilma NPM-ita)

**Aeg:** 15 min

## Näide

`examples/semantic_stripe.js` — `Utah.Stripe.charge`.

## Dry-run

```powershell
py main.py examples\semantic_stripe.js
```

`status: "simulated"` — päris makseid pole.

## Live (ainult test võti)

```powershell
$env:UTAH_API_KEY = "sk_test_..."
py main.py examples\semantic_stripe.js
```

## Gateway

```powershell
uvicorn api:app --reload --port 8080
```

```powershell
curl -X POST http://localhost:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_..." `
  -d '{"service":"Stripe","action":"charge","payload":{"amount":500}}'
```

## Register

Stripe `charge`, Twilio `sendSMS`, SendGrid `sendSMS`.

[Retsept](../recipes/add-api-to-registry.md).

## Edasi

[Õpetus 4](04-chrono-snapshots.md)
