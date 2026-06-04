# 食谱：在 Python 中自定义编排

```python
from core.engine import UtahEngine

engine = UtahEngine("scripts/task.js", api_key="sk_test_...")
stdout, stderr, ok = engine.execute_with_sandbox()

from main import UtahOrchestrator, gateway_call, transmute_code

UtahOrchestrator("scripts/task.js", context={"job_id": "7"}, max_retries=3).execute()
```

**预期结果：** `ok is True` 时 stdout 有输出；失败时 Lazarus 在文件模式下更新源码。

```python
from core import UtahEngine, LazarusDaemon, SemanticBinder, ChronoSnapshot
```

[给开发者](../for-developers.md)
