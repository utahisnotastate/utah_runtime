# 食谱：URL 导入，无 node_modules

```javascript
import { format } from "https://esm.sh/date-fns@3.0.0/format";
console.log(format(new Date(), "yyyy-MM-dd"));
```

```powershell
py main.py app.js
```

**预期结果：** 首次 `[U.T.A.H. NETWORK] Caching dependency`；缓存于 `%USERPROFILE%\.utah_cache\`；再次运行无下载日志。

[迁移指南](../migrating-from-node.md)
