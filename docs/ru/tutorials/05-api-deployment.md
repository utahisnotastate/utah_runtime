# Урок 5: Развёртывание API

**Время:** 20 минут  
**Цель:** Локальный FastAPI и все три endpoint.

---

## Шаг 1: Запуск

```powershell
cd c:\code\utah_runtime
py -m pip install -r requirements.txt
uvicorn api:app --reload --host 127.0.0.1 --port 8080
```

http://127.0.0.1:8080/docs

---

## Шаг 2: Health

```powershell
curl http://127.0.0.1:8080/health
```

---

## Шаг 3: Transmute

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/transmute `
  -H "Content-Type: application/json" `
  -d "{\"code\": \"function f() { total = 5 * 5 return total }\"}"
```

| Поле | Значение |
|------|----------|
| `status` | `ok`, `healed`, `failed` |
| `iterations` | Число патчей Lazarus |
| `healed_code` | Итоговый текст |

---

## Шаг 4: Gateway

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_..." `
  -d "{\"service\":\"Stripe\",\"action\":\"charge\",\"payload\":{\"amount\":500}}"
```

---

## Шаг 5: Immortal

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/immortal `
  -H "Content-Type: application/json" `
  -d "{\"code\":\"console.log(1)\",\"context\":{\"transaction_id\":\"t-1\"}}"
```

---

## Шаг 6: Docker (скетч)

```dockerfile
FROM python:3.12-slim
RUN apt-get update && apt-get install -y nodejs && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8080"]
```

---

## Безопасность перед публикацией

- [ ] TLS на балансировщике
- [ ] Аутентификация API
- [ ] Rate limit на transmute

---

## Готово

- [Рецепты](../recipes/README.md)
- [Миграция](../migrating-from-node.md)
