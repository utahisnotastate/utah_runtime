# U.T.A.H. dokumentaatio (suomi)

Täydellinen **U.T.A.H.** (Universal Task and Application Handler) -dokumentaatio suomeksi.

Muut kielet (yksi kieli per sivu): [Available languages](../LANGUAGES.md)

**Sääntö:** yksi kieli per sivu. Komennot, polut, API-nimet ja koodi pysyvät ohjelman kielellä (englanniksi).

## Kohderyhmät

| Dokumentti | Kenelle |
|------------|---------|
| [Lapsille](for-kids.md) | ~8–14, vanhemmat, luokat |
| [Kaikille](for-everyone.md) | Tuote, tuki, perustajat |
| [Kehittäjille](for-developers.md) | Arkkitehtuuri, CLI, API |
| [CTO:lle](for-ctos.md) | Strategia, riskit, TCO |
| [Siirtyminen Node:sta](migrating-from-node.md) | NPM-työnkulut |

## Oppaat

| № | Oppaus | Aika |
|---|--------|------|
| 1 | [Ensimmäinen ajo](tutorials/01-first-run.md) | 5 min |
| 2 | [Lazarus](tutorials/02-auto-healing.md) | 10 min |
| 3 | [Semanttiset API:t](tutorials/03-semantic-apis.md) | 15 min |
| 4 | [Chrono-State](tutorials/04-chrono-snapshots.md) | 10 min |
| 5 | [API käyttöönotto](tutorials/05-api-deployment.md) | 20 min |

## Reseptit

| Resepti | Tehtävä |
|---------|---------|
| [Kaikki](recipes/README.md) | Hakemisto |
| [AI JS korjaus](recipes/heal-ai-generated-code.md) | LLM-virheet |
| [Stripe ilman NPM](recipes/stripe-without-npm.md) | `Utah.Stripe.charge` |
| [Kassa palautuksella](recipes/checkout-never-crashes.md) | Ostoskori |
| [URL-import](recipes/url-imports-no-node-modules.md) | CDN |
| [CI transmute](recipes/ci-transmute.md) | Putki |
| [Uusi API](recipes/add-api-to-registry.md) | Rekisteri |
| [Oma orkestraattori](recipes/custom-orchestrator.md) | Python |

## Sanasto

| Termi | Merkitys |
|-------|----------|
| **U.T.A.H.** | Universal Task and Application Handler |
| **Lazarus** | Automaattinen korjaus + uudelleenyritys |
| **Semantic Binder** | `Utah.*` → HTTP ilman SDK:ta |
| **Chrono-State** | `context`-tilannekuva ja palautus |
| **Transmute** | Korjaus muistissa, palauttaa lähteen |
| **Immortal Gateway** | Korjaus + Chrono + semantiikka |

## Apua

1. `py -m unittest discover -s tests -v`  
2. [Vianetsintä](for-developers.md) — osio „Vianetsintä”  
3. Issue: OS, Python/Node versiot, komento, lokikatkelma
