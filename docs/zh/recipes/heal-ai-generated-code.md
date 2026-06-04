# 食谱：修复 AI 生成的 JavaScript

**何时使用：** Copilot、ChatGPT、Cursor 输出缺 `let`、分号或括号。

---

## 方式 A：CLI（会改写磁盘文件）

```javascript
function calculate() {
  total = 5 * 5
  return total
}
calculate()
```

```powershell
py main.py broken.js
```

**预期结果：** 日志出现 Lazarus 补丁；文件可能增加 `let total = null;`；第二次运行成功。

---

## 方式 B：API（不改你的文件）

先启动 `uvicorn api:app --port 8080`。

```powershell
curl -X POST http://127.0.0.1:8080/api/v1/transmute `
  -H "Content-Type: application/json" `
  -d "{\"code\": \"function calculate() { total = 5 * 5 return total }\"}"
```

**预期结果：** JSON 中 `status` 为 `ok` 或 `healed`，`healed_code` 含可运行源码。

---

## 方式 C：Python 嵌入

```python
from main import transmute_code

out = transmute_code("total = 5 * 5\nconsole.log(total)", max_retries=5)
if out["status"] not in ("ok", "healed"):
    raise RuntimeError(out.get("error"))
print(out["healed_code"])
```

**预期结果：** 控制台打印修复后的代码；`out["stdout"]` 可能有 Node 输出。

---

## 提示

- 片段越短，修复越快。  
- 合并前人工审查——Lazarus 是规则引擎，不是魔法。  
- CI 中若 `status == "failed"` 应令构建失败。

另见：[CI transmute](ci-transmute.md)
