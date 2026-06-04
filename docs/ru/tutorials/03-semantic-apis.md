# Урок 3: Семантические API (без NPM)

**Время:** 15 минут  
**Цель:** Вызывать внешние API через `Utah.Service.action` без установки SDK.

---

## Шаг 1: Пример

`examples/semantic_stripe.js`:

```javascript
async function checkout() {
  const result = await Utah.Stripe.charge({ amount: 500, currency: "usd" });
  console.log("Semantic call bridged:", JSON.stringify(result));
}
checkout();
```

---

## Шаг 2: Dry-run (без ключа)

```powershell
py main.py examples\semantic_stripe.js
```

Ответ **simulated** — реальных списаний нет.

---

## Шаг 3: Live (только test key)

```powershell
$env:UTAH_API_KEY = "sk_test_ВАШ_КЛЮЧ"
py main.py examples\semantic_stripe.js
```

---

## Шаг 4: Как это устроено

1. `SemanticBinder` находит `Utah.Stripe.charge(...)`.
2. Замена на `utah_internal_call(...)`.
3. Shim с кэшированным JSON.
4. Node выполняет `.utah_exec_*`.

---

## Шаг 5: HTTP Gateway

```powershell
uvicorn api:app --reload --port 8080
```

```powershell
curl -X POST http://localhost:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_..." `
  -d '{"service":"Stripe","action":"charge","payload":{"amount":500}}'
```

---

## Реестр

| Сервис | Действия |
|--------|----------|
| Stripe | `charge` |
| Twilio | `sendSMS` |
| SendGrid | `sendSMS` |

Расширение: [рецепт](../recipes/add-api-to-registry.md).

---

## Дальше

[Урок 4: Chrono-State](04-chrono-snapshots.md)
