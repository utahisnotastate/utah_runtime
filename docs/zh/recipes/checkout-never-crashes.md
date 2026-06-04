# 食谱：结账流程 + Chrono 回滚

**何时使用：** 结账脚本可能因未声明变量等失败，但必须保留购物车 context。

---

## session/cart.json

```json
{
  "cart": [{ "sku": "WIDGET-A", "qty": 2, "price": 24.99 }],
  "user_id": "usr_8821",
  "total": 49.98,
  "transaction_id": "txn_pending_001"
}
```

---

## 运行

```powershell
py main.py checkout.js --context session\cart.json
```

**预期结果：** 第一次可能失败；日志 `Memory restored`；修复后成功；context 键与 JSON 一致。

---

## Immortal API

```json
POST /api/v1/immortal
{
  "code": "const total = subtotal + tax;",
  "context": { "cart": ["item-1"], "transaction_id": "txn_99" }
}
```

---

## 生产说明

Chrono 回滚的是**编排器 dict**，须与 Redis/DB 中的购物车数据策略一致。

[教程 4](../tutorials/04-chrono-snapshots.md)
