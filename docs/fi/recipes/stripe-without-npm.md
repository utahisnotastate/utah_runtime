# Resepti: Stripe ilman NPM

```javascript
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
```

```powershell
py main.py checkout.js
$env:UTAH_API_KEY = "sk_test_..."
py main.py checkout.js
```

`POST /api/v1/gateway` + `X-Utah-Api-Key`.

[Oppaus 3](../tutorials/03-semantic-apis.md)
