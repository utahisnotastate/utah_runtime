# Рецепт: Импорт по URL без node_modules

**Когда:** ESM с CDN и один глобальный кэш.

---

## app.js

```javascript
import { format } from "https://esm.sh/date-fns@3.0.0/format";
console.log(format(new Date(), "yyyy-MM-dd"));
```

---

## Запуск

```powershell
py main.py app.js
```

Первый раз: `[U.T.A.H. NETWORK] Caching dependency: ...`

---

## Кэш

`%USERPROFILE%\.utah_cache\<sha256>.js`

Повторный запуск — без скачивания.

---

## Сравнение

| Подход | Место на диске |
|--------|----------------|
| `node_modules` | Много на проект |
| U.T.A.H. | Одна папка на машину |

---

[Миграция](../migrating-from-node.md)
