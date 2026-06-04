# Oppaus 2: Lazarus

`examples/broken_reference.js` — `multiplier` puuttuu.

```powershell
py main.py examples\broken_reference.js
```

Järjestys: virhe → `[LAZARUS DAEMON]` → onnistuminen toisella yrityksellä.

**Huom:** Lazarus kirjoittaa tiedoston — palauta alkuperä gitistä.

| Virhe | Korjaus |
|-------|---------|
| ReferenceError | `let x = null;` |
| SyntaxError | `;` |

Max 5 yritystä.

```python
from main import transmute_code
transmute_code("missingVar = 1\nconsole.log(missingVar)")
```

[Oppaus 3](03-semantic-apis.md)
