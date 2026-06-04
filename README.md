# U.T.A.H. Runtime

[![Tests](https://github.com/utahisnotastate/utah_runtime/actions/workflows/test.yml/badge.svg)](https://github.com/utahisnotastate/utah_runtime/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Universal Task and Application Handler** — a secure JavaScript execution layer with zero-install dependencies, auto-healing code, semantic API calls (no NPM SDKs), and Chrono-State rewind for critical transactions.

**Repository:** [github.com/utahisnotastate/utah_runtime](https://github.com/utahisnotastate/utah_runtime)

## Install

```bash
git clone https://github.com/utahisnotastate/utah_runtime.git
cd utah_runtime
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` only if you need live semantic API calls (`UTAH_API_KEY`).
## Documentation (English)

| You are… | Start here |
|----------|------------|
| A kid or curious beginner | [For Kids](docs/for-kids.md) |
| Non-technical (product, ops, founder) | [For Everyone](docs/for-everyone.md) |
| Developer shipping code | [For Developers](docs/for-developers.md) + [Tutorials](docs/tutorials/README.md) |
| CTO / architect evaluating adoption | [For CTOs](docs/for-ctos.md) |
| Team leaving Node, Deno, or NPM | [Migrating from Node](docs/migrating-from-node.md) |
| Need copy-paste snippets | [Code Recipes](docs/recipes/README.md) |
| Need a one-page cheat sheet | [Quick reference](docs/QUICK-REFERENCE.md) |

**Translations** (separate pages per language): [Available languages](docs/LANGUAGES.md)

## Learning paths

| Goal | Path |
|------|------|
| Run something in 5 minutes | [Tutorial 1](docs/tutorials/01-first-run.md) |
| Fix broken scripts automatically | [Tutorial 2](docs/tutorials/02-auto-healing.md) + [Recipe: AI heal](docs/recipes/heal-ai-generated-code.md) |
| Drop Stripe/Twilio NPM packages | [Tutorial 3](docs/tutorials/03-semantic-apis.md) + [Recipe: Stripe](docs/recipes/stripe-without-npm.md) |
| Protect checkout context on errors | [Tutorial 4](docs/tutorials/04-chrono-snapshots.md) + [Recipe: Checkout](docs/recipes/checkout-never-crashes.md) |
| Expose heal/gateway as HTTP | [Tutorial 5](docs/tutorials/05-api-deployment.md) |

## Quick start (60 seconds)

**Requirements:** [Python 3](https://www.python.org/downloads/) (`py` on Windows) and [Node.js](https://nodejs.org/) (V8 under the hood).

```powershell
cd utah_runtime
py -m pip install -r requirements.txt
py main.py examples\hello.js
```

Auto-heal demo (optional context file restores cart state on retry):

```powershell
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

## Core capabilities

| Feature | What it does |
|---------|----------------|
| **Zero-install deps** | URL imports cached in `~/.utah_cache` — no per-project `node_modules` pile |
| **Lazarus** | Catches common JS errors, patches source, retries (up to 5 times) |
| **Semantic Binder** | `Utah.Stripe.charge(...)` → HTTP without an SDK |
| **Chrono-State** | Snapshots orchestrator `context` (cart, txn) and rewinds on failure |
| **HTTP API** | `transmute`, `gateway`, `immortal` endpoints via FastAPI |

## Project layout

```
utah_runtime/
├── core/           # engine, lazarus_patcher, semantic_binder, chrono_snapshot
├── main.py         # CLI orchestrator
├── api.py          # FastAPI service
├── examples/       # hello, broken_reference, semantic_stripe, context JSON
├── tests/          # unittest suite
└── docs/           # English docs (+ ru/, et/, fi/, zh/ trees)
```

## Verify install

```powershell
py -m unittest discover -s tests -v
```

## API server (local)

```powershell
uvicorn api:app --reload --port 8080
```

Interactive OpenAPI UI: `http://localhost:8080/docs`

## Full doc index

- [Documentation hub](docs/README.md)
- [Tutorials](docs/tutorials/README.md)
- [Recipes](docs/recipes/README.md)

## Status

Active engineering stack. Review security boundaries before production ([For CTOs](docs/for-ctos.md)).

## License

MIT — see [LICENSE](LICENSE). Contributions welcome per [CONTRIBUTING.md](CONTRIBUTING.md).