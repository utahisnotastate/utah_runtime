# U.T.A.H. 给开发者（技术参考）

## 架构

```mermaid
flowchart LR
  CLI[main.py 编排器]
  API[api.py FastAPI]
  ENG[UtahEngine]
  LAZ[LazarusDaemon]
  SEM[SemanticBinder]
  CHR[ChronoSnapshot]
  NODE[Node.js V8]
  CLI --> ENG
  CLI --> LAZ
  CLI --> CHR
  API --> CLI
  ENG --> SEM
  ENG --> NODE
  LAZ -.->|补丁源码| ENG
  CHR -.->|回滚 context| CLI
```

| 模块 | 文件 | 职责 |
|------|------|------|
| UtahEngine | `core/engine.py` | 读 JS、URL 缓存、语义 shim、Node 子进程 |
| LazarusDaemon | `core/lazarus_patcher.py` | 解析 V8 堆栈、确定性补丁 |
| SemanticBinder | `core/semantic_binder.py` | `Utah.*` → HTTP |
| ChronoSnapshot | `core/chrono_snapshot.py` | `context` 的 pickle 快照 |
| UtahOrchestrator | `main.py` | 快照 → 执行 → 修复 → 回滚 |

## CLI

```powershell
py main.py <script.js> [--context context.json] [--api-key KEY]
```

| 环境变量 | 用途 |
|----------|------|
| `UTAH_API_KEY` | 语义化 API 的 Bearer 令牌 |

## 语义化调用

```javascript
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
await Utah.Twilio.sendSMS({ To: "+15551234567", Body: "Hi" });
```

无 `UTAH_API_KEY` 时返回 **simulated** JSON（本地安全）。

## Lazarus 补丁

| 错误 | 处理 |
|------|------|
| ReferenceError | 在使用前插入 `let x = null;` |
| SyntaxError（缺 `;`） | 行末加 `;` |

## Chrono-State

```python
chrono = ChronoSnapshot(session_id="checkout_42")
chrono.capture_state({"cart": ["a"], "total": 9.99})
restored = chrono.rewind_state()
chrono.clear_snapshot()
```

路径：Windows `%TEMP%\utah_snapshots\`，Unix `/tmp/utah_snapshots/`。

## HTTP API

| 方法 | 路径 |
|------|------|
| POST | `/api/v1/transmute` |
| POST | `/api/v1/gateway`（需 `X-Utah-Api-Key`） |
| POST | `/api/v1/immortal` |

本地：`uvicorn api:app --reload` → `http://localhost:8080/docs`

```python
from main import transmute_code
result = transmute_code('function f() { total = 5 * 5 return total }', context={"txn": "t1"})
```

## 测试

```powershell
py -m unittest discover -s tests -v
```

## 安全

- Node 子进程 = 当前用户权限。  
- 文件模式下的 Lazarus 会**写回源文件**。  
- 生产：容器、非 root、出口防火墙。

## 故障排除

| 现象 | 处理 |
|------|------|
| 找不到 Python | 安装 Python 或使用 `py` |
| 找不到 node | 安装 Node.js |
| Lazarus 改错行 | 更新 engine（shim 行号归一化） |
| `Utah.*` 运行失败 | 设置 `UTAH_API_KEY` 或使用模拟模式 |

[教程](tutorials/README.md) · [食谱](recipes/README.md)
