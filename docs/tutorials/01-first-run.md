# Tutorial 1: Your first run

**Time:** 5 minutes  
**Goal:** Run JavaScript through U.T.A.H. and understand the log output.

---

## Step 1: Verify tools

```powershell
py --version
node --version
```

You need Python 3.10+ and Node 18+.

---

## Step 2: Install Python dependencies (for API later)

```powershell
cd c:\code\utah_runtime
py -m pip install -r requirements.txt
```

---

## Step 3: Run the hello example

```powershell
py main.py examples\hello.js
```

**Expected output (similar):**

```text
[U.T.A.H. ORCHESTRATOR] Initiating lifecycle for hello.js (session=exec_...)
[U.T.A.H. CHRONO] Capturing memory state for session ...
[U.T.A.H. ENGINE] Initializing secure execution for hello.js...
[U.T.A.H. SUCCESS] Execution Complete.
[U.T.A.H. ORCHESTRATOR] Execution successful on attempt 1.
----------------------------------------
U.T.A.H. Runtime — Utah-Omega-23 timeline
----------------------------------------
```

---

## Step 4: What each log prefix means

| Prefix | Component |
|--------|-----------|
| `[U.T.A.H. ORCHESTRATOR]` | `main.py` — retry and lifecycle |
| `[U.T.A.H. CHRONO]` | Snapshot capture/clear |
| `[U.T.A.H. ENGINE]` | Prepare + run Node |
| `[U.T.A.H. SUCCESS]` | Clean exit |

---

## Step 5: Run tests (optional confidence check)

```powershell
py -m unittest discover -s tests -v
```

All tests should pass.

---

## Exercise

Create `examples\my_hello.js`:

```javascript
console.log("Hello from", "my script");
```

Run:

```powershell
py main.py examples\my_hello.js
```

---

## Next

[Tutorial 2: Lazarus auto-healing](02-auto-healing.md)
