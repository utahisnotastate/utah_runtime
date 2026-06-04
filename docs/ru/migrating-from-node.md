# Миграция с Node.js, Deno и NPM

Пошаговый **постепенный** переход на U.T.A.H. — без рискованного «big bang».

---

## Философия миграции

| Привычка Node/NPM | Эквивалент U.T.A.H. |
|-------------------|---------------------|
| `npm install` | Часто ничего; для URL — глобальный `~/.utah_cache` |
| `npm install stripe` | `Utah.Stripe.charge(...)` + `UTAH_API_KEY` |
| Скрипты в `package.json` | `py main.py src/index.js` |
| Падение и рестарт | Lazarus + откат Chrono |
| `node app.js` | Под капотом всё ещё Node — **тот же синтаксис**, другая обёртка |

---

## Фаза 0: Инвентаризация (1 день)

По каждому проекту:

- [ ] Точки входа (`index.js`, `server.js`)
- [ ] Зависимости только для **HTTP API** (кандидаты в Semantic Binder)
- [ ] Bundler, React, native addons (пока остаются на Node)
- [ ] Критичные потоки с **сохранением состояния** (checkout → Chrono)

---

## Фаза 1: Запуск без `node_modules` (неделя 1)

### Было (NPM)

```bash
npm init -y
npm install node-fetch
node index.js
```

### Стало (URL + U.T.A.H.)

```javascript
import { something } from "https://esm.sh/package@1.0.0";
```

```powershell
py main.py index.js
```

Рецепт: [Импорт по URL](recipes/url-imports-no-node-modules.md).

---

## Фаза 2: Замена SDK API (недели 2–3)

### Было

```javascript
const stripe = require("stripe")(process.env.STRIPE_KEY);
await stripe.charges.create({ amount: 500, currency: "usd" });
```

### Стало

```javascript
const result = await Utah.Stripe.charge({ amount: 500, currency: "usd" });
```

```powershell
$env:UTAH_API_KEY = "sk_test_..."
py main.py checkout.js
```

Рецепт: [Stripe без NPM](recipes/stripe-without-npm.md).

---

## Фаза 3: Устойчивость (недели 3–4)

```powershell
py main.py checkout.js --context session\cart.json
```

Рецепт: [Checkout с откатом](recipes/checkout-never-crashes.md).

---

## Фаза 4: CI и codegen от ИИ

Рецепт: [CI transmute](recipes/ci-transmute.md).

---

## Deno

| Возможность Deno | U.T.A.H. сейчас |
|------------------|-----------------|
| URL imports | Кэш в engine |
| Permissions | **Пока нет** — планируйте контейнер |
| TypeScript | Сначала `tsc` или `.js` в пилоте |

---

## Что пока не мигрировать

- Крупные React/Next с webpack/vite
- Native addons (`node-gyp`)
- Системы с жёсткой латентностью sub-ms

---

## Сравнение

| Тема | Node + NPM | U.T.A.H. |
|------|------------|----------|
| Размер установки | Огромный на проект | Глобальный кэш |
| Обновления API | Bump SDK | Строка реестра |
| Опечатка в проде | Crash | Lazarus (ограничено) |
| Корзина на 500 | Часто потеря | Откат context (если подключено) |

---

## Откат

U.T.A.H. не удаляет Node. Откат = снова `node app.js`. Держите `package.json`, пока фаза 2 не доказана.

---

## Чеклист пилота в проде

- [ ] Тесты: `py -m unittest discover -s tests -v`
- [ ] Секреты в env, не в коде
- [ ] Chrono совпадает с реальным session/cart store
- [ ] Решено: авто-запись Lazarus на prod-файлы или только API
- [ ] Мониторинг `/health` и доли неудачных heal

---

## Уроки

1. [Первый запуск](tutorials/01-first-run.md)
2. [Lazarus](tutorials/02-auto-healing.md)
3. [Семантические API](tutorials/03-semantic-apis.md)
4. [Chrono](tutorials/04-chrono-snapshots.md)
5. [API](tutorials/05-api-deployment.md)
