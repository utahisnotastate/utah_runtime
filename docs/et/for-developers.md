# U.T.A.H. arendajatele (tehniline viide)

## Arhitektuur

```mermaid
flowchart LR
  CLI[main.py Orkestreerija]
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
  LAZ -.->|lähtekoodi patch| ENG
  CHR -.->|context tagasikerimine| CLI
```

| Moodul | Fail | Ülesanne |
|--------|------|----------|
| **UtahEngine** | `core/engine.py` | JS, URL vahemälu, semantiline shim, Node subprocess |
| **LazarusDaemon** | `core/lazarus_patcher.py` | V8 stack trace, deterministlikud patchid |
| **SemanticBinder** | `core/semantic_binder.py` | `Utah.*` → HTTP |
| **ChronoSnapshot** | `core/chrono_snapshot.py` | `context` pickle |
| **UtahOrchestrator** | `main.py` | Tsükkel: tõmmis → käivitus → parandus → tagasikerimine |
| **API** | `api.py` | `/transmute`, `/gateway`, `/immortal` |

## Nõuded

- Python 3.10+ (`py` Windowsis)
- Node.js 18+
- `pip install -r requirements.txt` API jaoks

## CLI

```powershell
py main.py <script.js> [--context context.json] [--api-key KEY]
```

| Lipp | Mõju |
|------|------|
| `script` | JS faili tee |
| `--context` | Chrono JSON (korv, kasutaja) |
| `--api-key` | Semantic HTTP (`UTAH_API_KEY`) |

| Muutuja | Otstarve |
|---------|----------|
| `UTAH_API_KEY` | Bearer semantilistele API-dele |

## Käivitamise ahel

1. Loe lähtekood.
2. `Utah.Service.action` → sild + `pre_resolve_calls`.
3. `from "https://..."` → `~/.utah_cache/<hash>.js`.
4. Shim `.utah_exec_*` faili.
5. `node --no-warnings`.
6. Viga: shim rea normaliseerimine → Lazarus → Chrono.

## Semantic Binder

```javascript
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
await Utah.Twilio.sendSMS({ To: "+15551234567", Body: "Hi" });
```

Ilma `UTAH_API_KEY`-ta — **simuleeritud** vastus.

Laiendamine: [retsept](recipes/add-api-to-registry.md).

## Lazarus

| Viga | Patch |
|------|-------|
| `ReferenceError: x is not defined` | `let x = null;` enne kasutust |
| `SyntaxError` (puudub `;`) | Lisa `;` |

## Chrono-State

```python
chrono = ChronoSnapshot(session_id="checkout_42")
chrono.capture_state({"cart": ["a"], "total": 9.99})
restored = chrono.rewind_state()
chrono.clear_snapshot()
```

`%TEMP%/utah_snapshots/` (Windows) või `/tmp/utah_snapshots/`.

**Tähtis:** orkestreerija **context**, mitte täielik V8 kuhj.

## HTTP API

`uvicorn api:app --reload` → `http://localhost:8080`

| Meetod | Tee |
|--------|-----|
| GET | `/health` |
| POST | `/api/v1/transmute` |
| POST | `/api/v1/gateway` |
| POST | `/api/v1/immortal` |

Swagger: `/docs`.

```python
from main import transmute_code
result = transmute_code('function f() { total = 5 * 5 return total }', context={"txn": "t1"})
```

## Testid

```powershell
py -m unittest discover -s tests -v
```

## Turvalisus

- Node subprocess kasutaja õigustes.
- `UTAH_API_KEY` on saladus.
- Lazarus **kirutab faili** failipõhises režiimis.

## Tõrkeotsing

| Sümptom | Lahendus |
|---------|----------|
| Python puudub | Paigalda Python / `py` |
| `node` puudub | Paigalda Node.js |
| Vale rida Lazarusel | Uuenda engine (shim offset) |
| `Utah.*` kukub | `UTAH_API_KEY` või dry-run |

## Edasi

[Õpetused](tutorials/README.md) · [Retseptid](recipes/README.md)
