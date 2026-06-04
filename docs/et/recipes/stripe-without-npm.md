# Retsept: Stripe ilma NPM-ita

```javascript
const result = await Utah.Stripe.charge({ amount: 500, currency: "usd" });
```

```powershell
py main.py checkout.js
$env:UTAH_API_KEY = "sk_test_..."
py main.py checkout.js
```

Gateway: `POST /api/v1/gateway` + `X-Utah-Api-Key`.

[Õpetus 3](../tutorials/03-semantic-apis.md)
