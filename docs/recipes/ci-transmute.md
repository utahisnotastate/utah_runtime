# Recipe: CI gate with Transmute API

**Use when:** Pipeline receives generated JavaScript and must verify it runs (or auto-heal) before merge.

---

## Ingredients

- U.T.A.H. API running in CI or as a job sidecar
- `generated.js` artifact from AI step

---

## Step 1: GitHub Actions (API mode)

```yaml
# .github/workflows/utah-transmute.yml
name: U.T.A.H. Transmute Gate
on: [pull_request]

jobs:
  transmute:
    runs-on: ubuntu-latest
    services:
      utah:
        image: your-registry/utah-runtime:latest
        ports:
          - 8080:8080
    steps:
      - uses: actions/checkout@v4
      - name: Transmute generated script
        run: |
          CODE=$(jq -Rs . < ./ai-output/generated.js)
          RESP=$(curl -s -X POST http://localhost:8080/api/v1/transmute \
            -H "Content-Type: application/json" \
            -d "{\"code\": $CODE}")
          echo "$RESP" | jq .
          STATUS=$(echo "$RESP" | jq -r .status)
          test "$STATUS" = "ok" -o "$STATUS" = "healed" || exit 1
```

---

## Step 2: CLI mode (no Docker)

```yaml
      - uses: actions/setup-python@v5
      - uses: actions/setup-node@v4
      - run: pip install -r requirements.txt
      - run: |
          python -c "
          from main import transmute_code
          import pathlib
          code = pathlib.Path('ai-output/generated.js').read_text()
          r = transmute_code(code)
          assert r['status'] in ('ok','healed'), r.get('error')
          pathlib.Path('ai-output/generated.js').write_text(r['healed_code'])
          "
```

**Expected result:** Job fails when `status` is `failed`; on success the repo contains healed JS (optionally as a separate artifact in Step 4).

---

## Step 3: Policy knobs

| Policy | Implementation |
|--------|----------------|
| Heal allowed | Accept `healed` status |
| Heal forbidden | Fail if `iterations > 0` |
| Max iterations | Pass `max_retries=3` in Python |

---

## Step 4: Store healed artifact

```yaml
      - run: echo "$RESP" | jq -r .healed_code > ai-output/generated.healed.js
      - uses: actions/upload-artifact@v4
        with:
          name: healed-js
          path: ai-output/generated.healed.js
```

---

[Heal AI-generated code](heal-ai-generated-code.md)
