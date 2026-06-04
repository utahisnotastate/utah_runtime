# Resepti: AI-generoitu JS

## CLI

```powershell
py main.py broken.js
```

## API

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/transmute `
  -H "Content-Type: application/json" `
  -d "{\"code\": \"function calculate() { total = 5 * 5 return total }\"}"
```

## Python

```python
from main import transmute_code
out = transmute_code("total = 5 * 5\nconsole.log(total)")
assert out["status"] in ("ok", "healed")
```

[CI](ci-transmute.md)
