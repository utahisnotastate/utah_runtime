# Recipe: Heal AI-generated JavaScript

**Use when:** Copilot, ChatGPT, or Cursor output has typos, missing `let`, or bad semicolons.

---

## Option A: CLI (mutates file on disk)

**Ingredients:** `broken.js` on disk.

```javascript
// broken.js — typical AI mistake
function calculate() {
  total = 5 * 5
  return total
}
calculate()
```

```powershell
py main.py broken.js
```

**Expected result:** Logs show Lazarus patching line 2; file gains `let total = null;`; second run exits with `[U.T.A.H. SUCCESS]`.

---

## Option B: API (no disk mutation)

```powershell
# Server running: uvicorn api:app --port 8080
curl -X POST http://127.0.0.1:8080/api/v1/transmute `
  -H "Content-Type: application/json" `
  -d "{\"code\": \"function calculate() { total = 5 * 5 return total }\"}"
```

**Expected result:** JSON with `"status": "healed"` or `"ok"`, runnable `healed_code`, and optional `stdout` from Node.

---

## Option C: Python embed

```python
from main import transmute_code

snippet = """
function calculate() {
  total = 5 * 5
  return total
}
"""

out = transmute_code(snippet, max_retries=5)
if out["status"] in ("ok", "healed"):
    print(out["healed_code"])
else:
    raise RuntimeError(out.get("error"))
```

**Expected result:** Printed healed source; no changes to your on-disk project files.

---

## Tips

- Keep snippets **small** for faster heal loops.
- Review healed code before merging—Lazarus is deterministic, not magical.
- For CI, fail the build if `status == "failed"`.

See also: [CI transmutation](ci-transmute.md).
