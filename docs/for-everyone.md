# U.T.A.H. for Everyone (non-technical guide)

You don’t need to be a programmer to understand what U.T.A.H. does or why teams use it.

---

## The problem (in plain language)

Modern web apps depend on **thousands of small downloaded files** (`node_modules`) and tools (Node.js, NPM, Deno). That creates:

| Problem | What it feels like |
|---------|-------------------|
| Slow setup | “Install dependencies” takes minutes or hours |
| Security risk | A tiny package can read files or steal secrets |
| Fragile runs | One typo or glitch crashes the whole app |
| SDK tax | Every API (payments, SMS) needs its own install and updates |

Companies lose **time**, **money**, and **customer trust** when checkouts fail or deployments break.

---

## What U.T.A.H. does instead

U.T.A.H. is a **wrapper** around running JavaScript that adds four superpowers:

### 1. Zero-install dependencies

- No `package.json` required for basic runs.
- Imports from **URLs** are cached once on your machine (like a shared pantry, not a messy pile per project).

### 2. Lazarus auto-healing

When code fails with common mistakes (missing variable, missing semicolon), U.T.A.H. can **patch and retry** automatically—up to 5 times—instead of stopping cold.

### 3. Semantic APIs (no SDK shopping)

Developers write intent:

`Utah.Stripe.charge(...)`  

U.T.A.H. translates that into the correct web request. Teams can **delete** many NPM API packages.

### 4. Chrono-State snapshots

Before risky steps, U.T.A.H. saves a copy of **business context** (shopping cart, user id, transaction id). If execution fails and code is healed, that context is **restored** so the user doesn’t “lose their cart” at the orchestration layer.

---

## Who benefits?

| Role | Benefit |
|------|---------|
| **Product** | Fewer “it works on my machine” failures; faster experiments |
| **Support** | Clear logs (`[U.T.A.H. ...]`, `[LAZARUS ...]`) |
| **Security** | Smaller attack surface than giant `node_modules` trees |
| **Finance / Ops** | Optional APIs to charge per heal or per routed API call |

---

## What U.T.A.H. is *not* (honest)

- It does **not** fully replace Node.js overnight for every company.
- It does **not** magically fix all bugs—only patterns Lazarus knows.
- It does **not** rewind the entire inside of the JavaScript engine’s memory—Chrono-State restores the **context payload** your app passes in (cart, session), which is the right layer for checkout flows when integrated properly.

---

## How teams use it day to day

| Mode | Description |
|------|-------------|
| **Desktop / server CLI** | `py main.py myscript.js` |
| **Heal-as-a-service** | HTTP API fixes broken JS from AI tools |
| **API gateway** | HTTP API routes Stripe/Twilio-style calls without SDKs |
| **Immortal checkout** | API combines heal + context rewind for payments |

---

## 30-second demo script (for meetings)

1. Show `examples/hello.js` running successfully.
2. Show `examples/broken_reference.js` failing once, then succeeding after Lazarus.
3. Show `examples/context_checkout.json` — explain: “this is the cart we restore if something breaks.”

Commands (Windows):

```powershell
py main.py examples\hello.js
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

---

## Commercial products (if you sell this)

| Product | Pitch |
|---------|-------|
| **Transmutation API** | Fix AI-generated broken code for pennies per call |
| **Universal SDK Gateway** | Never update NPM Stripe/Twilio packages again |
| **Immortal Gateway** | Guarantee checkout context survives errors |

Details for executives: [For CTOs](for-ctos.md).

---

## Recommended next steps

| If you want to… | Read |
|-----------------|------|
| Explain it to a child | [For Kids](for-kids.md) |
| Run a demo in a meeting | [Tutorial 1](tutorials/01-first-run.md) + [Tutorial 2](tutorials/02-auto-healing.md) |
| Evaluate for your company | [For CTOs](for-ctos.md) |
| Start a team pilot | [Migrating from Node](migrating-from-node.md) |
