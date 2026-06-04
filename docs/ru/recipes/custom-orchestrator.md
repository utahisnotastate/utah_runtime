# Рецепт: Свой оркестратор на Python

**Когда:** U.T.A.H. внутри воркера, notebook или десктоп-приложения.

---

## Только выполнение

```python
from core.engine import UtahEngine

engine = UtahEngine("scripts/task.js", api_key="sk_test_...")
stdout, stderr, ok = engine.execute_with_sandbox()
if not ok:
    raise RuntimeError(stderr)
```

---

## Heal + Chrono

```python
from main import UtahOrchestrator

orch = UtahOrchestrator(
    "scripts/task.js",
    context={"job_id": "job-7"},
    max_retries=3,
)
orch.execute()
```

---

## Только Gateway

```python
from main import gateway_call

resp = gateway_call("Stripe", "charge", {"amount": 1000}, "sk_test_...")
```

---

## Transmute в памяти

```python
from main import transmute_code
transmute_code(code='console.log("hi")', context={"trace_id": "abc"})
```

---

## Пакет

```python
from core import UtahEngine, LazarusDaemon, SemanticBinder, ChronoSnapshot
```

---

[Для разработчиков](../for-developers.md)
