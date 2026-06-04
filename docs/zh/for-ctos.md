# U.T.A.H. 给 CTO 与技术负责人

## 执行摘要

U.T.A.H. 是 JavaScript 的 control plane，针对 Node/NPM 时代的三类结构性成本：

1. **依赖膨胀** → 全局 URL 缓存 + 意图驱动 API  
2. **脆弱执行** → Lazarus 确定性修复（有上限的重试）  
3. **交易状态丢失** → Chrono 在失败路径上回滚 orchestrator context  

当前以 **Node/V8 包裹层**交付（迁移风险低）；`Utah.*` 与 HTTP 契约便于日后更换引擎。

## SaaS 产品线

| 产品 | 端点 | 定价思路 |
|------|------|----------|
| Transmutation API | `/api/v1/transmute` | 按成功修复计费（如 $0.01/次） |
| Universal SDK Gateway | `/api/v1/gateway` | 月费档位 $99–$4999 |
| Immortal Gateway | `/api/v1/immortal` | 按交易路由（如 $0.05/笔） |

**Immortal 话术：** *「结账后端报错时，我们冻结请求、补丁代码、回滚购物车 context，在加载动画结束前完成交易。」*

## 风险登记

| 风险 | 缓解 |
|------|------|
| Lazarus 错误补丁 | 最多 5 次；CI 人工审查 |
| 注册表与厂商 API 漂移 | 版本化注册表、契约测试 |
| Node = 完整 OS 权限 | 容器、非 root、出口限制 |
| Chrono ≠ 完整堆回滚 | 文档说明 + 对接 session/DB |

## 试点 KPI

修复成功率、平均尝试次数、缓存命中率、context 恢复率、p95 延迟。

[迁移指南](migrating-from-node.md) · [给开发者](for-developers.md)
