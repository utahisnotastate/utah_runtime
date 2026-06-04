# U.T.A.H. 给所有人（非技术指南）

不必会编程，也能理解 U.T.A.H. 做什么、团队为什么用它。

---

## 问题（大白话）

现代 Web 应用依赖**成千上万个小文件**（`node_modules`）和 Node、NPM、Deno 等工具：

| 问题 | 感受 |
|------|------|
| 安装慢 | 「安装依赖」要很久 |
| 安全风险 | 小包可能读文件、偷密钥 |
| 一碰就挂 | 一个小错误整个应用崩溃 |
| SDK 负担 | 每个 API 都要装包、常更新 |

公司会损失**时间、金钱和客户信任**（尤其是结账失败时）。

---

## U.T.A.H. 怎么做

1. **少安装** — URL 导入缓存在 `~/.utah_cache`，不必每个项目堆 `node_modules`  
2. **Lazarus** — 常见错误自动改代码并重试（最多 5 次）  
3. **语义化 API** — 写 `Utah.Stripe.charge(...)`，不必装 Stripe SDK  
4. **Chrono-State** — 保存购物车/用户等 **context**，失败修复后**恢复**  

---

## 诚实说明

- **不能**一夜替换所有 Node 项目。  
- **不能**修所有 bug，只修 Lazarus 认识的模式。  
- Chrono 恢复的是**编排器传入的 context**，不是整个 JavaScript 内存。

---

## 日常使用方式

| 方式 | 说明 |
|------|------|
| 命令行 | `py main.py script.js` |
| Transmute API | HTTP 修复 AI 写的坏代码 |
| Gateway | 无 SDK 调 Stripe/Twilio |
| Immortal | 结账场景：修复 + 回滚 context |

---

## 30 秒演示

```powershell
py main.py examples\hello.js
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

---

## 下一步

| 目标 | 阅读 |
|------|------|
| 给孩子讲 | [给孩子](for-kids.md) |
| 开会演示 | [教程 1](tutorials/01-first-run.md) + [教程 2](tutorials/02-auto-healing.md) |
| 公司评估 | [给 CTO](for-ctos.md) |
| 团队试点 | [迁移指南](migrating-from-node.md) |
