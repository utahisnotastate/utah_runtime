# U.T.A.H. 文档（简体中文）

**U.T.A.H.**（Universal Task and Application Handler）运行时完整中文文档。

**规则：** 每个文件只有一种语言。命令、路径、API 名称与代码片段与程序一致，保持英文。

其他语言（每种语言独立目录）：[Available languages](../LANGUAGES.md)

## 按读者分类

| 文档 | 适合 |
|------|------|
| [给孩子](for-kids.md) | 约 8–14 岁、家长、课堂 |
| [给所有人](for-everyone.md) | 产品、运营、创始人 |
| [给开发者](for-developers.md) | 架构、CLI、API、限制 |
| [给 CTO](for-ctos.md) | 战略、风险、TCO、SaaS |
| [从 Node 迁移](migrating-from-node.md) | 离开 NPM 工作流 |

## 教程（约 1 小时）

| 序号 | 教程 | 时间 |
|------|------|------|
| 1 | [第一次运行](tutorials/01-first-run.md) | 5 分钟 |
| 2 | [Lazarus 自动修复](tutorials/02-auto-healing.md) | 10 分钟 |
| 3 | [语义化 API](tutorials/03-semantic-apis.md) | 15 分钟 |
| 4 | [Chrono-State 快照](tutorials/04-chrono-snapshots.md) | 10 分钟 |
| 5 | [部署 API](tutorials/05-api-deployment.md) | 20 分钟 |

## 代码食谱

| 食谱 | 场景 |
|------|------|
| [索引](recipes/README.md) | 全部 |
| [修复 AI 生成的 JS](recipes/heal-ai-generated-code.md) | Copilot/LLM 笔误 |
| [不用 NPM 调用 Stripe](recipes/stripe-without-npm.md) | `Utah.Stripe.charge` |
| [结账状态回滚](recipes/checkout-never-crashes.md) | 购物车 + Chrono |
| [URL 导入](recipes/url-imports-no-node-modules.md) | 无 node_modules |
| [CI transmute](recipes/ci-transmute.md) | 流水线门禁 |
| [扩展 API 注册表](recipes/add-api-to-registry.md) | SemanticBinder |
| [嵌入编排器](recipes/custom-orchestrator.md) | Python 集成 |

## 术语表

| 术语 | 含义 |
|------|------|
| **U.T.A.H.** | Universal Task and Application Handler |
| **Lazarus** | 自动补丁常见 JS 错误并重试 |
| **Semantic Binder** | 将 `Utah.Stripe.charge(...)` 转为 HTTP，无需 SDK |
| **Chrono-State** | 执行前保存 `context`（购物车等），失败后回滚 |
| **Transmute** | 在内存中修复代码并返回源码 |
| **Immortal Gateway** | 一次 HTTP 调用完成修复 + Chrono + 语义化 |

## 获取帮助

1. `py -m unittest discover -s tests -v`
2. [给开发者](for-developers.md) 中的「故障排除」
3. 提交 issue 时请附上：操作系统、`py --version`、`node --version`、完整命令与日志
