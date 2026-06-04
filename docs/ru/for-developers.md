# U.T.A.H. для разработчиков (технический справочник)

## Архитектура

```mermaid
flowchart LR
  CLI[main.py Оркестратор]
  API[api.py FastAPI]
  ENG[UtahEngine]
  LAZ[LazarusDaemon]
  SEM[SemanticBinder]
  CHR[ChronoSnapshot]
  NODE[Node.js V8]

  CLI --> ENG
  CLI --> LAZ
  CLI --> CHR
  API --> CLI
  ENG --> SEM
  ENG --> NODE
  LAZ -.->|патч исходника| ENG
  CHR -.->|откат context| CLI
```

| Модуль | Файл | Задача |
|--------|------|--------|
| **UtahEngine** | `core/engine.py` | Чтение JS, кэш URL, shim семантики, subprocess Node |
| **LazarusDaemon** | `core/lazarus_patcher.py` | Разбор stack trace V8, детерминированные патчи |
| **SemanticBinder** | `core/semantic_binder.py` | `Utah.*` → HTTP; реестр сервисов |
| **ChronoSnapshot** | `core/chrono_snapshot.py` | Снимок dict `context` через `pickle` |
| **UtahOrchestrator** | `main.py` | Цикл: снимок → выполнение → исцеление → откат |
| **API** | `api.py` | `/transmute`, `/gateway`, `/immortal` |

## Требования

- Python 3.10+ (`py` в Windows)
- Node.js 18+
- `pip install -r requirements.txt` для API

## Справочник CLI

```powershell
py main.py <script.js> [--context context.json] [--api-key KEY]
```

| Флаг | Действие |
|------|----------|
| `script` | Путь к JS-файлу |
| `--context` | JSON для Chrono-State (корзина, пользователь, txn) |
| `--api-key` | Живые HTTP-вызовы SemanticBinder (или `UTAH_API_KEY`) |

Переменные окружения:

| Переменная | Назначение |
|------------|------------|
| `UTAH_API_KEY` | Bearer для семантических API |

## Конвейер выполнения

1. Чтение исходника.
2. Если есть `Utah.Service.action(...)` → мост + опционально `pre_resolve_calls`.
3. Замена `from "https://..."` на `~/.utah_cache/<hash>.js`.
4. Добавление shim `utah_internal_call` во временный `.utah_exec_*`.
5. Запуск `node --no-warnings .utah_exec_*`.
6. При сбое: нормализация номера строки (минус offset shim) → Lazarus → откат Chrono.

## Semantic Binder

### Синтаксис

```javascript
await Utah.Stripe.charge({ amount: 500, currency: "usd" });
await Utah.Twilio.sendSMS({ To: "+15551234567", Body: "Hi" });
await Utah.SendGrid.sendSMS({ personalizations: [...] });
```

### Встроенный реестр

| Сервис | Действие | HTTP |
|--------|----------|------|
| Stripe | `charge` | `POST https://api.stripe.com/v1/charges` |
| Twilio | `sendSMS` | `POST .../Messages.json` |
| SendGrid | `sendSMS` | `POST .../mail/send` |

Без `UTAH_API_KEY` — **симулированный** JSON (безопасная локальная разработка).

### Расширение реестра

См. [рецепт: новый API](recipes/add-api-to-registry.md).

## Векторы патчей Lazarus

| Ошибка | Поведение |
|--------|-----------|
| `ReferenceError: x is not defined` | `let x = null;` перед первым использованием `x` |
| `SyntaxError` (нет `;`) | Добавить `;` к строке сбоя |

Невосстановимые ошибки → `False`; оркестратор печатает stderr и останавливается.

## Chrono-State

```python
chrono = ChronoSnapshot(session_id="checkout_42")
chrono.capture_state({"cart": ["a"], "total": 9.99})
# ... сбой ...
restored = chrono.rewind_state()
chrono.clear_snapshot()
```

Файлы: `%TEMP%/utah_snapshots/` (Windows) или `/tmp/utah_snapshots/` (Unix).

**Важно:** это **context оркестратора**, не полная сериализация кучи V8.

## HTTP API

База: `http://localhost:8080` после `uvicorn api:app --reload`.

| Метод | Путь | Заголовки | Тело |
|--------|------|-----------|------|
| GET | `/health` | — | — |
| POST | `/api/v1/transmute` | `X-Utah-Api-Key` (опц.) | `{ "code", "context" }` |
| POST | `/api/v1/gateway` | `X-Utah-Api-Key` (обяз.) | `{ "service", "action", "payload" }` |
| POST | `/api/v1/immortal` | `X-Utah-Api-Key` (опц.) | `{ "code", "context" }` |

Swagger: `/docs`.

### Python: transmute в памяти

```python
from main import transmute_code

result = transmute_code(
    'function f() { total = 5 * 5 return total }',
    context={"txn": "t1"},
    max_retries=5,
)
```

## Тесты

```powershell
py -m unittest discover -s tests -v
```

## Безопасность

- Subprocess **Node** с правами пользователя, запустившего `py main.py`.
- Флагов разрешений Deno пока нет.
- `UTAH_API_KEY` уходит в сторонние API — храните как секрет.
- Lazarus **записывает патч на диск** при файловом оркестраторе.

Чеклист продакшена:

- [ ] Контейнер / отдельный пользователь ОС
- [ ] Allowlist исходящей сети для SemanticBinder
- [ ] Только API transmute без авто-записи файлов
- [ ] Аудит реестра и payload

## Устранение неполадок

| Симптом | Решение |
|---------|---------|
| `Python was not found` | Установите Python или используйте `py` |
| `node` не найден | Установите Node.js |
| Lazarus бьёт не в ту строку | Обновите engine (нормализация shim) |
| `Utah.*` падает | Задайте `UTAH_API_KEY` или dry-run |
| Ошибка import в тестах | Запуск из корня репозитория |

## Уроки и рецепты

- [Уроки](tutorials/README.md)
- [Рецепты](recipes/README.md)
