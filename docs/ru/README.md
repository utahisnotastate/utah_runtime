# Документация U.T.A.H. (русский)

Полная документация среды выполнения **U.T.A.H.** (Universal Task and Application Handler) на русском языке.

Другие языки — отдельные деревья (один язык на страницу): [Available languages](../LANGUAGES.md)

**Правило:** на каждой странице один язык. Команды, пути, имена API и фрагменты кода — как в программе (на английском).

## По аудитории

| Документ | Для кого |
|----------|----------|
| [Для детей](for-kids.md) | ~8–14 лет, родители, классы — простые аналогии |
| [Для всех](for-everyone.md) | Менеджеры, поддержка, основатели — без жаргона |
| [Для разработчиков](for-developers.md) | Инженеры — архитектура, CLI, API, ограничения |
| [Для CTO](for-ctos.md) | Стратегия, риски, TCO, SaaS |
| [Миграция с Node](migrating-from-node.md) | Команды, уходящие от NPM |

## Уроки (пошагово)

| № | Урок | Время |
|---|------|-------|
| 1 | [Первый запуск](tutorials/01-first-run.md) | 5 мин |
| 2 | [Автоисцеление Lazarus](tutorials/02-auto-healing.md) | 10 мин |
| 3 | [Семантические API (без NPM)](tutorials/03-semantic-apis.md) | 15 мин |
| 4 | [Снимки Chrono-State](tutorials/04-chrono-snapshots.md) | 10 мин |
| 5 | [Развёртывание API](tutorials/05-api-deployment.md) | 20 мин |

## Рецепты кода (копировать и вставить)

| Рецепт | Задача |
|--------|--------|
| [Все рецепты](recipes/README.md) | Индекс |
| [Исправить JS от ИИ](recipes/heal-ai-generated-code.md) | Опечатки Copilot/LLM |
| [Stripe без NPM](recipes/stripe-without-npm.md) | `Utah.Stripe.charge` |
| [Оформление заказа с откатом](recipes/checkout-never-crashes.md) | Корзина + Chrono |
| [Импорт по URL](recipes/url-imports-no-node-modules.md) | CDN `import` |
| [Проверка в CI](recipes/ci-transmute.md) | Конвейер |
| [Новый API в реестре](recipes/add-api-to-registry.md) | SemanticBinder |

## Краткий справочник

- [Шпаргалка](QUICK-REFERENCE.md) — CLI, API, переменные, логи

## Глоссарий

| Термин | Значение |
|--------|----------|
| **U.T.A.H.** | Universal Task and Application Handler — эта среда выполнения |
| **Lazarus** | Автопатчер: исправляет типичные ошибки JS и повторяет запуск |
| **Semantic Binder** | Превращает `Utah.Stripe.charge(...)` в HTTP без SDK |
| **Chrono-State** | Снимок `context` (корзина, пользователь) до рискованного шага; откат при сбое |
| **Transmute** | API/поток: исцеление кода в памяти и возврат исправленного текста |
| **Immortal Gateway** | API: исцеление + Chrono + семантика в одном запросе |

## Помощь

1. Проверка установки: `py -m unittest discover -s tests -v`
2. [Устранение неполадок](for-developers.md#устранение-неполадок) (раздел для разработчиков)
3. В issue укажите: ОС, `py --version`, `node --version`, команду запуска
