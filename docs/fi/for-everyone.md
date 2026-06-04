# U.T.A.H. kaikille (ei-tekninen opas)

Et tarvitse ohjelmoijan taustaa ymmärtääksesi U.T.A.H.:n.

---

## Ongelma

Verkkosovellukset riippuvat **tuhansista tiedostoista** (`node_modules`) ja työkaluista (Node, NPM, Deno):

| Ongelma | Kokemus |
|---------|---------|
| Hidas setup | „Asenna riippuvuudet” kestää |
| Turva | Pieni paketti voi varastaa salaisuuksia |
| Hauraus | Yksi virhe kaataa kaiken |
| SDK-kustannus | Jokainen API = oma paketti |

---

## Mitä U.T.A.H. tekee

1. **Asennukseton** — URL-välimuisti `~/.utah_cache`  
2. **Lazarus** — korjaa yleisiä virheitä, yrittää uudestaan (max 5)  
3. **Semanttiset API:t** — `Utah.Stripe.charge(...)` ilman SDK:ta  
4. **Chrono-State** — tallentaa korin/käyttäjän kontekstin ja palauttaa virheen jälkeen  

---

## Rehelliset rajat

- Ei korvaa Nodea kaikille yhdessä yössä.  
- Ei korjaa kaikkia bugeja.  
- Chrono palauttaa **orkestraattorin contextin**, ei koko JS-muistia.

---

## Käyttötavat

| Tila | Kuvaus |
|------|--------|
| CLI | `py main.py script.js` |
| Transmute API | Korjaa AI-koodia HTTP:llä |
| Gateway | Stripe/Twilio ilman NPM |
| Immortal | Kassa + palautus |

---

## 30 s demo

```powershell
py main.py examples\hello.js
py main.py examples\broken_reference.js --context examples\context_checkout.json
```

---

[CTO:lle](for-ctos.md) · [Kehittäjille](for-developers.md) · [Oppaat](tutorials/README.md)
