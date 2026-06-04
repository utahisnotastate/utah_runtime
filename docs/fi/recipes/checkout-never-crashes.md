# Resepti: Kassa Chrono-palautuksella

```powershell
py main.py checkout.js --context session\cart.json
```

`POST /api/v1/immortal` + `context`.

Chrono täydentää session storea — ei korvaa ACID-tietokantaa.

[Oppaus 4](../tutorials/04-chrono-snapshots.md)
