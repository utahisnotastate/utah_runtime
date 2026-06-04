# U.T.A.H. — kiire viide

## CLI

```powershell
py main.py <file.js> [--context ctx.json] [--api-key KEY]
```

## Keskkond

| Muutuja | Otstarve |
|---------|----------|
| `UTAH_API_KEY` | Semantilised API-d |

## JavaScript

```javascript
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
import { x } from "https://esm.sh/package@1.0.0";
```

## Python

```python
from main import transmute_code, gateway_call, UtahOrchestrator
```

## API

| POST | Otstarve |
|------|----------|
| `/api/v1/transmute` | Paranda + käivita |
| `/api/v1/gateway` | HTTP (`X-Utah-Api-Key`) |
| `/api/v1/immortal` | Parandus + Chrono |

```powershell
uvicorn api:app --reload --port 8080
```

## Logid

| Prefiks | Moodul |
|---------|--------|
| `[U.T.A.H. ORCHESTRATOR]` | main.py |
| `[U.T.A.H. ENGINE]` | engine.py |
| `[U.T.A.H. BINDER]` | semantic_binder.py |
| `[U.T.A.H. CHRONO]` | chrono_snapshot.py |
| `[LAZARUS DAEMON]` | lazarus_patcher.py |

## Teed

| Tee | Sisu |
|-----|------|
| `~/.utah_cache/` | URL vahemälu |
| `%TEMP%/utah_snapshots/` | Chrono |

## Testid

```powershell
py -m unittest discover -s tests -v
```

[Index](README.md)
