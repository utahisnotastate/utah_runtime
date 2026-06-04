# U.T.A.H. Quick Reference (cheat sheet)

## CLI

```powershell
py main.py <file.js> [--context ctx.json] [--api-key KEY]
```

## Environment

| Variable | Purpose |
|----------|---------|
| `UTAH_API_KEY` | Semantic / Stripe-style live calls |

## JavaScript patterns

```javascript
// Semantic API (no NPM)
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
await Utah.Twilio.sendSMS({ To: "+1...", Body: "..." });

// URL import (cached globally)
import { x } from "https://esm.sh/package@1.0.0";
```

## Python one-liners

```python
from main import transmute_code, gateway_call, UtahOrchestrator
```

## API endpoints

| POST | Purpose |
|------|---------|
| `/api/v1/transmute` | Heal + run code |
| `/api/v1/gateway` | Direct semantic HTTP (`X-Utah-Api-Key` required) |
| `/api/v1/immortal` | Heal + Chrono + semantic |

```powershell
uvicorn api:app --reload --port 8080
```

## Logs

| Prefix | Module |
|--------|--------|
| `[U.T.A.H. ORCHESTRATOR]` | main.py |
| `[U.T.A.H. ENGINE]` | engine.py |
| `[U.T.A.H. BINDER]` | semantic_binder.py |
| `[U.T.A.H. CHRONO]` | chrono_snapshot.py |
| `[LAZARUS DAEMON]` | lazarus_patcher.py |

## Paths

| Path | Content |
|------|---------|
| `~/.utah_cache/` | URL import cache |
| `%TEMP%/utah_snapshots/` | Chrono pickle files |

## Tests

```powershell
py -m unittest discover -s tests -v
```

## Doc index

- [English documentation hub](README.md)
- [All documentation languages](LANGUAGES.md)
