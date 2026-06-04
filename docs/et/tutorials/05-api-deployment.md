# Õpetus 5: API juurutamine

**Aeg:** 20 min  
**Eesmärk:** Käivita FastAPI kohalikult ja kasuta kõiki kolme otspunkti.

---

## Samm 1

```powershell
cd c:\code\utah_runtime
py -m pip install -r requirements.txt
uvicorn api:app --reload --host 127.0.0.1 --port 8080
```

Ava: http://127.0.0.1:8080/docs

---

## Samm 2: Health

```powershell
curl http://127.0.0.1:8080/health
```

---

## Samm 3: Transmute

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/transmute `
  -H "Content-Type: application/json" `
  -d "{\"code\": \"function f() { total = 5 * 5 return total }\"}"
```

| Väli | Tähendus |
|------|----------|
| `status` | `ok`, `healed`, `failed` |
| `iterations` | Lazarus katsete arv |
| `healed_code` | Lõplik lähtekood |

---

## Samm 4: Gateway

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/gateway `
  -H "Content-Type: application/json" `
  -H "X-Utah-Api-Key: sk_test_..." `
  -d "{\"service\":\"Stripe\",\"action\":\"charge\",\"payload\":{\"amount\":500}}"
```

---

## Samm 5: Immortal

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/immortal `
  -H "Content-Type: application/json" `
  -d "{\"code\":\"console.log(1)\",\"context\":{\"transaction_id\":\"t-1\",\"cart\":[]}}"
```

---

## Samm 6: Docker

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

## Turvalisus enne avalikku juurutust

- [ ] TLS
- [ ] API võtme autentimine
- [ ] Rate limit transmute-le

---

## Valmis

- [Retseptid](../recipes/README.md)
- [Migratsioon](../migrating-from-node.md)
