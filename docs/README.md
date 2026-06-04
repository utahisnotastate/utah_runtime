# U.T.A.H. Documentation (English)

Hub for the **U.T.A.H.** (Universal Task and Application Handler) runtime. Narrative on this site is **English only**.

- **Translations:** one language per file — listed only on [Available languages](LANGUAGES.md) (not repeated on every page)
- **Conventions:** code, CLI, logs, and API paths stay in English in all locales (they match the program)

## By audience

| Document | Best for |
|----------|----------|
| [For Kids](for-kids.md) | Ages ~8–14, parents, classrooms |
| [For Everyone](for-everyone.md) | Product, support, founders — outcomes not internals |
| [For Developers](for-developers.md) | Architecture, CLI, API, modules, limits |
| [For CTOs](for-ctos.md) | Strategy, risk, TCO, SaaS positioning |
| [Migrating from Node](migrating-from-node.md) | Leaving NPM / Node workflows incrementally |

## Tutorials (~1 hour total)

| # | Tutorial | Time | Outcome |
|---|----------|------|---------|
| 1 | [First run](tutorials/01-first-run.md) | 5 min | Install verified, logs understood |
| 2 | [Lazarus auto-healing](tutorials/02-auto-healing.md) | 10 min | Broken JS healed and retried |
| 3 | [Semantic APIs](tutorials/03-semantic-apis.md) | 15 min | `Utah.*` calls without NPM |
| 4 | [Chrono-State](tutorials/04-chrono-snapshots.md) | 10 min | Context snapshot + rewind |
| 5 | [Deploy the API](tutorials/05-api-deployment.md) | 20 min | FastAPI locally + three endpoints |

Prerequisites: Python 3.10+, Node 18+, terminal. Windows examples use `py`; on macOS/Linux use `python3`.

## Recipes (copy-paste)

| Recipe | Use case |
|--------|----------|
| [Index](recipes/README.md) | All recipes |
| [Heal AI-generated JS](recipes/heal-ai-generated-code.md) | Copilot / LLM output |
| [Stripe without NPM](recipes/stripe-without-npm.md) | `Utah.Stripe.charge` |
| [Checkout that rewinds](recipes/checkout-never-crashes.md) | Cart + Chrono |
| [URL imports](recipes/url-imports-no-node-modules.md) | CDN `import`, global cache |
| [CI transmutation](recipes/ci-transmute.md) | Pipeline quality gate |
| [Add API to registry](recipes/add-api-to-registry.md) | Extend SemanticBinder |
| [Custom orchestrator](recipes/custom-orchestrator.md) | Embed in Python apps |

## Quick reference

[Cheat sheet](QUICK-REFERENCE.md) — CLI flags, env vars, API table, log prefixes, paths.

## Glossary

| Term | Meaning |
|------|---------|
| **U.T.A.H.** | Universal Task and Application Handler |
| **Lazarus** | Deterministic auto-patcher + retry loop |
| **Semantic Binder** | `Utah.Service.action` → HTTP via registry |
| **Chrono-State** | Pickled `context` snapshot before risky runs; rewind after heal |
| **Transmute** | Heal code in memory; return fixed source |
| **Immortal Gateway** | Transmute + Chrono + semantic in one HTTP call |

## Getting help

1. `py -m unittest discover -s tests -v`
2. [Troubleshooting](for-developers.md#troubleshooting)
3. Issues: include OS, `py --version`, `node --version`, exact command, and log excerpt
