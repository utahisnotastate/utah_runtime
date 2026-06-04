# Examples

| File | Command | Purpose |
|------|---------|---------|
| `hello.js` | `py main.py examples/hello.js` | Minimal successful run |
| `broken_reference.js` | `py main.py examples/broken_reference.js` | Lazarus heals `ReferenceError` |
| `broken_reference.js` + `context_checkout.json` | add `--context examples/context_checkout.json` | Chrono-State rewind demo |
| `semantic_stripe.js` | `py main.py examples/semantic_stripe.js` | `Utah.Stripe.charge` (simulated without API key) |

Restore `broken_reference.js` to the broken version after heal demos if you want to re-run the tutorial.
