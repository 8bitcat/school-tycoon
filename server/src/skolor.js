// Skolorna och topplistan (School Tycoon 1.3, Carl 13 dec: «man ska kunna tävla med sina kompisar … så det blir flera
// skolor, man ser vem som har bäst betyg»). Bygger på vänmodulen (vanner.js + demo.js, spelneutrala kopior från
// D:\GamesProjects\tycoon-samspel) och lägger bara till betygen:
//
//   /van/lage tar dessutom { skola: { s, b, e, t } } = spelarens bästa skola:
//     s = skolans nummer (0–9, LEVELS i js/data.js), b = snittbetyget × 10 (0–200; A = 20, B = 17,5, C = 15, D = 12,5,
//     E = 10, F = 0, som meritvärdet), e = antal elever den terminen, t = terminens nummer. Saknas skola = oförändrad.
//   och svarar dessutom med
//     vanner[i].skola  = vännens skola eller null,
//     jag              = { skola, plats } (plats i världslistan, eller null),
//     topp             = världslistan [{ kod, namn, skola, van }], högst TOPP_VISA, bäst först.
//   Världslistan tar bara med skolor med minst MIN_ELEVER elever (en klass med tre elever och bara A är för lätt).
//   En dold spelare syns bara för sina vänner, och blockerade (åt något håll) syns aldrig, som i vanner.js.
//   Går spelaren om en vän i snittbetyg får vännen en push «{namn} gick om dig i betyg» (typ 'forbi'), högst en per
//   FORBI_MS per vän, aldrig på mottagarens natt (pusha i vanner.js).
//
// VECKOLIGAN (apprapporten 17 dec, s5): bara kompisarna, bästa terminen under veckan räknas, nollas måndag 00:00 UTC.
//   /van/lage tar dessutom { vecka: { s, b, e, t, w } } = bästa terminen som blev klar den här veckan (w = 'YYYY-Www',
//   ISO-vecka i UTC; en annan vecka än serverns ignoreras). Svarar dessutom med
//     vanner[i].vecka = vännens bästa termin den här veckan eller null,
//     liga = { w, slut (ms kvar till måndag), jag (min termin eller null),
//              forra: { w, plats, av } eller null }   – förra veckans plats bland mig och kompisarna som spelade då.
//   Lagringen: s:<kod>.vk = { w, sk } (veckans bästa) och s:<kod>.vf = { w, sk } (förra veckans, flyttas vid veckobyte).
// Lagringen: s:<kod>.sk = skolan, s:<kod>.fb = { vän: tid } för förbi-pushen, och 'topp' = [{ k, n, sk, d }] (högst
// TOPP_MAX, sorterad), som uppdateras när en spelares skola eller namn ändras.
import { DemoLogik } from './demo.js';
import { TEXTER } from './texter.js';
import { CORS } from './vanner.js';

TEXTER.sv.forbi = '{namn} gick om dig i betyg i {spel}! 📚';
TEXTER.en.forbi = '{namn} just beat your grades in {spel}! 📚';

export const MIN_ELEVER = 10, TOPP_MAX = 200, TOPP_VISA = 50;
// VÄRLDSLIGAN (apprapporten 21 dec, s101): varje vecka hamnar spelaren i en grupp med tio rektorer från hela världen, i
//   den ordning de öppnar spelet den veckan. Platserna som inte fylls av spelare får datorrektorer (bot: true), vars bästa
//   termin växer under veckan och är densamma för alla som tittar (räknas fram ur veckan, gruppen och platsen).
//   Lagringen: 'lg:<w>' = [[kod, …], …] (grupperna), s:<kod>.lg = { w, g } (den här veckans grupp) och .lgf (förra veckans).
//   liga.grupp = [{ kod?, namn, skola, jag?, van?, bot? }] (tio, osorterade), liga.forra = { w, plats, av } i förra veckans grupp.
export const LIGA_N = 10;
const BOTNAMN = ['Aiko', 'Lucas', 'Fatima', 'Mateo', 'Ingrid', 'Kenji', 'Amara', 'Noah', 'Priya', 'Oskar', 'Leila', 'Diego', 'Hana', 'Elias', 'Zara', 'Tomás', 'Sofia', 'Emeka', 'Mila', 'Arjun', 'Yuki', 'Nora', 'Kofi', 'Lena'];
const BOTEFTER = 'ABDEFGHKLMNPRSTVW';
const slump = (str) => { let h = 2166136261; for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); } return () => { h ^= h << 13; h ^= h >>> 17; h ^= h << 5; return ((h >>> 0) % 1e6) / 1e6; }; };
// datorrektorn på plats i i grupp g vecka w, när andelen f (0–1) av veckan har gått
export function ligaBot(w, g, i, f) {
  const r = slump(w + ':' + g + ':' + i);
  const namn = BOTNAMN[Math.floor(r() * BOTNAMN.length)] + ' ' + BOTEFTER[Math.floor(r() * BOTEFTER.length)] + '.';
  const start = 0.04 + r() * 0.55, mal = 110 + Math.floor(r() * 74), e = 12 + Math.floor(r() * 26), sk = Math.floor(r() * 5);
  if (f < start) return { namn, skola: null, bot: true };
  const k = Math.min(1, (f - start) / (1 - start));
  return { namn, skola: { s: sk, b: Math.round(mal * (0.86 + 0.14 * k)), e, t: 1 + Math.floor(k * 5) }, bot: true };
}
export const FORBI_MS = 12 * 3600e3;
const svar = (data, status = 200) => new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json; charset=utf-8', ...CORS } });
const heltal = (x, min, max) => { const n = Math.floor(Number(x)); return Number.isFinite(n) ? Math.max(min, Math.min(max, n)) : null; };

export function rentSkola(o) {
  if (!o || typeof o !== 'object' || Array.isArray(o)) return null;
  const s = heltal(o.s, 0, 9), b = heltal(o.b, 0, 200), e = heltal(o.e, 0, 9999), t = heltal(o.t, 1, 9999);
  return s === null || b === null || e === null || t === null ? null : { s, b, e, t };
}
// ISO-veckan i UTC för en tidpunkt: '2026-W51'
export function veckaId(ms) {
  const d = new Date(ms); d.setUTCHours(0, 0, 0, 0);
  const dag = (d.getUTCDay() + 6) % 7;                       // måndag = 0
  d.setUTCDate(d.getUTCDate() - dag + 3);                    // torsdagen i samma vecka bestämmer året
  const ar = d.getUTCFullYear(), jan4 = new Date(Date.UTC(ar, 0, 4));
  const v = 1 + Math.round(((d - jan4) / 864e5 - 3 + ((jan4.getUTCDay() + 6) % 7)) / 7);
  return ar + '-W' + String(v).padStart(2, '0');
}
export function veckaSlut(ms) { const d = new Date(ms); d.setUTCHours(0, 0, 0, 0); d.setUTCDate(d.getUTCDate() + 7 - ((d.getUTCDay() + 6) % 7)); return d.getTime(); }
const battre = (a, b) => !b || a.b > b.b || (a.b === b.b && a.e > b.e);
// veckans och förra veckans resultat för en post, sett från veckan v (flyttar inte, bara läser)
const vkFor = (r, v) => (r.vk?.w === v ? r.vk.sk : r.vf?.w === v ? r.vf.sk : null);
const lika = (a, b) => (!a && !b) || (a && b && a.s === b.s && a.b === b.b && a.e === b.e && a.t === b.t);
const fore = (a, b) => (b.sk.b - a.sk.b) || (b.sk.e - a.sk.e) || (a.k < b.k ? -1 : 1);

export class SkolLogik extends DemoLogik {
  // demovännen har en skola (Norrbergs högstadium, snitt 14,5), så att granskaren ser något i listorna
  async demoTick() {
    await super.demoTick();
    const k = this.demo;
    if (!k) return;
    const v = veckaId(this.nu());
    if (this.demoVecka !== v) {
      const r = await this.lager.get('s:' + k);
      if (r && r.vk?.w !== v) { r.vk = { w: v, sk: { s: 2, b: 140, e: 22, t: 4 } }; await this.lager.put('s:' + k, r); }
      this.demoVecka = v;
    }
    if (this.demoSkola) return;
    const r = await this.lager.get('s:' + k);
    if (r && !r.sk) { r.sk = { s: 2, b: 145, e: 24, t: 3 }; await this.lager.put('s:' + k, r); await this.iTopp(k, r); }
    this.demoSkola = true;
  }

  async iTopp(kod, r) {
    let lista = (await this.lager.get('topp')) || [];
    lista = lista.filter((x) => x.k !== kod);
    if (r?.sk && r.sk.e >= MIN_ELEVER) lista.push({ k: kod, n: r.n, sk: r.sk, d: !!r.d });
    lista.sort(fore);
    await this.lager.put('topp', lista.slice(0, TOPP_MAX));
  }

  async lage(jag, d) {
    const r = jag.r, nu = this.nu();
    const ny = d.skola !== undefined ? rentSkola(d.skola) : undefined;
    const fore0 = r.sk || null, namn0 = r.n, dold0 = !!r.d;
    let forbi = [];
    if (ny !== undefined && ny && !lika(ny, fore0)) {
      r.sk = ny;
      // vänner som låg före (eller lika) och nu ligger efter: en push om var och en (högst en per FORBI_MS)
      if (fore0 && ny.b > fore0.b) {
        r.fb ||= {};
        for (const [k, t] of Object.entries(r.fb)) if (nu - t >= FORBI_MS) delete r.fb[k];
        forbi = (await this.poster(jag, 'v')).filter((v) => v.r.sk && v.r.sk.b >= fore0.b && v.r.sk.b < ny.b && !r.fb[v.kod] && !this.arDemo(v.kod));
        for (const v of forbi) r.fb[v.kod] = nu;
      }
      await this.lager.put('s:' + jag.kod, r);
    }
    // veckoligan: veckobyte och veckans bästa termin
    const v = veckaId(nu), vForra = veckaId(nu - 7 * 864e5);
    let vAndrad = false;
    if (r.vk && r.vk.w !== v) { r.vf = r.vk.w === vForra ? r.vk : r.vf?.w === vForra ? r.vf : null; r.vk = null; vAndrad = true; }
    if (d.vecka && d.vecka.w === v) {
      const vs = rentSkola(d.vecka);
      if (vs && battre(vs, r.vk?.sk)) { r.vk = { w: v, sk: vs }; vAndrad = true; }
    }
    // världsligan: en grupp för veckan (den första som har plats), förra veckans grupp sparas
    if (r.lg?.w !== v) {
      r.lgf = r.lg?.w === vForra ? r.lg : r.lgf?.w === vForra ? r.lgf : null;
      const grupper = (await this.lager.get('lg:' + v)) || [];
      let g = grupper.length - 1;
      if (g < 0 || grupper[g].length >= LIGA_N) { grupper.push([]); g++; }
      grupper[g].push(jag.kod);
      await this.lager.put('lg:' + v, grupper);
      if (!grupper.length || g === 0) await this.lager.delete('lg:' + veckaId(nu - 21 * 864e5));
      r.lg = { w: v, g }; vAndrad = true;
    }
    if (vAndrad) await this.lager.put('s:' + jag.kod, r);
    const res = await super.lage(jag, d);                                  // sparar namn och språk, svarar med vännerna
    if (res.status !== 200) return res;
    if (!lika(r.sk, fore0) || r.n !== namn0 || !!r.d !== dold0) await this.iTopp(jag.kod, r);
    if (forbi.length) await this.pusha(jag, forbi, 'forbi', 12 * 3600e3);
    const j = await res.json();
    // vännernas skolor
    const vp = await this.poster(jag, 'v'), sk = new Map(vp.map((v) => [v.kod, v.r.sk || null]));
    for (const x of j.vanner || []) x.skola = sk.get(x.kod) ?? null;
    const vr = new Map(vp.map((x) => [x.kod, x.r]));
    for (const x of j.vanner || []) x.vecka = vr.has(x.kod) ? vkFor(vr.get(x.kod), v) : null;
    // världsligan: den här veckans grupp med datorrektorer på de tomma platserna
    const sparr0 = new Set(r.b), mina0 = new Set(r.v), start = veckaSlut(nu) - 7 * 864e5, f = Math.max(0, Math.min(1, (nu - start) / (7 * 864e5)));
    const gruppen = async (w, g, f0, vecka) => {
      const koder = ((await this.lager.get('lg:' + w)) || [])[g] || [jag.kod];
      const poster = await this.lager.get(koder.map((k) => 's:' + k));
      const ut = [];
      for (const k of koder) {
        const p = poster.get('s:' + k); if (!p) continue;
        if (k !== jag.kod && (sparr0.has(k) || (p.b || []).includes(jag.kod))) continue;
        ut.push({ kod: k, namn: p.n, skola: k === jag.kod ? vkFor(r, vecka) : vkFor(p, vecka), jag: k === jag.kod || undefined, van: mina0.has(k) || undefined });
      }
      for (let i = koder.length; ut.length < LIGA_N; i++) ut.push(ligaBot(w, g, i, f0));
      return ut;
    };
    const grupp = await gruppen(v, r.lg.g, f, v);
    // förra veckans plats i förra veckans grupp (vinnaren får pokalen i spelet)
    const minF = vkFor(r, vForra);
    let forra = null;
    if (minF && r.lgf) {
      const alla = (await gruppen(vForra, r.lgf.g, 1, vForra)).filter((x) => !x.jag).map((x) => x.skola).filter(Boolean);
      forra = { w: vForra, plats: 1 + alla.filter((x) => battre(x, minF)).length, av: alla.length + 1 };
    } else if (minF) {
      const alla = [minF, ...vp.map((x) => vkFor(x.r, vForra)).filter(Boolean)];
      forra = { w: vForra, plats: 1 + alla.filter((x) => x !== minF && battre(x, minF)).length, av: alla.length };
    }
    j.liga = { w: v, slut: veckaSlut(nu) - nu, jag: vkFor(r, v), forra, grupp };
    // världslistan, sedd av mig
    const mina = new Set(r.v), sparr = new Set(r.b);
    const lista = ((await this.lager.get('topp')) || []).filter((x) => x.k === jag.kod || (!sparr.has(x.k) && (!x.d || mina.has(x.k))));
    // posterna behövs för namnet och för att se om spelaren blockerat mig (get tar högst 128 nycklar)
    const visa = [];
    const poster = await this.lager.get(lista.slice(0, 100).map((x) => 's:' + x.k));
    for (const x of lista) {
      if (visa.length >= TOPP_VISA) break;
      const p = poster.get('s:' + x.k);
      if (!p) continue;
      if (x.k !== jag.kod && (p.b || []).includes(jag.kod)) continue;
      visa.push({ kod: x.k, namn: p.n, skola: p.sk || x.sk, van: mina.has(x.k), jag: x.k === jag.kod });
    }
    const plats = lista.findIndex((x) => x.k === jag.kod);
    j.topp = visa;
    j.jag = { skola: r.sk || null, plats: plats >= 0 ? plats + 1 : null };
    return svar(j);
  }

  async dold(jag, d) { const res = await super.dold(jag, d); await this.iTopp(jag.kod, jag.r); return res; }
  async glom(jag) {
    const lista = ((await this.lager.get('topp')) || []).filter((x) => x.k !== jag.kod);
    await this.lager.put('topp', lista);
    return super.glom(jag);
  }
}

// Durable Object-klassen (binding VANNER, en instans idFromName('alla'))
export class Vanner {
  constructor(state, env) { this.logik = new SkolLogik(state.storage, env); }
  fetch(req) { return this.logik.svara(req); }
}
