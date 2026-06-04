# 食谱：不用 NPM 调用 Stripe

**何时使用：** 需要 charge 或测试支付流程，不想 `npm install stripe`。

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

## 模拟模式

```powershell
py main.py checkout.js
```

**预期结果：** 输出含 `"status":"simulated"`。

---

## 测试密钥

```powershell
$env:UTAH_API_KEY = "sk_test_..."
py main.py checkout.js
```

**预期结果：** Stripe API 响应或 HTTP 错误信息（密钥无效时为 error JSON）。

---

## 仅 Gateway

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_..." `
  -d "{\"service\":\"Stripe\",\"action\":\"charge\",\"payload\":{\"amount\":500,\"currency\":\"usd\"}}"
```

[教程 3](../tutorials/03-semantic-apis.md)
