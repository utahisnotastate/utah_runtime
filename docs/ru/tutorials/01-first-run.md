# Урок 1: Первый запуск

**Время:** 5 минут  
**Цель:** Запустить JavaScript через U.T.A.H. и понять логи.

---

## Шаг 1: Проверка инструментов

```powershell
py --version
node --version
```

Нужны Python 3.10+ и Node 18+.

---

## Шаг 2: Зависимости Python

```powershell
cd c:\code\utah_runtime
py -m pip install -r requirements.txt
```

---

## Шаг 3: Пример hello

```powershell
py main.py examples\hello.js
```

**Ожидаемый вывод (похожий):**

```text
[U.T.A.H. ORCHESTRATOR] Initiating lifecycle for hello.js ...
[U.T.A.H. CHRONO] Capturing memory state ...
[U.T.A.H. ENGINE] Initializing secure execution for hello.js...
[U.T.A.H. SUCCESS] Execution Complete.
```

---

## Шаг 4: Префиксы логов

| Префикс | Компонент |
|---------|-----------|
| `[U.T.A.H. ORCHESTRATOR]` | `main.py` |
| `[U.T.A.H. CHRONO]` | Снимки |
| `[U.T.A.H. ENGINE]` | Подготовка + Node |
| `[U.T.A.H. SUCCESS]` | Успешный выход |

---

## Шаг 5: Тесты

```powershell
py -m unittest discover -s tests -v
```

---

## Упражнение

Создайте `examples\my_hello.js`:

```javascript
console.log("Привет из", "моего скрипта");
```

```powershell
py main.py examples\my_hello.js
```

---

## Дальше

[Урок 2: Lazarus](02-auto-healing.md)
