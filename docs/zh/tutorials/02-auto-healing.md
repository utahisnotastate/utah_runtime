# 教程 2：Lazarus 自动修复

**目标：** 观察检测错误、修改源码、自动重试。

## 示例文件

`examples/broken_reference.js` 中 `multiplier` 未声明 → `ReferenceError`。

```powershell
py main.py examples\broken_reference.js
```

流程：失败 → `[LAZARUS DAEMON]` 补丁 → 第二次成功。

**注意：** Lazarus 会**覆盖**源文件。教程结束后请用 git 恢复。

## 修复后大致为

```javascript
console.log("Before heal");
let multiplier = null;
result = multiplier * 2;
```

## 当前支持的修复

| 错误 | 补丁 |
|------|------|
| ReferenceError | `let x = null;` 插在首次使用前 |
| SyntaxError（缺分号） | 行末加 `;` |

最多 **5** 次尝试。

## 内存模式（不改磁盘文件）

```python
from main import transmute_code
print(transmute_code("missingVar = 1\nconsole.log(missingVar)"))
```

## 下一步

[教程 3](03-semantic-apis.md)
