# Recipe: Add a new API to the Semantic registry

**Use when:** You need `Utah.YourService.yourAction()` beyond Stripe/Twilio/SendGrid.

---

## Step 1: Edit `core/semantic_binder.py`

Inside `SemanticBinder.__init__`, add to `self.api_registry`:

```python
"GitHub": {
    "base_url": "https://api.github.com",
    "actions": {
        "listRepos": {
            "endpoint": "/user/repos",
            "method": "GET",
        },
    },
},
```

For GET requests with no body, you may need to extend `execute_dynamic_call` to skip `urlencode` when `method == "GET"` (advanced).

**Expected result:** `register_services_in_code` detects `GitHub.listRepos`; dry-run adds a simulated entry for that key.

---

## Step 2: Use in JavaScript

```javascript
// Note: GET support may require engine patch — POST actions work out of the box
const repos = await Utah.GitHub.listRepos({});
```

---

## Step 3: Test registry validation

```python
# tests/test_my_registry.py
import unittest
from core.semantic_binder import SemanticBinder

class TestGitHubRegistry(unittest.TestCase):
    def test_unknown_action_raises(self):
        b = SemanticBinder()
        with self.assertRaises(ValueError):
            b.execute_dynamic_call("GitHub", "deleteEverything", {}, "token")

if __name__ == "__main__":
    unittest.main()
```

---

## Step 4: Document auth headers

Stripe uses `Bearer`. Twilio often uses Basic. Override in `execute_dynamic_call` per service if needed:

```python
if service == "Twilio":
    request.add_header("Authorization", f"Basic {api_key}")
else:
    request.add_header("Authorization", f"Bearer {api_key}")
```

---

## Roadmap: OpenAPI auto-index

Enterprise builds map `https://api.vendor.com/openapi.json` into `api_registry` at startup. Current codebase uses a static dict for predictability.

---

[For Developers](../for-developers.md#semantic-binder)
