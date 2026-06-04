# U.T.A.H. kõigile (mittetehniline juhend)

Programmeerija ei pea olema, et mõista, mida U.T.A.H. teeb ja miks meeskonnad seda kasutavad.

---

## Probleem lihtsas keeles

Kaasaegsed veebirakendused sõltuvad **tuhandetest väikestest failidest** (`node_modules`) ja tööriistadest (Node.js, NPM, Deno). Sellest kasvab:

| Probleem | Tunne |
|----------|-------|
| Aeglane seadistus | „Paigalda sõltuvused“ — tunnid |
| Turvarisk | Väike pakett võib varastada saladusi |
| Habras käivitus | Üks kirjaviga — kogu rakendus kukub |
| SDK maksud | Iga API (maksed, SMS) — oma pakett ja uuendused |

Ettevõtted kaotavad **aega**, **raha** ja **klientide usaldust**, kui kassa ebaõnnestub.

---

## Mida U.T.A.H. teeb selle asemel

U.T.A.H. on **ümbris** JavaScripti käivitamise ümber nelja võimekusega:

### 1. Sõltuvused ilma installita

- Paljude stsenaariumide puhul `package.json` pole kohustuslik.
- **URL** importe hoitakse üks kord masinas (ühine „ladu“).

### 2. Lazarus autoparandus

Tüüpiliste vigade korral võib U.T.A.H. **parandada ja korrata** — kuni 5 korda.

### 3. Semantilised API-d (ilma SDK-ta)

Arendaja kirjutab kavatsuse:

`Utah.Stripe.charge(...)`

U.T.A.H. teeb õige veebipäringu. Palju NPM API pakette saab **eemaldada**.

### 4. Chrono-State hetktõmmised

Enne riskikat sammu salvestatakse **ärikontekst** (ostukorv, kasutaja, tehing). Vea ja paranduse korral taastatakse **kontekst**.

---

## Kellele kasulik

| Roll | Kasu |
|------|------|
| **Toode** | Vähem „mul töötab“; kiiremad katsed |
| **Tugi** | Selged logid (`[U.T.A.H. ...]`, `[LAZARUS ...]`) |
| **Turvalisus** | Väiksem rünnakupind kui hiiglaslik `node_modules` |
| **Finants** | API paranduse või marsruutimise eest |

---

## Mida U.T.A.H. **ei** ole (ausalt)

- **Ei** asenda Node.js üleöö kõigi jaoks.
- **Ei** paranda kõiki vigu — ainult Lazarus teadaolevaid.
- **Ei** keri tagasi kogu JS mäluruumi — Chrono taastab **teie antud context** (korv, sessioon).

---

## Igapäevane kasutus

| Režiim | Kirjeldus |
|--------|-----------|
| **CLI** | `py main.py myscript.js` |
| **Parandus teenusena** | HTTP API katkise AI koodi jaoks |
| **API lüüs** | Stripe/Twilio ilma SDK-ta |
| **Immortal kassa** | Parandus + Chrono ühes päringus |

---

## 30-sekundiline demo

```powershell
py main.py examples\hello.js
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

---

## Kommertstooted

| Toode | Sõnum |
|-------|-------|
| **Transmutation API** | AI koodi parandus odavalt |
| **Universal SDK Gateway** | Ilma Stripe/Twilio NPM uuendusteta |
| **Immortal Gateway** | Kassa kontekst peab vea üle |

Rohkem juhtimisele: [CTO-dele](for-ctos.md).

---

## Edasi

- [Lastele](for-kids.md) · [Arendajatele](for-developers.md) · [Migratsioon](migrating-from-node.md) · [Õpetused](tutorials/README.md)
