# PANTHEON → spletna stran · navodila

Mapa `pantheon/` prenese artikle iz PANTHEON-a v `data/products.js`. Iz te datoteke berejo
stran **Izdelki** (`trgovina.html`) in `admin.html`. Na strani ni treba ničesar spreminjati.

```
pantheon/
  sync.mjs                  program za sinhronizacijo (Node.js 18+, brez dodatnih paketov)
  nastavitve.json           povezava, imena polj, filter, kategorije  ← to uredite
  dopolnila.json            ročni dodatki po šifri (slika, PDF, boljši opis …)
  primer-izvoz.csv          testni izvoz (Windows-1250, ločeno s ;)
  zazeni-sinhronizacijo.bat zagon na Windows računalniku v podjetju
  gesla-predloga.txt        predloga za gesla → preimenujte v .env
  github-akcija.yml         samodejni nočni zagon → premaknite v .github/workflows/
  VPRASANJA-ZA-STRANKO.md   kaj vprašati stranko
```

> **Dva koraka ročno (enkrat):**
> 1. `pantheon/gesla-predloga.txt` → kopirajte v `pantheon/.env` in vpišite podatke.
> 2. `pantheon/github-akcija.yml` → premaknite v `.github/workflows/pantheon-sinhronizacija.yml`.

## 1. Preizkus brez PANTHEON-a (deluje takoj)

```
node pantheon/sync.mjs --vir datoteka --datoteka pantheon/primer-izvoz.csv --suho
```
`--suho` samo izpiše, kaj bi se zgodilo. Brez `--suho` zapiše `data/products.js`
(prejšnjo različico shrani v `pantheon/products.prejsnji.js`).

## 2. Ko stranka pošlje izvoz šifranta (Excel)

1. V Excelu: **Datoteka → Shrani kot → CSV (ločeno s podpičji)**. Šumniki in Windows kodiranje delujejo.
2. V `nastavitve.json` → `polja` vpišite **točna imena stolpcev** iz prve vrstice izvoza.
3. `filter.polje` = stolpec, ki pove »za splet« (če ga ni, pustite `""`).
4. `kategorije`: levo klasifikacija iz PANTHEON-a, desno kategorija na strani. `false` = nikoli na splet.
   `"neznaneKategorije": "preskoci"` pomeni: artikel z neznano klasifikacijo se ne objavi in se izpiše v opozorilih.
5. Zaženite z `--suho`, preverite izpis, nato brez `--suho`.

## 3. Ko je API (PAWS) odprt

1. Kopirajte `pantheon/gesla-predloga.txt` → `pantheon/.env` in vpišite URL, uporabnika, geslo, bazo.
2. V `nastavitve.json → api` preverite **poti** (prijava, artikli, slike) po Swaggerju strankinega API-ja
   (partner vam ga pokaže; običajno `<naslov>/swagger`). Vrednosti so zdaj predloga.
3. Preverite povezavo in poglejte, kako se polja imenujejo:
   ```
   node pantheon/sync.mjs --vir api --test-povezave
   ```
   Izpiše prvi artikel. Imena polj (npr. `acIdent`, `acName`, `acClassif`, `acUM` …) vpišite v `polja`.
4. `node pantheon/sync.mjs --vir api --suho` → preverite → `node pantheon/sync.mjs --vir api`.

## 4. Samodejno posodabljanje

**A) GitHub (če je API dosegljiv z interneta)** — priporočeno
0. Premaknite `pantheon/github-akcija.yml` v `.github/workflows/pantheon-sinhronizacija.yml`.
1. GitHub → repozitorij → **Settings → Secrets and variables → Actions → New repository secret**:
   `PANTHEON_URL`, `PANTHEON_UPORABNIK`, `PANTHEON_GESLO`, `PANTHEON_BAZA` (po potrebi `PANTHEON_ZETON`).
2. V `nastavitve.json` nastavite `"vir": "api"`.
3. Zavihek **Actions → PANTHEON sinhronizacija → Run workflow** za prvi zagon.
   Nato teče sam vsako noč. Če pride do napake, GitHub pošlje e-pošto in stran ostane nespremenjena.

**B) Računalnik v podjetju (če API ni dosegljiv z interneta)**
1. Na računalnik namestite Node.js in Git, klonirajte repozitorij, ustvarite `pantheon/.env`.
2. Zaženite `pantheon\zazeni-sinhronizacijo.bat` (prenese artikle in jih objavi na GitHub).
3. V **Razporejevalniku opravil** (Task Scheduler) ga nastavite na vsak dan ob 2:00.

## 5. Varovalke

- Če ni nobenega artikla ali jih je naenkrat **več kot 50 % manj** kot prej, se **nič ne zapiše**
  (npr. napačen filter). Če je padec pravilen: `--prisili` (na GitHubu kljukica »prisili« pri ročnem zagonu).
- Če se nič ni spremenilo, se datoteka ne prepiše (ni nepotrebnih objav).
- Besedilo iz PANTHEON-a se na strani vedno prikaže kot besedilo (ne more »pokvariti« strani).
- Gesla so samo v `.env` (lokalno, ni na GitHubu) ali v GitHub Secrets.

## 6. Ročni dodatki

V `dopolnila.json` po **šifri** dodate, česar v PANTHEON-u ni ali je za splet slabše:
```json
"TG-1400": { "img": "slike/izdelki/tg-1400.jpg", "pdf": "dokumenti/tg-1400.pdf", "temp": 1400, "badge": "own" }
```
Slike dajte v `slike/izdelki/`, tehnične liste v `dokumenti/`.
Če ima artikel v PANTHEON-u v polju za sliko samo ime datoteke (npr. `tg-1400.jpg`), se samodejno išče v `slike/izdelki/`.

## Opomba za admin.html

Ko teče sinhronizacija, je **PANTHEON glavni vir**. Spremembe, narejene v `admin.html`,
bo naslednja sinhronizacija prepisala — artikle urejajte v PANTHEON-u, dodatke za splet pa v `dopolnila.json`.
