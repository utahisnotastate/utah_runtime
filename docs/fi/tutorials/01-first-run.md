# Oppaus 1: Ensimmäinen ajo

**Tavoite:** Aja `hello.js` ja lue lokit.

```powershell
py --version
node --version
cd c:\code\utah_runtime
py -m pip install -r requirements.txt
py main.py examples\hello.js
py -m unittest discover -s tests -v
```

| Prefiksi | Komponentti |
|----------|-------------|
| `[U.T.A.H. ORCHESTRATOR]` | main.py |
| `[U.T.A.H. ENGINE]` | engine |
| `[U.T.A.H. SUCCESS]` | OK |

Harjoitus: luo `examples\my_hello.js` ja aja se.

[Oppaus 2](02-auto-healing.md)
