# Termogradnje — spletna stran s trgovino

Statična stran, pripravljena za GitHub Pages (ali katerikoli statični hosting).

## Struktura

| Datoteka | Namen |
|---|---|
| `index.html` | Glavna stran (3D predstavitev podjetja) |
| `trgovina.html` | Spletna trgovina — naročilo na predračun |
| `admin.html` | Urejanje izdelkov (za podjetje, brez znanja kode) |
| `data/products.js` | Katalog izdelkov — edini vir podatkov za trgovino |
| `vendor/three.min.js` | Three.js (r128), lokalna kopija za 3D prizor na `index.html` — ni odvisnosti od zunanjega CDN-ja, hitrejši in zanesljivejši nalog |

## Kako deluje trgovina

Kupec doda materiale v košarico in odda naročilo z obrazcem (podjetje, davčna,
naslov, način prevzema, GDPR soglasje). Trgovina ustvari številko naročila
(npr. `TG-20260821-4F7K`) in naročilo odda:

1. **Formspree** (priporočeno) — naročilo prispe na e-pošto podjetja kot
   strukturirano sporočilo. Nastavitev: ustvarite brezplačen obrazec na
   [formspree.io](https://formspree.io), endpoint (npr.
   `https://formspree.io/f/abcdwxyz`) vpišite v `data/products.js` →
   `formEndpoint`.
2. **Fallback brez nastavitev** — če endpoint ni nastavljen (ali odpove), se
   kupcu odpre e-poštni odjemalec s celotnim, že sestavljenim naročilom na
   `orderEmail`.

Plačil na strani ni — podjetje kupcu pošlje **predračun (UPN)**, kar je
standarden slovenski B2B postopek in ne zahteva plačilnega procesorja.

## Urejanje izdelkov (za podjetje)

1. Odprite `admin.html` (deluje tudi lokalno, brez interneta).
2. Dodajte/uredite/skrijte izdelke — spremembe se samodejno shranjujejo kot
   osnutek v brskalniku.
3. Kliknite **Izvozi products.js** → prenese se posodobljena datoteka.
4. Z njo zamenjajte `data/products.js` v repozitoriju (ali jo pošljite
   vzdrževalcu strani). Po objavi so spremembe takoj vidne.

Prazna cena pomeni »cena po ponudbi« — izdelek se lahko doda v košarico,
znesek pa se določi na predračunu.

Nastavitve v `data/products.js`: `vat` (stopnja DDV), `freeShip` (prag za
brezplačno dostavo, brez DDV), `orderEmail`, `formEndpoint`.

## Objava na GitHub Pages

```bash
git init && git add . && git commit -m "Termogradnje web + trgovina"
# ustvarite repozitorij na GitHubu, nato:
git remote add origin git@github.com:UPORABNIK/REPO.git
git push -u origin main
# GitHub → Settings → Pages → Deploy from branch → main / root
```

Po želji dodajte CNAME za lastno domeno (enako kot pri vaših ostalih straneh).

## Opombe

- `admin.html` nima gesla (statični hosting ne omogoča prave avtentikacije).
  Ne škodi, če je javno dostopen — ureja samo lokalni osnutek in ne more
  spreminjati objavljene strani — a če želite, ga iz produkcijskega repo-ja
  izpustite in ga podjetju predajte kot lokalno datoteko.
- Cene v `data/products.js` so **vzorčne** — pred objavo jih zamenjajte s
  pravimi (prek admin.html ali ročno).
- Trgovina deluje tudi neposredno s file:// (za lokalni pregled), ker se
  katalog nalaga kot skripta in ne prek fetch.

## Izdelki iz PANTHEON-a (samodejno)

Artikli se lahko samodejno prenašajo iz Datalab PANTHEON-a v `data/products.js`.
Vse je v mapi `pantheon/` — navodila: `pantheon/NAVODILA.md`,
vprašanja za stranko: `pantheon/VPRASANJA-ZA-STRANKO.md`.
Hiter preizkus: `node pantheon/sync.mjs --vir datoteka --datoteka pantheon/primer-izvoz.csv --suho`
