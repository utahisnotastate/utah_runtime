# U.T.A.H. CTO-dele ja tehnilistele juhtidele

## Kokkuvõte

**U.T.A.H.** on JavaScripti control plane, mis lööb kolme Node/NPM ajastu kuluallika vastu:

1. **Sõltuvuste paisumine** — globaalne URL vahemälu + semantiline API marsruutimine.
2. **Habrane käivitus** — Lazarus deterministlik parandus (piiratud kordused).
3. **Kaotatud tehingu olek** — Chrono context tagasikerimine veateel.

Täna **Node/V8** ümbris (madal migratsioonirisk); `Utah.*` ja API võimaldavad hiljem mootori vahetust.

---

## Positsioneerimine

| Dimensioon | Node/NPM | U.T.A.H. |
|------------|----------|----------|
| Sõltuvused | 10³–10⁵ faili repo kohta | Globaalne vahemälu + intent-API |
| Viga | Protsess sureb, 500 | Parandus + kordus + context |
| API integratsioon | Versioonitud SDK | Register + HTTP süntees |
| Esimene käivitus | `npm install` | `py main.py app.js` |

**Sõnum:** *„Me ei asenda JavaScripti oskust — me asendame katkise torustiku selle ümber.“*

---

## Build / buy / wrap

| Variant | Millal |
|---------|--------|
| **Wrap (nüüd)** | Node + V8 |
| **Build** | Oma isolate + õigused (12–24+ kuud) |
| **Buy** | Hallatud Transmute / Gateway / Immortal |

Faasid: CI transmute pilt → sisemised tööriistad → Immortal kassa → oma mootor pärast ROI-d.

---

## SaaS liinid

| Toode | Endpoint | Hind (orientiir) |
|-------|----------|------------------|
| **Transmutation API** | `/api/v1/transmute` | $0.01 / parandus |
| **Universal SDK Gateway** | `/api/v1/gateway` | $99–$4999 / kuu |
| **Immortal Gateway** | `/api/v1/immortal` | $0.05 / txn |

**Immortal pitch:** *„Kui backend kukub kassas, külmutame päringu, patchime, kerime korvi tagasi ja lõpetame enne spinnerit.“*

---

## Riskiregister

| Risk | Tõsidus | Leevendus |
|------|---------|-----------|
| Halvad Lazarus patchid | Keskmine | Max 5 katset; CI review |
| Register vs vendor API | Keskmine | Versioonid; lepingutestid |
| Node = OS õigused | Kõrge | Kontainer, non-root |
| Chrono ≠ täielik mälu | Keskmine | Dokumentatsioon + session store |
| Supply chain | Madal | Pin `requirements.txt` |

---

## TCO ja KPI

Modelleeri säästetud tunnid `npm install` / SDK major upgrade vs Cloud Run + register hooldus.

Piloot KPI-d: heal rate, mean attempts, cache hit, context restore, p95 latentsus.

---

## Otsustusmaatriks

| Olukord | Soovitus |
|---------|----------|
| Palju Stripe/Twilio SDK | Gateway pilt non-prod |
| LLM CI-s | Transmute API |
| Kõrge cart abandon 500 | Immortal + Chrono |
| Reguleeritud bare-metal | Oota sandbox tugevdamist |

---

[Migratsioon](migrating-from-node.md) · [Arendajatele](for-developers.md)
