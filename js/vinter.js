// Vintersportveckan (apprapporten 21 dec, s102): sju dagar efter jul (7–13 januari) ligger snö på gården i stadens
// skolor, en skridskobana är spolad på skolgården, eleverna åker skridskor och kastar snöbollar på rasterna, har
// vintermössor ute och två händelsekort kommer (skridskotävling och snöborgar, js/events.js).
// Styrbart utan bygge: WEB/event.json kan sätta "vinter": false (av) eller "vinter": { "fran": "01-07", "till": "01-13" }
// (läses i js/handelse.js och sparas i meta.vinter). ?vinter=1 / ?vinter=0 tvingar läget (tester, skärmbilder).
// Samma vecka finns som In-App Event i App Store (app/tools/asc-event.mjs, bilderna i app/store/event/vinter/).
import { meta } from './meta.js';
import { T, inBuilding, inMap, idx, floorAt } from './world.js';

let tvinga = null;
try { const q = new URLSearchParams(location.search).get('vinter'); if (q === '1') tvinga = true; if (q === '0') tvinga = false; } catch { /* ingen URL */ }

const md = (s) => { const [m, d] = String(s).split('-').map(Number); return m * 100 + d; };
export function vinterAktiv(now = Date.now()) {
  if (tvinga !== null) return tvinga;
  const cfg = meta.vinter;
  if (cfg === false) return false;
  const fran = md(cfg?.fran || '01-07'), till = md(cfg?.till || '01-13');
  const d = new Date(now), v = (d.getMonth() + 1) * 100 + d.getDate();
  return fran <= till ? v >= fran && v <= till : v >= fran || v <= till;
}
// bara i stadens skolor (Kunskapsön har palmer och strand)
export const vinterHar = (sim) => vinterAktiv() && sim?.L?.world !== 'on';

// ---------- skridskobanan ----------
// 6×3 rutor gräs på skolgården, så nära ingången som möjligt, där inget står och ingen lekplats ligger.
// Bara utseende: bygger spelaren något där flyttar banan till nästa lediga plats.
const BW = 6, BH = 3;
export function banan(w) {
  if (w._bana !== undefined && w._banaV === w.ver && w._banaN === w.objs.size) return w._bana;
  const ledig = (x, y) => inMap(w, x, y) && !inBuilding(w, x, y) && floorAt(w, x, y) === w.ground && !w.occ[idx(w, x, y)] && !w.zone[idx(w, x, y)];
  const objs = [...w.objs.values()];
  const fri = (x, y) => !objs.some((o) => x + BW + 1 > o.x && x - 1 < o.x + (o.fw || 1) && y + BH + 1 > o.y && y - 1 < o.y + (o.fh || 1));
  let bast = null, bd = 1e9;
  const cy = w.by + w.bh + 3;
  for (let y = w.by + w.bh + 2; y + BH <= w.street - 1; y++) {
    for (let x = 1; x + BW < w.W - 1; x++) {
      if (x <= w.ex + 2 && x + BW >= w.ex - 2) continue;   // gången från ingången
      let ok = fri(x, y);
      for (let yy = y; ok && yy < y + BH; yy++) for (let xx = x; ok && xx < x + BW; xx++) if (!ledig(xx, yy)) ok = false;
      if (!ok) continue;
      const d = Math.abs(x + BW / 2 - w.ex) + Math.abs(y - cy) * 2;
      if (d < bd) { bd = d; bast = { x, y, w: BW, h: BH }; }
    }
  }
  w._bana = bast; w._banaV = w.ver; w._banaN = w.objs.size;
  return bast;
}
export const paBanan = (w, x, y) => { const b = banan(w); return !!b && x >= b.x - 0.5 && x < b.x + b.w - 0.5 && y >= b.y - 0.5 && y < b.y + b.h - 0.5; };
// en ledig ruta på banan att åka till
export function banRuta(w, rnd) {
  const b = banan(w); if (!b) return null;
  for (let k = 0; k < 8; k++) {
    const x = b.x + Math.floor(rnd() * b.w), y = b.y + Math.floor(rnd() * b.h);
    if (!w.occ[idx(w, x, y)]) return [x, y];
  }
  return null;
}

// isen: snövall runt om, blank is med ljus uppe till vänster och skuggad kant nere till höger, skärspår som rör sig lite
const IS = { vall: '#ffffff', vall2: '#d3e2ef', vall3: '#94adc8', is: '#aedcf2', is2: '#dcf3fb', is3: '#7fb9dc', spar: '#f0fcff' };
export function ritaBana(ctx, w, t) {
  const b = banan(w); if (!b) return;
  const px = b.x * T, py = b.y * T, pw = b.w * T, ph = b.h * T;
  // snövallen: rundade drivor runt isen, ljusa upptill och blå skugga nertill
  ctx.fillStyle = 'rgba(70,96,130,0.25)'; ctx.fillRect(px - 3, py + ph + 3, pw + 9, 2); ctx.fillRect(px + pw + 4, py - 1, 2, ph + 5);
  ctx.fillStyle = IS.vall3; ctx.fillRect(px - 4, py - 3, pw + 8, ph + 6); ctx.fillRect(px - 2, py - 4, pw + 4, ph + 8);
  ctx.fillStyle = IS.vall; ctx.fillRect(px - 3, py - 3, pw + 6, ph + 5);
  ctx.fillStyle = IS.vall2; ctx.fillRect(px - 3, py + ph + 1, pw + 6, 1); ctx.fillRect(px + pw + 2, py, 1, ph + 1); for (let x = px + 4; x < px + pw - 6; x += 13) { ctx.fillRect(x, py + ph, 6, 1); ctx.fillRect(x + 4, py - 2, 4, 1); }
  ctx.fillStyle = IS.is3; ctx.fillRect(px - 1, py - 1, pw + 2, 1); ctx.fillRect(px - 1, py, 1, ph);
  // isen
  ctx.fillStyle = IS.is; ctx.fillRect(px, py, pw, ph);
  ctx.fillStyle = IS.is3; ctx.fillRect(px, py + ph - 3, pw, 3); ctx.fillRect(px + pw - 3, py, 3, ph);
  ctx.fillStyle = IS.is2; ctx.fillRect(px + 2, py + 2, pw - 8, 2); ctx.fillRect(px + 2, py + 2, 2, ph - 8);
  // blanka ränder snett över isen
  for (let i = 0; i < 4; i++) { const sx = px + 14 + i * 22; ctx.fillRect(sx, py + 10, 6, 1); ctx.fillRect(sx + 3, py + 12, 8, 1); }
  // skärspår: två bågar som långsamt glider runt
  ctx.fillStyle = IS.spar;
  for (let k = 0; k < 2; k++) {
    const a0 = t * 0.15 + k * Math.PI;
    for (let i = 0; i < 14; i++) {
      const a = a0 + i * 0.12, x = px + pw / 2 + Math.cos(a) * (pw / 2 - 10), y = py + ph / 2 + Math.sin(a) * (ph / 2 - 7);
      ctx.fillRect(Math.round(x), Math.round(y), 2, 1);
    }
  }
}

// var huvudet sitter i figurbilden (första bilden, framifrån): översta raden och bredden där. Mössor och luvor
// sätts efter det, annars hamnar de över ögonen på de längre figurerna (tonåringarna börjar på rad 1 av 28).
const HUV = new WeakMap();
export function huvud(im, ch) {
  if (!im) return { top: ch - 20, l: 4, r: 12 };
  let h = HUV.get(im);
  if (h) return h;
  h = { top: ch - 20, l: 4, r: 12 };
  try {
    const cv = document.createElement('canvas'); cv.width = 16; cv.height = ch;
    const c = cv.getContext('2d'); c.drawImage(im, 0, 0, 16, ch, 0, 0, 16, ch);
    const d = c.getImageData(0, 0, 16, ch).data, op = (x, y) => d[(y * 16 + x) * 4 + 3] > 0;
    let top = -1; for (let y = 0; y < ch && top < 0; y++) for (let x = 0; x < 16; x++) if (op(x, y)) { top = y; break; }
    if (top >= 0) {
      let l = 16, r = 0; for (let y = top; y < Math.min(ch, top + 8); y++) for (let x = 0; x < 16; x++) if (op(x, y)) { l = Math.min(l, x); r = Math.max(r, x + 1); }
      h = { top, l, r };
    }
  } catch { /* ingen canvas */ }
  HUV.set(im, h);
  return h;
}

// vintermössan på en elev ute (blå eller röd stickad med vit tofs): x,y = cellens övre vänstra hörn
const M = { ink: '#35222c', b1: '#58a2e4', b2: '#8eccf6', b3: '#3c74c4', cream: '#fffdf6', red: '#dc4c44' };
export function ritaVintermossa(ctx, x, y, ch, id = 0, im = null) {
  // dras ner över håret till strax ovanför ögonen, lika bred som huvudet, med tofs
  const h = huvud(im, ch), l = x + h.l, r = x + h.r, t = y + h.top, m = (l + r) >> 1;
  const fg = id % 3 === 0 ? [M.red, '#f67c66', '#ae343c'] : [M.b1, M.b2, M.b3];
  ctx.fillStyle = M.ink; ctx.fillRect(m - 2, t - 4, 4, 4); ctx.fillRect(l + 2, t - 1, r - l - 4, 1); ctx.fillRect(l, t, r - l, 5);
  ctx.fillStyle = M.cream; ctx.fillRect(m - 1, t - 3, 2, 2); ctx.fillStyle = '#cfbfb0'; ctx.fillRect(m, t - 2, 1, 1);   // tofsen
  ctx.fillStyle = fg[0]; ctx.fillRect(l + 1, t, r - l - 2, 3);
  ctx.fillStyle = fg[1]; ctx.fillRect(l + 2, t, 2, 1); ctx.fillRect(l + 1, t + 1, 1, 1);   // ljuset uppifrån vänster
  ctx.fillStyle = fg[2]; ctx.fillRect(r - 3, t + 1, 2, 2);
  for (let xx = l + 3; xx < r - 2; xx += 3) ctx.fillRect(xx, t + 1, 1, 2);   // stickade ränder
  ctx.fillStyle = M.cream; ctx.fillRect(l + 1, t + 3, r - l - 2, 1);   // uppvikt kant
  ctx.fillStyle = '#e6dccb'; ctx.fillRect(r - 3, t + 3, 2, 1);
}
// skridskor under fötterna: två små skenor
export function ritaSkridskor(ctx, x, gy) {
  ctx.fillStyle = M.ink; ctx.fillRect(x + 4, gy + T - 2, 4, 1); ctx.fillRect(x + 9, gy + T - 2, 4, 1);
  ctx.fillStyle = '#e6eef4'; ctx.fillRect(x + 3, gy + T - 1, 5, 1); ctx.fillRect(x + 8, gy + T - 1, 5, 1);
}
