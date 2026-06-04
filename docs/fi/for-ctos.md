# U.T.A.H. CTO:lle

## Yhteenveto

U.T.A.H. on JavaScriptin control plane kolmea Node/NPM-kustannusta vastaan:

1. Riippuvuuspöhinä → globaali välimuisti + semanttinen API  
2. Hauras suoritus → Lazarus + rajatut uudelleenyritykset  
3. Kadonnut tila → Chrono context -palautus  

Tänään Node/V8-kääre; `Utah.*`-sopimukset säilyvät moottorinvaihdossa.

## SaaS

| Tuote | Endpoint | Hinnoittelu (ohje) |
|-------|----------|-------------------|
| Transmutation | `/transmute` | $0.01 / onnistunut korjaus |
| Gateway | `/gateway` | $99–4999 / kk |
| Immortal | `/immortal` | $0.05 / txn |

**Immortal-viesti:** *„Checkout-virhe ei tyhjennä koria — korjaamme ja palautamme ennen spinneriä.”*

## Riskit

| Riski | Lievennys |
|-------|-----------|
| Huonot patchit | Max 5, CI-review |
| Rekisteri vs vendor | Versiointi, sopimustestit |
| Node = OS | Kontti, firewall |
| Chrono ≠ full heap | Dokumentoi + session store |

## KPI (pilotti)

Heal rate, mean attempts, cache hit, context restore, p95 latency.

[Siirtyminen](migrating-from-node.md)
