# 教程 3：语义化 API（无需 NPM）

**目标：** 用 `Utah.Service.action` 代替 SDK 安装。

## 示例

```powershell
py main.py examples\semantic_stripe.js
```

无 `UTAH_API_KEY` 时输出含 `"status":"simulated"`，不会真实扣款。

## 测试密钥（可选）

```powershell
$env:UTAH_API_KEY = "sk_test_..."
py main.py examples\semantic_stripe.js
```

## Gateway HTTP

```powershell
uvicorn api:app --reload --port 8080
curl -X POST http://localhost:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_..." `
  -d '{"service":"Stripe","action":"charge","payload":{"amount":500}}'
```

## 内置服务

Stripe `charge`、Twilio `sendSMS`、SendGrid `sendSMS`。

扩展：[食谱：注册新 API](../recipes/add-api-to-registry.md)

## 下一步

[教程 4](04-chrono-snapshots.md)
