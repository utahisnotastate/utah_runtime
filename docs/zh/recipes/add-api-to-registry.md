# 食谱：向 Semantic 注册表添加 API

编辑 `core/semantic_binder.py` 的 `api_registry`：

```python
"GitHub": {
    "base_url": "https://api.github.com",
    "actions": {
        "listRepos": {"endpoint": "/user/repos", "method": "GET"},
    },
},
```

GET 请求可能需扩展 `execute_dynamic_call`。

**预期结果：** `Utah.GitHub.listRepos({})` 在 dry-run 或带密钥时可解析；未知 action 抛出 `ValueError`。

[给开发者](../for-developers.md)
