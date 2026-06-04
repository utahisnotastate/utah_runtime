# U.T.A.H. suoritusympäristö

**Universal Task and Application Handler** — turvallinen JavaScript-suorituskerros: ei asennuksia riippuvuuksille, automaattinen koodin korjaus, semanttiset API-kutsut (ilman NPM SDK:ita) ja Chrono-State -palautus kriittisille tapahtumille.

Muut kielet: [Available languages](docs/LANGUAGES.md)

## Kenelle mitäkin

| Olet… | Aloita tästä |
|-------|----------------|
| Lapsi tai aloittelija | [Lapsille](docs/fi/for-kids.md) |
| Ei-tekninen tausta | [Kaikille](docs/fi/for-everyone.md) |
| Kehittäjä | [Kehittäjille](docs/fi/for-developers.md) + [Oppaat](docs/fi/tutorials/README.md) |
| CTO / arkkitehti | [CTO:lle](docs/fi/for-ctos.md) |
| Poistut Node/Deno/NPM:stä | [Siirtyminen](docs/fi/migrating-from-node.md) |
| Valmiit koodinpätkät | [Reseptit](docs/fi/recipes/README.md) |

## Pika-aloitus (60 s)

**Tarvitaan:** [Python 3](https://www.python.org/downloads/) (`py` Windowsissa) ja [Node.js](https://nodejs.org/).

```powershell
cd utah_runtime
py -m pip install -r requirements.txt
py main.py examples\hello.js
```

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

## Dokumentaatio

- [Hakemisto](docs/fi/README.md)
- [Oppaat](docs/fi/tutorials/README.md)
- [Reseptit](docs/fi/recipes/README.md)
- [Pikaviite](docs/fi/QUICK-REFERENCE.md)

## Testit

```powershell
py -m unittest discover -s tests -v
```

## API (paikallinen)

```powershell
uvicorn api:app --reload --port 8080
```

Tila: aktiivinen kehitys — tuotantoon [CTO:lle](docs/fi/for-ctos.md).
