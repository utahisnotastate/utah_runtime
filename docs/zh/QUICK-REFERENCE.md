# U.T.A.H. 速查表

## CLI

```powershell
py main.py <file.js> [--context ctx.json] [--api-key KEY]
```

## 环境变量

| 变量 | 用途 |
|------|------|
| `UTAH_API_KEY` | 语义化 API 实时调用 |

## JavaScript

```javascript
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
import { x } from "https://esm.sh/package@1.0.0";
```

## Python

```python
from main import transmute_code, gateway_call, UtahOrchestrator
```

## API

| POST | 用途 |
|------|------|
| `/api/v1/transmute` | 修复并执行 |
| `/api/v1/gateway` | 直连 HTTP |
| `/api/v1/immortal` | 修复 + Chrono + 语义化 |

```powershell
uvicorn api:app --reload --port 8080
```

## 日志前缀

| 前缀 | 模块 |
|------|------|
| `[U.T.A.H. ORCHESTRATOR]` | main.py |
| `[U.T.A.H. ENGINE]` | engine.py |
| `[U.T.A.H. BINDER]` | semantic_binder.py |
| `[U.T.A.H. CHRONO]` | chrono_snapshot.py |
| `[LAZARUS DAEMON]` | lazarus_patcher.py |

## 路径

| 路径 | 内容 |
|------|------|
| `~/.utah_cache/` | URL 导入缓存 |
| `%TEMP%/utah_snapshots/` | Chrono 快照 |

## 测试

```powershell
py -m unittest discover -s tests -v
```

[中文索引](README.md)
