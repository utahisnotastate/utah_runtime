# Õpetus 4: Chrono-State hetktõmmised

**Aeg:** 10 min

## Mis salvestatakse

`--context` JSON: korv, kasutaja, tehing. **Mitte** kogu JS kuhj.

## Fail

`examples/context_checkout.json`

## Käivitus

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

Otsi: `Reverting memory to previous stable checkpoint`.

## Asukoht

`%TEMP%\utah_snapshots\` (Windows)

## Python

```python
from core.chrono_snapshot import ChronoSnapshot
chrono = ChronoSnapshot("s")
chrono.capture_state({"cart": ["a"]})
chrono.rewind_state()
```

## Tootmine

Sünkroniseeri Redis/DB-ga.

## Edasi

[Õpetus 5](05-api-deployment.md)
