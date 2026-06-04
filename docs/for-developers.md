# U.T.A.H. for Developers (technical reference)

## Architecture

```mermaid
flowchart LR
  CLI[main.py Orchestrator]
  API[api.py FastAPI]
  ENG[UtahEngine]
  LAZ[LazarusDaemon]
  SEM[SemanticBinder]
  CHR[ChronoSnapshot]
  NODE[Node.js V8]

  CLI --> ENG
  CLI --> LAZ
  CLI --> CHR
  API --> CLI
  ENG --> SEM
  ENG --> NODE
  LAZ -.->|patch source| ENG
  CHR -.->|context rewind| CLI
```

| Module | File | Responsibility |
|--------|------|----------------|
| **UtahEngine** | `core/engine.py` | Read JS, cache URL imports, inject semantic shim, run Node subprocess |
| **LazarusDaemon** | `core/lazarus_patcher.py` | Parse V8 stack traces, apply deterministic patches |
| **SemanticBinder** | `core/semantic_binder.py` | `Utah.*` → HTTP; registry of services/actions |
| **ChronoSnapshot** | `core/chrono_snapshot.py` | `pickle` snapshot of Python `context` dict |
| **UtahOrchestrator** | `main.py` | Retry loop: capture → execute → heal → rewind |
| **API** | `api.py` | `/transmute`, `/gateway`, `/immortal` |

## Requirements

- Python 3.10+ (`py` on Windows)
- Node.js 18+ (execution engine)
- `pip install -r requirements.txt` for API features

## CLI reference

```powershell
py main.py <script.js> [--context context.json] [--api-key KEY]
```

| Flag | Effect |
|------|--------|
| `script` | Path to JavaScript entry file |
| `--context` | JSON file merged into Chrono-State (cart, user, txn) |
| `--api-key` | Enables live SemanticBinder HTTP calls (or use env `UTAH_API_KEY`) |

Environment variables:

| Variable | Purpose |
|----------|---------|
| `UTAH_API_KEY` | Bearer token for live semantic API calls |

## Execution pipeline

1. Read source file.
2. If `Utah.Service.action(...)` present → `inject_binder_bridge` + optional `pre_resolve_calls`.
3. Rewrite `from "https://..."` imports to `~/.utah_cache/<hash>.js`.
4. Prepend `utah_internal_call` runtime shim to temp `.utah_exec_*` file.
5. Run `node --no-warnings .utah_exec_*`.
6. On failure: normalize stack line numbers (subtract shim offset) → Lazarus → optional Chrono rewind.

## Semantic Binder

### Syntax

```javascript
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
await Utah.Twilio.sendSMS({ To: "+15551234567", Body: "Hi" });
await Utah.SendGrid.sendSMS({ personalizations: [...] });
```

### Registry (built-in)

| Service | Action | HTTP |
|---------|--------|------|
| Stripe | `charge` | `POST https://api.stripe.com/v1/charges` |
| Twilio | `sendSMS` | `POST .../Messages.json` |
| SendGrid | `sendSMS` | `POST .../mail/send` |

Without `UTAH_API_KEY`, calls resolve to **simulated** JSON (safe local dev).

### Extend the registry

See recipe: [Add API to registry](recipes/add-api-to-registry.md).

## Lazarus patch vectors

| Error | Behavior |
|-------|----------|
| `ReferenceError: x is not defined` | Insert `let x = null;` before first use of `x` |
| `SyntaxError` (line missing `;`) | Append `;` to fault line |

Unrecoverable errors return `False`; orchestrator prints stderr and stops.

## Chrono-State

```python
chrono = ChronoSnapshot(session_id="checkout_42")
chrono.capture_state({"cart": ["a"], "total": 9.99})
# ... execution fails ...
restored = chrono.rewind_state()  # deep copy from pickle
chrono.clear_snapshot()
```

Snapshots live in: `%TEMP%/utah_snapshots/` (Windows) or `/tmp/utah_snapshots/` (Unix).

**Note:** This is **orchestrator context**, not full V8 heap serialization.

## HTTP API

Base URL: `http://localhost:8080` (after `uvicorn api:app --reload`).

| Method | Path | Headers | Body |
|--------|------|---------|------|
| GET | `/health` | — | — |
| POST | `/api/v1/transmute` | `X-Utah-Api-Key` (optional) | `{ "code": "...", "context": {} }` |
| POST | `/api/v1/gateway` | `X-Utah-Api-Key` (required) | `{ "service", "action", "payload" }` |
| POST | `/api/v1/immortal` | `X-Utah-Api-Key` (optional) | `{ "code", "context" }` |

Interactive docs: `/docs` (Swagger UI).

### Python: transmute in memory

```python
from main import transmute_code

result = transmute_code(
    'function f() { total = 5 * 5 return total }',
    context={"txn": "t1"},
    max_retries=5,
)
# result: status, iterations, healed_code, context, stdout, error
```

## Testing

```powershell
py -m unittest discover -s tests -v
```

| Test file | Covers |
|-----------|--------|
| `test_engine.py` | Lazarus, transmute |
| `test_semantic_binder.py` | Injection, registry errors, HTTP mock |
| `test_chrono_snapshot.py` | capture / rewind / clear |

## Project layout

```
core/           # Runtime library
main.py         # CLI + transmute_code + gateway_call
api.py          # FastAPI app
examples/       # Sample JS + context JSON
tests/          # unittest suite
cache/          # Project-local cache dir (reserved)
~/.utah_cache/  # Global URL import cache
```

## Security considerations

- Subprocess runs **stock Node** with the **same OS permissions** as the user running `py main.py`.
- No Deno-style permission flags yet.
- Semantic calls send `Authorization: Bearer <UTAH_API_KEY>` to third-party APIs—treat keys as secrets.
- Lazarus **writes patched source back to disk** when using file-based orchestrator (not `transmute_code` temp flow).

Production hardening checklist:

- [ ] Run in isolated container / dedicated user
- [ ] Network egress allowlist for SemanticBinder
- [ ] Disable auto-write; use API transmute only
- [ ] Audit registry entries and payloads

## Troubleshooting {#troubleshooting}

| Symptom | Fix |
|---------|-----|
| `Python was not found` | Use `py` launcher or install Python 3 |
| `node` not recognized | Install Node.js, restart terminal |
| Lazarus patches wrong line | Ensure latest engine (shim line normalization) |
| `Utah.*` throws at runtime | Set `UTAH_API_KEY` or rely on simulated dry-run |
| Tests fail on import | Run from repo root: `py -m unittest discover -s tests` |

## Tutorials & recipes

- [Tutorial index](tutorials/README.md)
- [Recipe index](recipes/README.md)
