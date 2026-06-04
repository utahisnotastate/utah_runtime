# Рецепт: Исправить JavaScript от ИИ

**Когда:** Copilot, ChatGPT или Cursor выдали опечатки, забыли `let` или `;`.

---

## Вариант A: CLI (файл на диске меняется)

```javascript
function calculate() {
  total = 5 * 5
  return total
}
calculate()
```

```powershell
py main.py broken.js
```

---

## Вариант B: API (файл не трогается)

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/transmute `
  -H "Content-Type: application/json" `
  -d "{\"code\": \"function calculate() { total = 5 * 5 return total }\"}"
```

---

## Вариант C: Python

```python
from main import transmute_code

out = transmute_code("total = 5 * 5\nconsole.log(total)", max_retries=5)
if out["status"] not in ("ok", "healed"):
    raise RuntimeError(out.get("error"))
print(out["healed_code"])
```

---

## Советы

- Короткие фрагменты — быстрее heal.
- Ревью перед merge.
- В CI: `exit 1` при `status == "failed"`.

См. [CI transmute](ci-transmute.md).
