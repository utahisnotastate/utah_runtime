# Tutorial 2: Lazarus auto-healing

**Time:** 10 minutes  
**Goal:** See U.T.A.H. detect errors, patch source, and retry.

---

## Step 1: Understand the broken example

Open `examples/broken_reference.js`:

```javascript
console.log("Before heal");
result = multiplier * 2;
```

`multiplier` was never declared → Node throws `ReferenceError`.

---

## Step 2: Run without context

```powershell
py main.py examples\broken_reference.js
```

Watch the sequence:

1. `[U.T.A.H. SYSTEM FAILURE]` — Node failed  
2. `[LAZARUS DAEMON] Anomaly detected at Line 2`  
3. `[LAZARUS DAEMON] Mutagenesis successful`  
4. Second attempt → `[U.T.A.H. SUCCESS]`

**Note:** Lazarus **writes** the fix into `broken_reference.js`. Restore the original from git or copy the tutorial snippet when done.

---

## Step 3: Inspect the healed file

After a successful run, the file should look like:

```javascript
console.log("Before heal");
let multiplier = null;
result = multiplier * 2;
```

---

## Step 4: What Lazarus fixes today

| Error | Patch |
|-------|-------|
| `ReferenceError: x is not defined` | `let x = null;` before first use |
| `SyntaxError` (missing `;`) | Append `;` to the fault line |

Other errors stop the orchestrator and print stderr.

---

## Step 5: Max retries

The orchestrator allows **5** attempts (`UtahOrchestrator.max_retries`). After that:

```text
[U.T.A.H. ORCHESTRATOR] Maximum repair limits exceeded.
```

---

## Exercise: syntax heal

Create `examples\typo.js`:

```javascript
const x = 1
console.log(x)
```

Add a deliberate syntax issue, run, observe whether Lazarus adds `;` (depends on exact V8 message).

---

## API alternative (no file mutation)

Use transmute in Python—heals in a temp file:

```python
from main import transmute_code
print(transmute_code("missingVar = 1\nconsole.log(missingVar)"))
```

---

## Next

[Tutorial 3: Semantic APIs](03-semantic-apis.md)
