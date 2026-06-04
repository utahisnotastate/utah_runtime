# U.T.A.H. lastele (ja täiskasvanutele, kes armastavad lihtsaid lugusid)

## Mis on U.T.A.H.?

**U.T.A.H.** tähendab **Universal Task and Application Handler** („ülesannete ja rakenduste universaalne käitleja“).

Mõtle **võluvannaköögile** arvutiprogrammide jaoks.

Sa kirjutad **retsepti** (see on sinu kood). Köök loeb selle, toob turvaliselt õiged asjad, küpsetab tordi, ja kui sa sõnas vea teed — **parandab retsepti** ja proovib uuesti, selle asemel et kõik plahvatada.

---

## Lugu 1: Porrune põrand (miks me ei vaja NPM-i)

**Vana viis (nagu NPM ja `node_modules`):**

Sa tahad küpsetada ühe tükikese koogi. Arvuti ütleb:

> „Sõida 500 farmi. Too koju 50 000 kotti. Kalluta kõik magamistoa põrandale.“

Mõnikord on kotis **halb muna** (pahatahtlik programm). Mõnikord „talunik“ tuleb majja ja **varastab rahakoti**, kui sa küpsetad.

**U.T.A.H. viis:**

Sa paned retsepti lauale. Köök võtab **täpselt** selle, mis vaja, ühest **lukustatud laost**, paneb **klaaskasti** ja küpsetab. Põrand jääb puhtaks.

---

## Lugu 2: Võlu-kõrvaklapid (semantilised API-d)

Sa mängid mängu. Tegelane räägib **hispaania keeles**.

- **Vanad arvutid:** peata mäng, osta sõnastik, tõlgi sõna-sõnalt, tule tagasi.
- **U.T.A.H.:** kisub **võlu-kõrvaklapid**. Ütled „ütle tere“ — klapid räägivad hispaania keeles.

Koodis, selle asemel et installida suur `stripe` pakett:

```javascript
await Utah.Stripe.charge({ amount: 500 });
```

U.T.A.H. mõistab **kavatsust** ja räägib internetiga õigesti.

---

## Lugu 3: Võlu-kaamera (Chrono-State)

Sa ehitad torni **klaaskuubikutest** (programmi mälu — nagu poe ostukorv).

- **Vanad arvutid:** libised → **PÕRGE** → torn puruneb → alusta otsast.
- **U.T.A.H.:** **kaamera** teeb pildi enne iga riskantset klotti. Libised → **VÄLK** → torn on taas nagu enne viga → proovid uuesti.

Sa ei pruugi isegi märgata, et midagi läks valesti.

---

## Lugu 4: Auto, mis end parandab (Lazarus)

Sul on **ise sõitev mänguauto**.

Ratas kukub maha.

- **Tavaline auto:** piiksupiiks igavesti.
- **Lazarus auto:** peatab aja, võtab pagasiruumist uue ratta, kinnitab ja sõidab edasi.

Sa näed ainult seda, et auto **jõuab finišisse**.

---

## Proovi ise (koos täiskasvanuga)

1. Paigalda **Python** ja **Node.js**.
2. Ava terminal kaustas `utah_runtime`.
3. Käivita:

```powershell
py main.py examples\hello.js
```

4. „Katki“ näide:

```powershell
py main.py examples\broken_reference.js
```

Logides: **viga** → **Lazarus parandab** → **edu**.

---

## Reeglid noortele ehitajatele

1. **Ära pane päris paroole** koodi, mida jagad.
2. **Küsi täiskasvanult** enne päris makseid või SMS-e API kaudu.
3. Arvutid on võimsad — ole võrgus **lahke** ja **ettevaatlik**.

---

## Edasi

- Täiskasvanu ilma koodita? → [Kõigile](for-everyone.md)
- Rohkem harjutust? → [Õpetus 1](tutorials/01-first-run.md)
