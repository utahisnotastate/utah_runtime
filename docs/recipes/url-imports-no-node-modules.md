# Recipe: URL imports without node_modules

**Use when:** You want ESM-from-CDN style imports with a single global cache.

---

## Ingredients

- `app.js` using HTTPS import
- Network access on first run

---

## Step 1: Write import from URL

```javascript
// app.js
import { format } from "https://esm.sh/date-fns@3.0.0/format";

console.log(format(new Date(), "yyyy-MM-dd"));
```

> **Note:** Whether this runs depends on Node ESM settings. For CommonJS projects, prefer small standalone scripts or pre-bundled URLs. U.T.A.H. caches the URL file regardless.

---

## Step 2: Run via U.T.A.H.

```powershell
py main.py app.js
```

First run log:

```text
[U.T.A.H. NETWORK] Caching dependency: https://esm.sh/...
```

---

## Step 3: Verify cache

Cache location:

```text
%USERPROFILE%\.utah_cache\<sha256>.js
```

Second run: no download log (file already exists).

**Expected result:** A SHA-256 named `.js` file under `~/.utah_cache/`; rewritten import path inside `.utah_exec_*` bundle.

---

## Step 4: Offline rerun

Disconnect network and run again—the engine rewrites imports to the cached local path.

**Expected result:** Script still runs if the cached module exists and Node can load the bundle.

---

## Compare to NPM

| Approach | Disk per project | Offline |
|----------|------------------|---------|
| `node_modules` | Large | Yes (after install) |
| U.T.A.H. URL cache | One global folder | Yes (after first fetch) |

---

[Migrating from Node](../migrating-from-node.md)
