# Среда выполнения U.T.A.H.

**Universal Task and Application Handler** — защищённый слой выполнения JavaScript: без установки зависимостей, с автоисцелением кода, семантическими вызовами API (без SDK NPM) и откатом Chrono-State для критичных транзакций.

Другие языки: [Available languages](docs/LANGUAGES.md)

## Кому что читать

| Вы… | Начните здесь |
|-----|----------------|
| Ребёнок или начинающий | [Для детей](docs/ru/for-kids.md) |
| Без технического бэкграунда | [Для всех](docs/ru/for-everyone.md) |
| Разработчик | [Для разработчиков](docs/ru/for-developers.md) + [Уроки](docs/ru/tutorials/README.md) |
| CTO / архитектор | [Для CTO](docs/ru/for-ctos.md) |
| Уход с Node, Deno, NPM | [Миграция](docs/ru/migrating-from-node.md) |
| Нужны готовые фрагменты кода | [Рецепты](docs/ru/recipes/README.md) |

## Быстрый старт (60 секунд)

**Нужно:** [Python 3](https://www.python.org/downloads/) (`py` в Windows) и [Node.js](https://nodejs.org/) (движок V8).

```powershell
cd utah_runtime
py -m pip install -r requirements.txt
py main.py examples\hello.js
```

Сломанный код? U.T.A.H. может исправить и повторить запуск:

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

## Структура проекта

```
utah_runtime/
├── core/
│   ├── engine.py           # Выполнение JS, кэш URL-импортов
│   ├── lazarus_patcher.py  # Автоисправление ошибок
│   ├── semantic_binder.py  # Utah.Service.action → HTTP
│   └── chrono_snapshot.py  # Снимок и откат context
├── main.py                 # CLI-оркестратор
├── api.py                  # FastAPI (transmute, gateway, immortal)
├── examples/               # Примеры
├── tests/                  # Тесты
└── docs/ru/                # Документация на русском
```

## Тесты

```powershell
py -m unittest discover -s tests -v
```

## API (локально)

```powershell
uvicorn api:app --reload --port 8080
```

Интерактивная документация: `http://localhost:8080/docs`

## Карта документации

- [Индекс документации](docs/ru/README.md)
- [Уроки](docs/ru/tutorials/README.md)
- [Рецепты](docs/ru/recipes/README.md)

## Статус

Активная инженерная разработка. Перед продакшеном изучите [раздел для CTO](docs/ru/for-ctos.md).
