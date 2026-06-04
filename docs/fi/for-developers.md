# U.T.A.H. kehittäjille

## Arkkitehtuuri

```mermaid
flowchart LR
  CLI[main.py]
  API[api.py]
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
```

| Moduuli | Tiedosto | Tehtävä |
|---------|----------|---------|
| UtahEngine | `core/engine.py` | JS, URL-välimuisti, shim, Node |
| LazarusDaemon | `core/lazarus_patcher.py` | Stack trace, patchit |
| SemanticBinder | `core/semantic_binder.py` | `Utah.*` → HTTP |
| ChronoSnapshot | `core/chrono_snapshot.py` | `context` pickle |
| UtahOrchestrator | `main.py` | Silmukka: tallenna → aja → korjaa → palauta |

## CLI

```powershell
py main.py <script.js> [--context ctx.json] [--api-key KEY]
```

| Muuttuja | Käyttö |
|----------|--------|
| `UTAH_API_KEY` | Semanttiset API-kutsut |

## Semanttinen syntaksi

```javascript
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
```

Ilman avainta → **simulated** vastaus.

## Lazarus

| Virhe | Korjaus |
|-------|---------|
| ReferenceError | `let x = null;` ennen käyttöä |
| SyntaxError | Lisää `;` |

## Chrono

```python
chrono = ChronoSnapshot("id")
chrono.capture_state({"cart": []})
chrono.rewind_state()
```

Polku: `%TEMP%/utah_snapshots/` (Windows).

## API

| POST | Polku |
|------|-------|
| transmute | `/api/v1/transmute` |
| gateway | `/api/v1/gateway` |
| immortal | `/api/v1/immortal` |

## Testit

```powershell
py -m unittest discover -s tests -v
```

## Turvallisuus

- Node subprocess = käyttäjän oikeudet.  
- Lazarus voi **kirjoittaa lähdetiedoston**.  
- Tuotannossa: kontti, non-root, egress-rajat.

## Vianetsintä

| Oire | Korjaus |
|------|---------|
| Python puuttuu | Asenna / `py` |
| node puuttuu | Asenna Node |
| Väärä rivi | Päivitä engine (shim offset) |
| Utah.* kaatuu | `UTAH_API_KEY` tai dry-run |

[Oppaat](tutorials/README.md) · [Reseptit](recipes/README.md)
