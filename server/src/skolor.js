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
    // förra veckans plats bland mig och kompisarna (vinnaren får pokalen i spelet)
    const minF = vkFor(r, vForra);
    let forra = null;
    if (minF) {
      const alla = [minF, ...vp.map((x) => vkFor(x.r, vForra)).filter(Boolean)];
      forra = { w: vForra, plats: 1 + alla.filter((x) => x !== minF && battre(x, minF)).length, av: alla.length };
    }
    j.liga = { w: v, slut: veckaSlut(nu) - nu, jag: vkFor(r, v), forra };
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
