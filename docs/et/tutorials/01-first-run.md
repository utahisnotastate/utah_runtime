# Õpetus 1: Esimene käivitus

**Aeg:** 5 min  
**Eesmärk:** Käivita JavaScript U.T.A.H. kaudu ja loe logisid.

## Samm 1

```powershell
py --version
node --version
```

## Samm 2

```powershell
cd c:\code\utah_runtime
py -m pip install -r requirements.txt
```

## Samm 3

```powershell
py main.py examples\hello.js
```

Oodatav: `[U.T.A.H. SUCCESS]`.

## Samm 4: logid

| Prefiks | Komponent |
|---------|-----------|
| `[U.T.A.H. ORCHESTRATOR]` | main.py |
| `[U.T.A.H. CHRONO]` | Hetktõmmised |
| `[U.T.A.H. ENGINE]` | Node |

## Samm 5

```powershell
py -m unittest discover -s tests -v
```

## Harjutus

`examples\my_hello.js` + `py main.py examples\my_hello.js`

## Edasi

[Õpetus 2](02-auto-healing.md)
