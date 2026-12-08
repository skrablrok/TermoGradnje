#!/usr/bin/env node
/* ============================================================================
   PANTHEON → SPLETNA STRAN  ·  sinhronizacija artiklov
   ----------------------------------------------------------------------------
   Prebere artikle iz Datalab PANTHEON-a in iz njih zgradi data/products.js,
   ki ga uporabljata stran Izdelki (trgovina.html) in admin.html.

   Dva vira:
     • api       – neposredno iz PANTHEON Web Service (PAWS), samodejno
     • datoteka  – iz izvoza (CSV ali JSON), npr. "Izvozi v Excel → shrani kot CSV"

   Primeri:
     node pantheon/sync.mjs --vir datoteka --datoteka pantheon/primer-izvoz.csv --suho
     node pantheon/sync.mjs --vir datoteka --datoteka izvoz.csv
     node pantheon/sync.mjs --vir api
     node pantheon/sync.mjs --vir api --test-povezave

   Zastavice:
     --suho            ne zapiše ničesar, samo izpiše, kaj bi se zgodilo
     --prisili         zapiše tudi, če je artiklov bistveno manj kot prej
     --test-povezave   samo preveri prijavo in izpiše prvi artikel (polja)
     --izhod <pot>     drugam kot data/products.js

   Gesla NIKOLI ne pišite v nastavitve.json. Uporabite okoljske spremenljivke
   (na GitHubu: Settings → Secrets) ali lokalno datoteko pantheon/.env:
     PANTHEON_URL, PANTHEON_UPORABNIK, PANTHEON_GESLO, PANTHEON_BAZA, PANTHEON_ZETON
   Potrebuje Node.js 18 ali novejši. Brez dodatnih paketov.
   ========================================================================== */
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const DIR = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(DIR, '..');

/* ---------- argumenti ---------- */
const argv = process.argv.slice(2);
const flag = n => argv.includes('--' + n);
const opt = (n, d) => { const i = argv.indexOf('--' + n); return i >= 0 && argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : d; };

const log = (...a) => console.log(...a);
const fail = (msg, code = 1) => { console.error('\n✖ ' + msg + '\n'); process.exit(code); };

/* ---------- .env (lokalno) ---------- */
const envFile = path.join(DIR, '.env');
if (fs.existsSync(envFile)) {
  for (const line of fs.readFileSync(envFile, 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/);
    if (m && !(m[1] in process.env)) process.env[m[1]] = m[2].replace(/^["']|["']$/g, '');
  }
}

/* ---------- nastavitve ---------- */
const CFG_PATH = path.join(DIR, 'nastavitve.json');
if (!fs.existsSync(CFG_PATH)) fail('Manjka pantheon/nastavitve.json');
let CFG;
try { CFG = JSON.parse(fs.readFileSync(CFG_PATH, 'utf8')); }
catch (e) { fail('pantheon/nastavitve.json ni veljaven JSON: ' + e.message); }

const VIR = opt('vir', CFG.vir || 'datoteka');
const OUT = path.resolve(ROOT, opt('izhod', CFG.izhod || 'data/products.js'));
const DRY = flag('suho');

/* ---------- pomožne ---------- */
const getPath = (obj, p) => !p ? obj : String(p).split('.').reduce((o, k) => (o == null ? undefined : o[k]), obj);
const str = v => (v == null ? '' : String(v)).replace(/\s+/g, ' ').trim();
function num(v) {
  if (v == null || v === '') return null;
  if (typeof v === 'number') return isFinite(v) ? v : null;
  let s = String(v).replace(/[^\d,.\-]/g, '');
  if (!s) return null;
  // slovenski zapis 1.234,56 ali 1234,56
  if (s.includes(',') && s.lastIndexOf(',') > s.lastIndexOf('.')) s = s.replace(/\./g, '').replace(',', '.');
  else s = s.replace(/,/g, '');
  const n = parseFloat(s);
  return isFinite(n) ? n : null;
}
const slug = s => str(s).toLowerCase()
  .replace(/[čć]/g, 'c').replace(/š/g, 's').replace(/ž/g, 'z').replace(/đ/g, 'd')
  .normalize('NFD').replace(/[̀-ͯ]/g, '')
  .replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '') || 'artikel';
const fill = (tpl, vars) => typeof tpl === 'string'
  ? tpl.replace(/\{([A-Z_]+)\}/g, (_, k) => (vars[k] ?? ''))
  : Array.isArray(tpl) ? tpl.map(t => fill(t, vars))
  : tpl && typeof tpl === 'object' ? Object.fromEntries(Object.entries(tpl).map(([k, v]) => [k, fill(v, vars)]))
  : tpl;
const truthy = (v, list) => {
  const s = str(v).toLowerCase();
  return (list || ['d', 'da', 'true', '1', 'x', 'yes', 'y']).map(x => String(x).toLowerCase()).includes(s);
};

/* ---------- branje datoteke (CSV / JSON), tudi Windows-1250 ---------- */
function decode(buf) {
  if (buf[0] === 0xEF && buf[1] === 0xBB && buf[2] === 0xBF) return buf.subarray(3).toString('utf8');
  if (buf[0] === 0xFF && buf[1] === 0xFE) return new TextDecoder('utf-16le').decode(buf.subarray(2));
  try { return new TextDecoder('utf-8', { fatal: true }).decode(buf); }
  catch { return new TextDecoder('windows-1250').decode(buf); }   // izvozi iz Excela v SLO okolju
}
function parseCSV(text) {
  const first = text.split(/\r?\n/)[0] || '';
  const sep = [';', '\t', ','].map(c => [c, first.split(c).length]).sort((a, b) => b[1] - a[1])[0][0];
  const rows = []; let row = [], cell = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"') { if (text[i + 1] === '"') { cell += '"'; i++; } else q = false; }
      else cell += c;
    } else if (c === '"') q = true;
    else if (c === sep) { row.push(cell); cell = ''; }
    else if (c === '\n' || c === '\r') {
      if (c === '\r' && text[i + 1] === '\n') i++;
      row.push(cell); cell = '';
      if (row.some(x => x.trim() !== '')) rows.push(row);
      row = [];
    } else cell += c;
  }
  row.push(cell); if (row.some(x => x.trim() !== '')) rows.push(row);
  if (!rows.length) return [];
  const head = rows[0].map(h => h.trim());
  return rows.slice(1).map(r => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ''])));
}
function readFileSource(p) {
  const file = path.resolve(process.cwd(), p);
  if (!fs.existsSync(file)) fail('Datoteka ne obstaja: ' + file);
  const ext = path.extname(file).toLowerCase();
  if (ext === '.xlsx' || ext === '.xls') fail('Excel datoteke shranite kot CSV (Datoteka → Shrani kot → CSV (ločeno s podpičji)).');
  const text = decode(fs.readFileSync(file));
  if (ext === '.json') {
    const j = JSON.parse(text);
    return Array.isArray(j) ? j : (getPath(j, CFG.api?.artikli?.seznam) || j.items || j.data || []);
  }
  return parseCSV(text);
}

/* ---------- PANTHEON Web Service (PAWS) ---------- */
async function readApi({ onlyTest = false } = {}) {
  const A = CFG.api || {};
  const base = (process.env.PANTHEON_URL || A.url || '').replace(/\/+$/, '');
  if (!base) fail('Manjka naslov API-ja (PANTHEON_URL).');
  const vars = {
    UPORABNIK: process.env.PANTHEON_UPORABNIK || '',
    GESLO: process.env.PANTHEON_GESLO || '',
    BAZA: process.env.PANTHEON_BAZA || A.baza || '',
    ZETON: process.env.PANTHEON_ZETON || ''
  };
  let cookie = '';
  const headers = () => {
    const h = { 'Accept': 'application/json', 'Content-Type': 'application/json' };
    if (vars.ZETON) h[A.glavaZetona || 'Authorization'] = fill(A.oblikaZetona || 'Bearer {ZETON}', vars);
    if (cookie) h['Cookie'] = cookie;
    Object.assign(h, fill(A.dodatneGlave || {}, vars));
    return h;
  };
  async function call(def, extra = {}) {
    const method = (def.metoda || 'GET').toUpperCase();
    let url = base + fill(def.pot, { ...vars, ...extra });
    const init = { method, headers: headers(), signal: AbortSignal.timeout((A.casovnaOmejitevSekund || 60) * 1000) };
    if (def.telo && method !== 'GET') init.body = JSON.stringify(fill(def.telo, { ...vars, ...extra }));
    if (def.parametri) {
      const qs = new URLSearchParams(fill(def.parametri, { ...vars, ...extra }));
      url += (url.includes('?') ? '&' : '?') + qs;
    }
    let res;
    try { res = await fetch(url, init); }
    catch (e) { fail(`Povezava na ${url} ni uspela (${e.cause?.code || e.message}). Je strežnik dosegljiv od tu?`); }
    const setCookie = res.headers.getSetCookie?.() || [];
    if (setCookie.length) cookie = setCookie.map(c => c.split(';')[0]).join('; ');
    const text = await res.text();
    if (!res.ok) fail(`${method} ${def.pot} → HTTP ${res.status}\n${text.slice(0, 400)}`);
    try { return text ? JSON.parse(text) : null; } catch { return text; }
  }

  /* prijava (če ni že žetona) */
  if (!vars.ZETON && A.prijava?.pot) {
    if (!vars.UPORABNIK) fail('Manjka PANTHEON_UPORABNIK / PANTHEON_GESLO.');
    const r = await call(A.prijava);
    const tok = typeof r === 'string' ? r.replace(/^"|"$/g, '') : getPath(r, A.prijava.zeton);
    if (tok) vars.ZETON = String(tok);
    else if (!cookie) fail('Prijava je uspela, a v odgovoru ni žetona. Preverite api.prijava.zeton v nastavitvah.');
    log('✓ prijava v PANTHEON uspela');
  }

  /* artikli (s straničenjem, če je nastavljeno) */
  const D = A.artikli;
  if (!D?.pot) fail('Manjka api.artikli.pot v nastavitvah.');
  const all = [];
  const size = D.velikostStrani || 0;
  for (let page = D.prvaStran ?? 1, guard = 0; guard < 1000; page++, guard++) {
    const r = await call(D, { STRAN: page, VELIKOST: size, ZAMIK: (page - (D.prvaStran ?? 1)) * size });
    const list = getPath(r, D.seznam) || (Array.isArray(r) ? r : []);
    if (!Array.isArray(list)) fail('Odgovor za artikle ni seznam. Preverite api.artikli.seznam.');
    all.push(...list);
    if (onlyTest) break;
    if (!size || list.length < size) break;
  }
  if (onlyTest) {
    log('\nPrvi artikel iz PANTHEON-a (uporabite imena polj v nastavitve.json → polja):\n');
    log(JSON.stringify(all[0] ?? null, null, 2));
    process.exit(0);
  }
  log(`✓ prenesenih ${all.length} artiklov iz PANTHEON-a`);

  /* slike (neobvezno): shrani v slike/izdelki/<id>.jpg */
  if (A.slike?.pot && CFG.slike?.prenesi) {
    const dir = path.resolve(ROOT, CFG.slike.mapa || 'slike/izdelki');
    fs.mkdirSync(dir, { recursive: true });
    let n = 0;
    for (const it of all) {
      const ident = str(getPath(it, CFG.polja.sifra));
      if (!ident) continue;
      try {
        const r = await call(A.slike, { IDENT: encodeURIComponent(ident) });
        const b64 = typeof r === 'string' ? r : getPath(r, A.slike.polje);
        if (!b64) continue;
        const buf = Buffer.from(String(b64).replace(/^data:[^,]+,/, ''), 'base64');
        if (buf.length < 200) continue;
        if (!DRY) fs.writeFileSync(path.join(dir, slug(ident) + '.jpg'), buf);
        it.__slika = (CFG.slike.mapa || 'slike/izdelki') + '/' + slug(ident) + '.jpg';
        n++;
      } catch { /* brez slike */ }
    }
    log(`✓ slik: ${n}`);
  }
  return all;
}

/* ---------- preslikava PANTHEON → izdelek na strani ---------- */
function mapItems(rows) {
  const F = CFG.polja || {};
  const KAT = CFG.kategorije || {};
  const extras = fs.existsSync(path.join(DIR, 'dopolnila.json'))
    ? JSON.parse(fs.readFileSync(path.join(DIR, 'dopolnila.json'), 'utf8')) : {};
  const warn = [], skipped = { filter: 0, prazno: 0, kategorija: 0 };
  const used = new Set(), out = [];

  for (const r of rows) {
    const g = k => (F[k] ? getPath(r, F[k]) : undefined);
    const ident = str(g('sifra'));
    const name = str(g('naziv'));
    if (!ident || !name) { skipped.prazno++; continue; }

    if (CFG.filter?.polje) {
      const ok = truthy(getPath(r, CFG.filter.polje), CFG.filter.vrednosti);
      if (!ok) { skipped.filter++; continue; }
    }
    if (F.aktiven && g('aktiven') !== undefined && !truthy(g('aktiven'), CFG.aktivneVrednosti)) { skipped.filter++; continue; }

    const rawCat = str(g('kategorija'));
    let cat = KAT[rawCat] ?? KAT[rawCat.toUpperCase()] ?? null;
    if (cat === null) {
      if (CFG.neznaneKategorije === 'preskoci') { skipped.kategorija++; warn.push(`brez kategorije: ${ident} (${rawCat || 'prazno'})`); continue; }
      cat = rawCat || CFG.privzetaKategorija || 'Ostalo';
    }
    if (cat === false || cat === '') { skipped.kategorija++; continue; }

    let id = slug(ident);
    while (used.has(id)) id += '-2';
    used.add(id);

    const qty = num(g('zaloga'));
    let badge = 'order';
    if (qty != null && qty > 0) badge = 'stock';
    if ((CFG.lastnaProizvodnja || []).includes(cat)) badge = 'own';

    const tempRaw = g('temperatura');
    const temp = tempRaw == null || tempRaw === '' ? null : num(tempRaw);
    const price = CFG.prikaziCene ? num(g('cena')) : null;

    let img = str(r.__slika || g('slika'));
    if (img && !/^https?:\/\//i.test(img) && !img.includes('/')) img = (CFG.slike?.mapa || 'slike/izdelki') + '/' + img;
    let pdf = str(g('tehnicniList'));
    if (pdf && !/^https?:\/\//i.test(pdf) && !pdf.includes('/')) pdf = (CFG.tehnicniListi?.mapa || 'dokumenti') + '/' + pdf;

    const p = {
      id, code: ident, name, cat,
      temp: temp != null ? Math.round(temp) : null,
      unit: str(g('enota')) || CFG.privzetaEnota || 'kos',
      price,
      badge,
      density: str(g('tehnicniPodatek')) || '—',
      desc: str(g('opis')) || str(g('kratekOpis')) || '',
      img: img || null,
      pdf: pdf || null,
      active: true
    };
    Object.assign(p, extras[ident] || {});           // ročna dopolnila po šifri
    if (!p.desc) warn.push(`brez opisa: ${ident} ${name}`);
    out.push(p);
  }
  const order = Object.values(KAT).filter(Boolean);
  out.sort((a, b) => {
    const ia = order.indexOf(a.cat), ib = order.indexOf(b.cat);
    return (ia < 0 ? 999 : ia) - (ib < 0 ? 999 : ib) || a.name.localeCompare(b.name, 'sl');
  });
  return { products: out, warn, skipped };
}

/* ---------- zapis data/products.js (ohrani nastavitve trgovine) ---------- */
function readExisting() {
  if (!fs.existsSync(OUT)) return null;
  try {
    const ctx = { window: {} };
    vm.runInNewContext(fs.readFileSync(OUT, 'utf8'), ctx, { timeout: 1000 });
    return ctx.window.TG_DATA || null;
  } catch { return null; }
}
function writeOut(prev, products) {
  const keep = {
    currency: prev?.currency ?? 'EUR',
    vat: prev?.vat ?? 0.22,
    freeShip: prev?.freeShip ?? 500,
    orderEmail: prev?.orderEmail ?? 'info@termogradnje.si',
    formEndpoint: prev?.formEndpoint ?? ''
  };
  const today = new Date().toISOString().slice(0, 10);
  const head = `/* ============================================================
   KATALOG IZDELKOV — Termogradnje
   ------------------------------------------------------------
   SAMODEJNO USTVARJENO iz PANTHEON-a (pantheon/sync.mjs).
   Ročne spremembe v tej datoteki bo naslednja sinhronizacija
   prepisala — dopolnila vpišite v pantheon/dopolnila.json.

   Polja izdelka:
   id      – oznaka za spletno stran (iz PANTHEON šifre)
   code    – šifra artikla v PANTHEON-u
   name    – naziv
   cat     – kategorija na strani
   temp    – maks. delovna temperatura v °C ali null
   unit    – prodajna enota
   price   – cena brez DDV ali null = "po ponudbi"
   badge   – "stock" na zalogi | "order" po naročilu | "own" lastna proizvodnja
   density – tehnični podatek
   desc    – opis
   img     – pot do slike ali null
   pdf     – pot do tehničnega lista ali null
   active  – true/false
   ============================================================ */
`;
  const body = `window.TG_DATA = ${JSON.stringify({ updated: today, source: 'PANTHEON', ...keep, products }, null, 2)};\n`;
  fs.mkdirSync(path.dirname(OUT), { recursive: true });
  const tmp = OUT + '.tmp';
  fs.writeFileSync(tmp, head + body, 'utf8');
  fs.renameSync(tmp, OUT);
}

/* ---------- glavni tok ---------- */
(async () => {
  log(`PANTHEON → spletna stran · vir: ${VIR}${DRY ? ' · SUHI ZAGON (nič se ne zapiše)' : ''}`);
  const rows = VIR === 'api'
    ? await readApi({ onlyTest: flag('test-povezave') })
    : readFileSource(opt('datoteka', CFG.datoteka) || fail('Podajte --datoteka <pot do izvoza>'));
  if (VIR !== 'api') log(`✓ prebranih ${rows.length} vrstic iz datoteke`);

  const { products, warn, skipped } = mapItems(rows);
  const prev = readExisting();
  const prevN = (prev?.products || []).filter(p => p.active !== false).length;

  log(`\nArtiklov za spletno stran: ${products.length}` +
      `  (izpuščeni: ${skipped.filter} niso za splet, ${skipped.prazno} brez šifre/naziva, ${skipped.kategorija} brez kategorije)`);
  const byCat = products.reduce((m, p) => (m[p.cat] = (m[p.cat] || 0) + 1, m), {});
  for (const [c, n] of Object.entries(byCat)) log(`  · ${c}: ${n}`);
  if (warn.length) { log(`\nOpozorila (${warn.length}):`); warn.slice(0, 25).forEach(w => log('  - ' + w)); if (warn.length > 25) log(`  … in še ${warn.length - 25}`); }

  /* varovalke */
  if (!products.length) fail('Ni nobenega artikla za objavo — nič ni bilo spremenjeno. Preverite filter in imena polj.');
  const maxDrop = CFG.varnost?.najvecjiPadec ?? 0.5;
  if (prevN && products.length < prevN * (1 - maxDrop) && !flag('prisili'))
    fail(`Artiklov je ${products.length}, prej jih je bilo ${prevN}. To je več kot ${Math.round(maxDrop * 100)} % manj, zato nisem zapisal ničesar.\nČe je to pravilno, zaženite znova z --prisili.`);

  const same = prev && JSON.stringify(prev.products) === JSON.stringify(products);
  if (same) { log('\n= Ni sprememb. data/products.js ostaja enak.'); return; }
  if (DRY) { log('\n(suhi zagon) data/products.js bi bil posodobljen. Primer prvega izdelka:'); log(JSON.stringify(products[0], null, 2)); return; }

  if (fs.existsSync(OUT)) fs.copyFileSync(OUT, path.join(DIR, 'products.prejsnji.js'));
  writeOut(prev, products);
  log(`\n✓ zapisano: ${path.relative(ROOT, OUT)}  (prejšnja različica: pantheon/products.prejsnji.js)`);
})().catch(e => fail(e.stack || String(e)));
