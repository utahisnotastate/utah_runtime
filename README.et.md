# U.T.A.H. käituskeskkond

**Universal Task and Application Handler** — turvaline JavaScripti käivitamiskiht: sõltuvusi ei pea installima, kood paraneb automaatselt, semantilised API-kutsed (ilma NPM SDK-deta) ja Chrono-State tagasikerimine kriitiliste tehingute jaoks.

Teised keeled: [Available languages](docs/LANGUAGES.md)

## Kellele mida lugeda

| Sa oled… | Alusta siit |
|----------|-------------|
| Laps või algaja | [Lastele](docs/et/for-kids.md) |
| Mittetehniline taust | [Kõigile](docs/et/for-everyone.md) |
| Arendaja | [Arendajatele](docs/et/for-developers.md) + [Õpetused](docs/et/tutorials/README.md) |
| CTO / arhitekt | [CTO-dele](docs/et/for-ctos.md) |
| Lahkud Node/Deno/NPM-ist | [Migratsioon](docs/et/migrating-from-node.md) |
| Vajad valmis koodilõike | [Retseptid](docs/et/recipes/README.md) |

## Kiire algus (60 sekundit)

**Vaja:** [Python 3](https://www.python.org/downloads/) (`py` Windowsis) ja [Node.js](https://nodejs.org/) (V8 mootor).

```powershell
cd utah_runtime
py -m pip install -r requirements.txt
py main.py examples\hello.js
```

Katki kood? U.T.A.H. võib parandada ja uuesti proovida:

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

## Projekti struktuur

```
utah_runtime/
├── core/
│   ├── engine.py           # JS käivitus, URL-i vahemälu
│   ├── lazarus_patcher.py  # Autoparandus
│   ├── semantic_binder.py  # Utah.Service.action → HTTP
│   └── chrono_snapshot.py  # context salvestus/tagasikerimine
├── main.py                 # CLI orkestreerija
├── api.py                  # FastAPI
├── examples/
├── tests/
└── docs/et/                # Dokumentatsioon eesti keeles
```

## Testid

```powershell
py -m unittest discover -s tests -v
```

## API (kohalikult)

```powershell
uvicorn api:app --reload --port 8080
```

Interaktiivne dokumentatsioon: `http://localhost:8080/docs`

## Dokumentatsiooni kaart

- [Dokumentatsiooni register](docs/et/README.md)
- [Õpetused](docs/et/tutorials/README.md)
- [Retseptid](docs/et/recipes/README.md)

## Staatus

Aktiivne arendus. Enne tootmist vaata [CTO-dele](docs/et/for-ctos.md).
