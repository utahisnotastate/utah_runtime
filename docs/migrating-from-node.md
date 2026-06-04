# Migrating from Node.js, Deno, and NPM

This guide helps teams move **incrementally** to U.T.A.H.—not a risky big-bang rewrite.

---

## Migration philosophy

| NPM / Node habit | U.T.A.H. equivalent |
|------------------|---------------------|
| `npm install` | Nothing (for many scripts) or global `~/.utah_cache` for URL imports |
| `npm install stripe` | `Utah.Stripe.charge(...)` + `UTAH_API_KEY` |
| `package.json` scripts | `py main.py src/index.js` |
| Crash + restart | Lazarus heal loop + Chrono context rewind |
| `node app.js` | Still Node under the hood—**same syntax**, different wrapper |

---

## Phase 0: Inventory (1 day)

List per project:

- [ ] Entry file(s) (`index.js`, `server.js`)
- [ ] Dependencies only used for **HTTP APIs** (candidates for Semantic Binder)
- [ ] Dependencies used for **bundling, React, native addons** (stay on Node for now)
- [ ] Critical flows needing **state preservation** (checkout → Chrono context)

---

## Phase 1: Run without `node_modules` (week 1)

### Before (NPM)

```bash
npm init -y
npm install node-fetch
node index.js
```

### After (URL import + U.T.A.H.)

```javascript
// index.js
import { readFileSync } from "node:fs";
console.log("ok");
```

U.T.A.H. caches:

```javascript
import { something } from "https://esm.sh/package@1.0.0";
```

```powershell
py main.py index.js
```

Recipe: [URL imports, no node_modules](recipes/url-imports-no-node-modules.md).

---

## Phase 2: Replace API SDKs (week 2–3)

### Before

```javascript
const stripe = require("stripe")(process.env.STRIPE_KEY);
await stripe.charges.create({ amount: 500, currency: "usd" });
```

### After

```javascript
const result = await Utah.Stripe.charge({ amount: 500, currency: "usd" });
```

```powershell
$env:UTAH_API_KEY = "sk_test_..."
py main.py checkout.js
```

Recipe: [Stripe without NPM](recipes/stripe-without-npm.md).

---

## Phase 3: Add resilience (week 3–4)

Pass business context:

```powershell
py main.py checkout.js --context session\cart.json
```

On failure, Lazarus patches code and Chrono restores `cart.json` payload.

Recipe: [Checkout that rewinds](recipes/checkout-never-crashes.md).

---

## Phase 4: CI and AI codegen (ongoing)

Pipe LLM output through Transmute API before merge.

Recipe: [CI transmutation](recipes/ci-transmute.md).

---

## Deno-specific notes

| Deno feature | U.T.A.H. today |
|--------------|----------------|
| URL imports | Supported via engine cache |
| Permissions | **Not yet**—plan container isolation |
| TypeScript | Run `tsc` first or use `.js` for pilot |

---

## What not to migrate yet

- Large React/Next apps with complex webpack/vite pipelines
- Native addons (`node-gyp`)
- Real-time systems with strict sub-ms latency (orchestrator adds overhead)

---

## Side-by-side comparison

| Concern | Node + NPM | U.T.A.H. |
|---------|------------|----------|
| Install size | Huge per project | Global cache |
| API updates | Bump SDK, retest | Update registry row |
| Typo in prod | Crash | Lazarus retry (bounded) |
| Cart on 500 | Often lost | Context rewind (when wired) |

---

## Rollback plan

U.T.A.H. does not delete your Node setup. Rollback = run `node app.js` again. Keep `package.json` until Phase 2 is proven.

---

## Checklist: “ready for production pilot”

- [ ] Tests pass: `py -m unittest discover -s tests -v`
- [ ] Secrets in env vars, not source
- [ ] Chrono context mirrors your real session/cart store
- [ ] Lazarus auto-write disabled or reviewed if using on prod files
- [ ] Monitoring on `/health` and heal failure rates

---

## Tutorials

1. [First run](tutorials/01-first-run.md)
2. [Auto-healing](tutorials/02-auto-healing.md)
3. [Semantic APIs](tutorials/03-semantic-apis.md)
4. [Chrono snapshots](tutorials/04-chrono-snapshots.md)
5. [API deployment](tutorials/05-api-deployment.md)
