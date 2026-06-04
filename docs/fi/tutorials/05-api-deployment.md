# Oppaus 5: API käyttöönotto

```powershell
uvicorn api:app --reload --host 127.0.0.1 --port 8080
```

http://127.0.0.1:8080/docs

## Transmute

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/transmute `
  -H "Content-Type: application/json" `
  -d "{\"code\": \"function f() { total = 5 * 5 return total }\"}"
```

## Gateway

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_..." `
  -d "{\"service\":\"Stripe\",\"action\":\"charge\",\"payload\":{\"amount\":500}}"
```

## Immortal

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/immortal `
  -H "Content-Type: application/json" `
  -d "{\"code\":\"console.log(1)\",\"context\":{\"transaction_id\":\"t-1\"}}"
```

## Docker

```dockerfile
FROM python:3.12-slim
RUN apt-get update && apt-get install -y nodejs
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8080"]
```

Turvallisuus: TLS, auth, rate limit.

[Reseptit](../recipes/README.md)
