# 教程 1：第一次运行

**目标：** 通过 U.T.A.H. 运行 JavaScript 并理解日志。

## 步骤 1：检查环境

```powershell
py --version
node --version
```

## 步骤 2：安装依赖

```powershell
cd c:\code\utah_runtime
py -m pip install -r requirements.txt
```

## 步骤 3：运行 hello

```powershell
py main.py examples\hello.js
```

应看到 `[U.T.A.H. SUCCESS]` 和打印内容。

## 步骤 4：日志含义

| 前缀 | 组件 |
|------|------|
| `[U.T.A.H. ORCHESTRATOR]` | main.py 生命周期 |
| `[U.T.A.H. CHRONO]` | 状态快照 |
| `[U.T.A.H. ENGINE]` | 准备并调用 Node |

## 步骤 5：运行测试

```powershell
py -m unittest discover -s tests -v
```

## 练习

创建 `examples\my_hello.js` 并运行。

## 下一步

[教程 2：Lazarus](02-auto-healing.md)
