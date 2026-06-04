# Recipe: Custom orchestrator in Python

**Use when:** You embed U.T.A.H. inside a larger Python app (worker, notebook, desktop tool).

---

## Minimal execute (no heal loop)

```python
from core.engine import UtahEngine

engine = UtahEngine("scripts/task.js", api_key="sk_test_...")
stdout, stderr, ok = engine.execute_with_sandbox()
if not ok:
    raise RuntimeError(stderr)
print(stdout)
```

**Expected result:** `ok is True` and stdout contains script output; stderr empty on success.

---

## Full heal + Chrono loop

```python
from pathlib import Path
from main import UtahOrchestrator

orch = UtahOrchestrator(
    "scripts/task.js",
    context={"job_id": "job-7", "retries": 0},
    api_key="sk_test_...",
    max_retries=3,
)
success = orch.execute()
if not success:
    # handle failure — orch.context may hold last rewind state
    pass
```

**Expected result:** On healable ReferenceError, `success` becomes `True` within 5 attempts; `orch.context` matches last rewind.

---

## Gateway only (no JS)

```python
from main import gateway_call

resp = gateway_call(
    service="Stripe",
    action="charge",
    payload={"amount": 1000, "currency": "usd"},
    api_key="sk_test_...",
)
if resp["status"] != "success":
    raise RuntimeError(resp)
```

---

## Transmute string in memory

```python
from main import transmute_code

result = transmute_code(
    code='console.log("hi")',
    context={"trace_id": "abc"},
)
```

---

## Export public API from package

```python
from core import UtahEngine, LazarusDaemon, SemanticBinder, ChronoSnapshot
```

---

[For Developers](../for-developers.md)
