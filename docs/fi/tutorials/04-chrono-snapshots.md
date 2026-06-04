# Oppaus 4: Chrono-State

Context JSON: korpi, käyttäjä, transaktio — **ei** koko JS-muisti.

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

Etsi: `Reverting memory to previous stable checkpoint`.

Sijainti: `%TEMP%\utah_snapshots\`

```python
from core.chrono_snapshot import ChronoSnapshot
c = ChronoSnapshot("s")
c.capture_state({"cart": ["a"]})
c.rewind_state()
```

Synkronoi Redis/DB:n kanssa tuotannossa.

[Oppaus 5](05-api-deployment.md)
