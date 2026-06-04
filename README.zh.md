# U.T.A.H. 运行时

**Universal Task and Application Handler**（通用任务与应用处理器）——安全的 JavaScript 执行层：零安装依赖、代码自动修复、语义化 API 调用（无需 NPM SDK）、以及面向关键交易的 Chrono-State 状态回滚。

英文文档（独立页面）：[README.md](README.md)

## 阅读指南

| 你是… | 从这里开始 |
|-------|------------|
| 孩子或初学者 | [给孩子](docs/zh/for-kids.md) |
| 非技术人员 | [给所有人](docs/zh/for-everyone.md) |
| 开发者 | [给开发者](docs/zh/for-developers.md) + [教程](docs/zh/tutorials/README.md) |
| CTO / 架构师 | [给 CTO](docs/zh/for-ctos.md) |
| 从 Node/Deno/NPM 迁移 | [迁移指南](docs/zh/migrating-from-node.md) |
| 需要可复制代码 | [代码食谱](docs/zh/recipes/README.md) |

## 60 秒快速开始

**需要：** [Python 3](https://www.python.org/downloads/)（Windows 用 `py`）和 [Node.js](https://nodejs.org/)（底层 V8）。

```powershell
cd utah_runtime
py -m pip install -r requirements.txt
py main.py examples\hello.js
```

自动修复示例：

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

## 文档地图

- [中文文档索引](docs/zh/README.md)
- [教程](docs/zh/tutorials/README.md)
- [代码食谱](docs/zh/recipes/README.md)
- [速查表](docs/zh/QUICK-REFERENCE.md)

## 测试

```powershell
py -m unittest discover -s tests -v
```

## 本地 API

```powershell
uvicorn api:app --reload --port 8080
```

其他语言：[Available languages](docs/LANGUAGES.md)
