# Рецепт: Новый API в реестре Semantic

**Когда:** Нужен `Utah.YourService.yourAction()` помимо Stripe/Twilio/SendGrid.

---

## Шаг 1: `core/semantic_binder.py`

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

Для GET может понадобиться доработка `execute_dynamic_call`.

---

## Шаг 2: JavaScript

```javascript
const repos = await Utah.GitHub.listRepos({});
```

---

## Шаг 3: Тест

```python
import unittest
from core.semantic_binder import SemanticBinder

class TestGitHubRegistry(unittest.TestCase):
    def test_unknown_action_raises(self):
        b = SemanticBinder()
        with self.assertRaises(ValueError):
            b.execute_dynamic_call("GitHub", "badAction", {}, "token")
```

---

## Шаг 4: Заголовки авторизации

Twilio часто Basic, Stripe — Bearer. Ветвление в `execute_dynamic_call` по `service`.

---

## Дорожная карта

Автозагрузка OpenAPI в `api_registry` — для enterprise-сборок.

---

[Для разработчиков](../for-developers.md)
