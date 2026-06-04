# 教程 4：Chrono-State 快照

**目标：** 失败并修复后恢复购物车等业务 context。

## 保存的是什么

`--context` 传入的 JSON：**购物车、用户 ID、交易 ID** 等。不是整个 JS 堆。

## 示例 context

`examples/context_checkout.json`

## 运行

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

查找：`Reverting memory to previous stable checkpoint`

## 快照位置

`%TEMP%\utah_snapshots\<session>.state`（pickle，勿手改）

## Python API

```python
from core.chrono_snapshot import ChronoSnapshot
c = ChronoSnapshot("my_session")
c.capture_state({"cart": ["a"]})
c.rewind_state()
```

生产环境请与 Redis/数据库中的 session 对齐。

## 下一步

[教程 5](05-api-deployment.md)
