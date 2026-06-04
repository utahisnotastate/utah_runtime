# Retsept: Kassa Chrono tagasikerimisega

```powershell
py main.py checkout.js --context session\cart.json
```

`session/cart.json` — korv, `user_id`, `transaction_id`.

Immortal: `POST /api/v1/immortal` koos `context`.

Chrono täiendab session store'i — ei asenda ACID andmebaasi.

[Õpetus 4](../tutorials/04-chrono-snapshots.md)
