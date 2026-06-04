# U.T.A.H. — краткий справочник

## CLI

```powershell
py main.py <file.js> [--context ctx.json] [--api-key KEY]
```

## Окружение

| Переменная | Назначение |
|------------|------------|
| `UTAH_API_KEY` | Живые семантические вызовы |

## Паттерны JavaScript

```javascript
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
await Utah.Twilio.sendSMS({ To: "+1...", Body: "..." });
import { x } from "https://esm.sh/package@1.0.0";
```

## Python

```python
from main import transmute_code, gateway_call, UtahOrchestrator
```

## API

| POST | Назначение |
|------|------------|
| `/api/v1/transmute` | Исцелить и выполнить код |
| `/api/v1/gateway` | Прямой HTTP (`X-Utah-Api-Key` обязателен) |
| `/api/v1/immortal` | Исцеление + Chrono + семантика |

```powershell
uvicorn api:app --reload --port 8080
```

## Логи

| Префикс | Модуль |
|---------|--------|
| `[U.T.A.H. ORCHESTRATOR]` | main.py |
| `[U.T.A.H. ENGINE]` | engine.py |
| `[U.T.A.H. BINDER]` | semantic_binder.py |
| `[U.T.A.H. CHRONO]` | chrono_snapshot.py |
| `[LAZARUS DAEMON]` | lazarus_patcher.py |

## Пути

| Путь | Содержимое |
|------|------------|
| `~/.utah_cache/` | Кэш URL-импортов |
| `%TEMP%/utah_snapshots/` | Файлы Chrono |

## Тесты

```powershell
py -m unittest discover -s tests -v
```

## Индекс

[docs/ru/README.md](README.md)
