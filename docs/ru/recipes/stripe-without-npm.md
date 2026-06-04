# Рецепт: Платёж Stripe без NPM

**Когда:** Нужен charge (или тест) без `npm install stripe`.

---

## checkout.js

```javascript
async function main() {
  const result = await Utah.Stripe.charge({ amount: 500, currency: "usd" });
  console.log(JSON.stringify(result, null, 2));
}
main();
```

---

## Симуляция

```powershell
py main.py checkout.js
```

`status: "simulated"`.

---

## Test key

```powershell
$env:UTAH_API_KEY = "sk_test_51..."
py main.py checkout.js
```

---

## Только Gateway

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_51..." `
  -d "{\"service\":\"Stripe\",\"action\":\"charge\",\"payload\":{\"amount\":500,\"currency\":\"usd\"}}"
```

---

## Сравнение

| NPM | U.T.A.H. |
|-----|----------|
| `npm install stripe` | Не нужно |
| `require("stripe")(key)` | `UTAH_API_KEY` |
| `stripe.charges.create` | `Utah.Stripe.charge` |

---

[Урок 3](../tutorials/03-semantic-apis.md)
