# Tutorial 5: Deploy the API

**Time:** 20 minutes  
**Goal:** Run the FastAPI service locally and call all three product endpoints.

---

## Step 1: Install and start

```powershell
cd c:\code\utah_runtime
py -m pip install -r requirements.txt
uvicorn api:app --reload --host 127.0.0.1 --port 8080
```

Open: http://127.0.0.1:8080/docs

---

## Step 2: Health check

```powershell
curl http://127.0.0.1:8080/health
```

```json
{
  "status": "ok",
  "service": "utah-runtime-api",
  "features": ["transmute", "gateway", "immortal"]
}
```

---

## Step 3: Transmute API

Heal broken JavaScript in memory (no file path needed):

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/transmute `
  -H "Content-Type: application/json" `
  -d "{\"code\": \"function f() { total = 5 * 5 return total }\"}"
```

Response fields:

| Field | Meaning |
|-------|---------|
| `status` | `ok`, `healed`, or `failed` |
| `iterations` | Lazarus repair count |
| `healed_code` | Final source |
| `stdout` | Node stdout if success |
| `error` | stderr if failed |

---

## Step 4: Universal Gateway

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_YOUR_KEY" `
  -d "{\"service\":\"Stripe\",\"action\":\"charge\",\"payload\":{\"amount\":500}}"
```

---

## Step 5: Immortal Gateway

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/immortal `
  -H "Content-Type: application/json" `
  -d "{\"code\":\"console.log(1)\",\"context\":{\"transaction_id\":\"t-1\",\"cart\":[]}}"
```

---

## Step 6: Docker sketch (production)

Create `Dockerfile` (example):

```dockerfile
FROM python:3.12-slim
RUN apt-get update && apt-get install -y nodejs && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8080"]
```

Cloud Run: set `PORT=8080`, secrets via Secret Manager for `UTAH_API_KEY`.

---

## Step 7: Security checklist before public deploy

- [ ] TLS termination at load balancer  
- [ ] API key auth / OAuth in front of gateway  
- [ ] Rate limits on transmute (CPU abuse)  
- [ ] Non-root container user  

---

## You’re done

- [Recipe index](../recipes/README.md)  
- [Migrating from Node](../migrating-from-node.md)
