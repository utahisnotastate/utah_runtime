# 教程 5：部署 API

**目标：** 本地运行 FastAPI 并调用三个产品端点。

## 启动

```powershell
uvicorn api:app --reload --host 127.0.0.1 --port 8080
```

浏览器打开 http://127.0.0.1:8080/docs

## Health

```powershell
curl http://127.0.0.1:8080/health
```

## Transmute

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/transmute `
  -H "Content-Type: application/json" `
  -d "{\"code\": \"function f() { total = 5 * 5 return total }\"}"
```

| 字段 | 含义 |
|------|------|
| `status` | `ok` / `healed` / `failed` |
| `iterations` | Lazarus 修复次数 |
| `healed_code` | 最终源码 |

## Gateway

需头 `X-Utah-Api-Key`。

## Immortal

请求体可带 `context`（结账默认可自动生成）。

## Docker 草图

```dockerfile
FROM python:3.12-slim
RUN apt-get update && apt-get install -y nodejs && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8080"]
```

上线前：TLS、鉴权、transmute 限流。

## 完成

[食谱](../recipes/README.md)
