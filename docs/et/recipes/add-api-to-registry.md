# Retsept: Uus API Semantic registris

Muuda `core/semantic_binder.py` → `api_registry`:

```python
"GitHub": {
    "base_url": "https://api.github.com",
    "actions": {
        "listRepos": {"endpoint": "/user/repos", "method": "GET"},
    },
},
```

GET võib vajada `execute_dynamic_call` täiendust.

Test: `assertRaises(ValueError)` tundmatu actioni korral.

[Arendajatele](../for-developers.md)
