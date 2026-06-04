# Õpetus 2: Lazarus autoparandus

**Aeg:** 10 min  
**Eesmärk:** Viga → patch → uus katse.

## Näide

`examples/broken_reference.js` — `multiplier` deklareerimata.

```powershell
py main.py examples\broken_reference.js
```

**Tähelepanu:** Lazarus **kirutab faili üle**. Taasta originaal pärast õppetundi.

## Parandatud kood

```javascript
let multiplier = null;
result = multiplier * 2;
```

## Lazarus teeb

| Viga | Patch |
|------|-------|
| ReferenceError | `let x = null;` |
| SyntaxError | `;` |

Max **5** katset.

## API ilma faili muutmata

```python
from main import transmute_code
transmute_code("missingVar = 1\nconsole.log(missingVar)")
```

## Edasi

[Õpetus 3](03-semantic-apis.md)
