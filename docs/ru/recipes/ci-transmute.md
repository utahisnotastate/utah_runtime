# Рецепт: Проверка в CI через Transmute

**Когда:** В pipeline приходит JS от ИИ — нужно выполнить или исцелить до merge.

---

## GitHub Actions (API)

```yaml
name: U.T.A.H. Transmute Gate
on: [pull_request]
jobs:
  transmute:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: |
          CODE=$(jq -Rs . < ./ai-output/generated.js)
          RESP=$(curl -s -X POST http://localhost:8080/api/v1/transmute \
            -H "Content-Type: application/json" \
            -d "{\"code\": $CODE}")
          STATUS=$(echo "$RESP" | jq -r .status)
          test "$STATUS" = "ok" -o "$STATUS" = "healed" || exit 1
```

---

## CLI в CI

```yaml
      - run: |
          python -c "
          from main import transmute_code
          import pathlib
          code = pathlib.Path('ai-output/generated.js').read_text()
          r = transmute_code(code)
          assert r['status'] in ('ok','healed'), r.get('error')
          "
```

---

## Политики

| Политика | Реализация |
|----------|------------|
| Heal разрешён | Принять `healed` |
| Heal запрещён | Fail если `iterations > 0` |

---

[Исцеление JS от ИИ](heal-ai-generated-code.md)
