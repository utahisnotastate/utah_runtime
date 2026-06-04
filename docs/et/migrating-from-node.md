# Migratsioon Node.js, Deno ja NPM-ist

**Järk-järgult** üleminek U.T.A.H.-ile — mitte ohtlik „big bang“.

---

## Filosoofia

| Node/NPM harjumus | U.T.A.H. |
|-------------------|----------|
| `npm install` | Sageli mitte midagi; URL → `~/.utah_cache` |
| `npm install stripe` | `Utah.Stripe.charge` + `UTAH_API_KEY` |
| `package.json` skriptid | `py main.py src/index.js` |
| Krahš | Lazarus + Chrono |
| `node app.js` | Endiselt Node — **sama süntaks**, teine ümbris |

---

## Faas 0: Inventuur (1 päev)

- [ ] Sisendfailid
- [ ] Sõltuvused ainult HTTP API jaoks → Semantic Binder
- [ ] Bundler, React, native → jää Node'i
- [ ] Kriitilised voogud → Chrono

---

## Faas 1: Ilma `node_modules` (nädal 1)

```javascript
import { something } from "https://esm.sh/package@1.0.0";
```

```powershell
py main.py index.js
```

[URL import](recipes/url-imports-no-node-modules.md).

---

## Faas 2: SDK asendus (nädalad 2–3)

```javascript
const result = await Utah.Stripe.charge({ amount: 500, currency: "usd" });
```

[Stripe ilma NPM](recipes/stripe-without-npm.md).

---

## Faas 3: Talvikkus

```powershell
py main.py checkout.js --context session\cart.json
```

---

## Faas 4: CI + AI

[CI transmute](recipes/ci-transmute.md).

---

## Mida mitte migreerida veel

- Suur React/Next + webpack/vite
- `node-gyp` native
- Sub-ms latentsus

---

## Tagasipööramine

`node app.js` töötab endiselt. Hoia `package.json`, kuni faas 2 on tõestatud.

---

## Õpetused

1. [Esimene käivitus](tutorials/01-first-run.md) … 5. [API](tutorials/05-api-deployment.md)
