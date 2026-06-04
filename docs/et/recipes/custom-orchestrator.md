# Retsept: Oma orkestreerija Pythonis

```python
from core.engine import UtahEngine
engine = UtahEngine("scripts/task.js", api_key="sk_test_...")
stdout, stderr, ok = engine.execute_with_sandbox()

from main import UtahOrchestrator
UtahOrchestrator("scripts/task.js", context={"job_id": "7"}).execute()

from main import gateway_call, transmute_code
```

```python
from core import UtahEngine, LazarusDaemon, SemanticBinder, ChronoSnapshot
```

[Arendajatele](../for-developers.md)
