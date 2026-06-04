# Урок 2: Автоисцеление Lazarus

**Время:** 10 минут  
**Цель:** Увидеть обнаружение ошибки, патч и повторный запуск.

---

## Шаг 1: Сломанный пример

`examples/broken_reference.js`:

```javascript
console.log("Before heal");
result = multiplier * 2;
```

`multiplier` не объявлен → `ReferenceError`.

---

## Шаг 2: Запуск

```powershell
py main.py examples\broken_reference.js
```

Последовательность:

1. `[U.T.A.H. SYSTEM FAILURE]`
2. `[LAZARUS DAEMON] Anomaly detected at Line 2`
3. `[LAZARUS DAEMON] Mutagenesis successful`
4. Вторая попытка → `[U.T.A.H. SUCCESS]`

**Важно:** Lazarus **перезаписывает** файл. Восстановите оригинал из git после урока.

---

## Шаг 3: Исцелённый файл

```javascript
console.log("Before heal");
let multiplier = null;
result = multiplier * 2;
```

---

## Шаг 4: Что чинит Lazarus

| Ошибка | Патч |
|--------|------|
| `ReferenceError: x is not defined` | `let x = null;` перед использованием |
| `SyntaxError` (нет `;`) | `;` в конце строки |

---

## Шаг 5: Лимит попыток

Максимум **5** (`UtahOrchestrator.max_retries`).

---

## Упражнение

Создайте `examples\typo.js` с намеренной синтаксической ошибкой и наблюдайте поведение Lazarus.

---

## API без изменения файла

```python
from main import transmute_code
print(transmute_code("missingVar = 1\nconsole.log(missingVar)"))
```

---

## Дальше

[Урок 3: Семантические API](03-semantic-apis.md)
