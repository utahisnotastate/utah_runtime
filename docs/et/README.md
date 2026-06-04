# U.T.A.H. dokumentatsioon (eesti)

Täielik **U.T.A.H.** (Universal Task and Application Handler) käituskeskkonna dokumentatsioon eesti keeles.

Teised keeled (üks keel lehe kohta): [Available languages](../LANGUAGES.md)

**Reegel:** ühel lehel üks keel. Käsud, teed, API nimed ja koodilõigud jäävad programmi keelde (inglise keeles).

## Sihtrühmade kaupa

| Dokument | Kellele |
|----------|---------|
| [Lastele](for-kids.md) | ~8–14, vanemad, klass — lihtsad võrdlused |
| [Kõigile](for-everyone.md) | Toote, tugi, asutajad — ilma žargoonita |
| [Arendajatele](for-developers.md) | Insenerid — arhitektuur, CLI, API |
| [CTO-dele](for-ctos.md) | Strateegia, riskid, TCO, SaaS |
| [Migratsioon Node'ist](migrating-from-node.md) | NPM-i töövoogudest lahkujad |

## Õpetused

| № | Õpetus | Aeg |
|---|--------|-----|
| 1 | [Esimene käivitus](tutorials/01-first-run.md) | 5 min |
| 2 | [Lazarus autoparandus](tutorials/02-auto-healing.md) | 10 min |
| 3 | [Semantilised API-d](tutorials/03-semantic-apis.md) | 15 min |
| 4 | [Chrono-State hetktõmmised](tutorials/04-chrono-snapshots.md) | 10 min |
| 5 | [API juurutamine](tutorials/05-api-deployment.md) | 20 min |

## Koodiretseptid

| Retsept | Ülesanne |
|---------|----------|
| [Kõik retseptid](recipes/README.md) | Register |
| [AI genereeritud JS parandus](recipes/heal-ai-generated-code.md) | Copilot/LLM vead |
| [Stripe ilma NPM-ita](recipes/stripe-without-npm.md) | `Utah.Stripe.charge` |
| [Kassa tagasikerimisega](recipes/checkout-never-crashes.md) | Ostukorv + Chrono |
| [URL import](recipes/url-imports-no-node-modules.md) | CDN `import` |
| [CI kontroll](recipes/ci-transmute.md) | Pipeline |
| [Uus API registris](recipes/add-api-to-registry.md) | SemanticBinder |

## Kiire viide

- [Šabloonleht](QUICK-REFERENCE.md)

## Sõnastik

| Termin | Tähendus |
|--------|----------|
| **U.T.A.H.** | Universal Task and Application Handler — see käituskeskkond |
| **Lazarus** | Autopatcher: parandab tüüpilisi JS vigu ja proovib uuesti |
| **Semantic Binder** | Muudab `Utah.Stripe.charge(...)` HTTP-ks ilma SDK-ta |
| **Chrono-State** | `context` hetktõmmis enne riskikat sammu; tagasikerimine vea korral |
| **Transmute** | API/voog: parandab koodi mälus ja tagastab teksti |
| **Immortal Gateway** | API: parandus + Chrono + semantika ühes päringus |

## Abi

1. `py -m unittest discover -s tests -v`
2. [Tõrkeotsing](for-developers.md) — jaotis „Tõrkeotsing“
3. Issue: OS, `py --version`, `node --version`, käivituskäsk
