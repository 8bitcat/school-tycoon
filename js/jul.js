// Julavslutning på skolan (apprapporten 17 dec, s2): 18 dec–6 jan ligger snö på gården i stadens skolor, en julgran står
// vid ingången, eleverna har tomteluvor och två händelsekort kommer (luciatåg och julavslutning, js/events.js).
// Styrbart utan bygge: WEB/event.json kan sätta "jul": false (av) eller "jul": { "fran": "12-18", "till": "01-06" }
// (läses i js/handelse.js och sparas i meta.jul). ?jul=1 / ?jul=0 tvingar läget (tester, skärmbilder).
import { meta } from './meta.js';
import { T } from './world.js';
import { vinterAktiv, huvud } from './vinter.js';

const C = { ink: '#2a1c1e', g1: '#1f5a36', g2: '#2f7a44', g3: '#4ea35a', bark: '#6b3f26', gold: '#ffd95c', cream: '#fff8ec', red: '#d9493d', red2: '#a8323a' };
let tvinga = null;
try { const q = new URLSearchParams(location.search).get('jul'); if (q === '1') tvinga = true; if (q === '0') tvinga = false; } catch { /* ingen URL */ }

const md = (s) => { const [m, d] = String(s).split('-').map(Number); return m * 100 + d; };
export function julAktiv(now = Date.now()) {
  if (tvinga !== null) return tvinga;
  const cfg = meta.jul;
  if (cfg === false) return false;
  const fran = md(cfg?.fran || '12-18'), till = md(cfg?.till || '01-06');
  const d = new Date(now), v = (d.getMonth() + 1) * 100 + d.getDate();
  return fran <= till ? v >= fran && v <= till : v >= fran || v <= till;
}
// snö bara i stadens skolor (inte på Kunskapsön med palmer och strand)
export const snoHar = (sim) => (julAktiv() || vinterAktiv()) && sim?.L?.world !== 'on';   // och Vintersportveckan (js/vinter.js)

// snö på en utomhusruta: vitt täcke med lite blått i skuggan och några glittrande prickar
const UTE = new Set(['grass', 'paving', 'curb', 'dirt', 'sand', 'gravel']);
export function snoRuta(ctx, name, x, y) {
  if (!UTE.has(name)) return;
  const px = x * T, py = y * T, h = (x * 73 + y * 151) % 7;
  ctx.fillStyle = 'rgba(244,248,252,0.82)'; ctx.fillRect(px, py, T, T);
  ctx.fillStyle = '#dde7f0'; ctx.fillRect(px + (h * 2) % 12, py + 11, 4, 1); ctx.fillRect(px + 3 + h, py + 4, 3, 1);
  if (h < 2) { ctx.fillStyle = '#ffffff'; ctx.fillRect(px + 9, py + 7, 1, 1); }
}

// julgranen: en ruta till höger om ingången, utanför väggen. Ritas i djupordningen så att eleverna går bakom/framför.
export function granPlats(w) {
  // första lediga platsen nära ingången, med en ruta fritt runt om (skolskylten och flaggstången står där)
  if (w._gran && w._granN === w.objs.size) return w._gran;
  const y = w.by + w.bh + 1, fri = (x) => ![...w.objs.values()].some((o) => !o.wall && x + 1 >= o.x && x - 1 < o.x + (o.fw || 1) && y >= o.y && y - 2 < o.y + (o.fh || 1));
  let x = w.ex + 3;
  for (const d of [3, -3, 4, -4, 5, -5, 6, -6, 7, -7, 8, -8]) if (fri(w.ex + d)) { x = w.ex + d; break; }
  w._gran = { x, y }; w._granN = w.objs.size;
  return w._gran;
}
export function ritaGran(ctx, w, t) {
  const { x, y } = granPlats(w), px = x * T, by = (y + 1) * T;   // stammens fot
  ctx.fillStyle = 'rgba(43,29,46,0.25)'; ctx.fillRect(px - 2, by - 3, 20, 3);
  ctx.fillStyle = C.ink; ctx.fillRect(px + 5, by - 7, 6, 6); ctx.fillStyle = C.bark; ctx.fillRect(px + 6, by - 7, 4, 5);
  // tre våningar barr, mörkare åt höger (ljuset uppifrån vänster)
  const lager = [[by - 14, 18], [by - 22, 14], [by - 29, 10]];
  for (const [ly, lw] of lager) {
    for (let i = 0; i < 9; i++) {
      const ww = Math.round(lw * (i + 1) / 9), xx = px + 8 - (ww >> 1), yy = ly - 9 + i;
      ctx.fillStyle = C.ink; ctx.fillRect(xx - 1, yy, ww + 2, 1);
      ctx.fillStyle = C.g2; ctx.fillRect(xx, yy, ww, 1);
      ctx.fillStyle = C.g3; ctx.fillRect(xx, yy, Math.max(1, ww >> 2), 1);
      ctx.fillStyle = C.g1; ctx.fillRect(xx + ww - Math.max(1, ww >> 2), yy, Math.max(1, ww >> 2), 1);
    }
    ctx.fillStyle = C.ink; ctx.fillRect(px + 8 - (lw >> 1) - 1, ly, lw + 2, 1);
    ctx.fillStyle = 'rgba(244,248,252,0.9)'; ctx.fillRect(px + 8 - (lw >> 1), ly - 1, lw >> 1, 1);   // snö på grenarna
  }
  // ljusslinga som blinkar
  const ljus = [[3, -16], [12, -18], [7, -21], [5, -26], [11, -27], [8, -32]];
  ljus.forEach(([dx, dy], i) => { const on = (Math.floor(t * 2) + i) % 3 !== 0; ctx.fillStyle = on ? [C.gold, C.red, '#5fa8e0'][i % 3] : C.g1; ctx.fillRect(px + dx, by + dy, 2, 2); });
  // stjärnan i toppen
  ctx.fillStyle = C.ink; ctx.fillRect(px + 6, by - 42, 5, 5); ctx.fillStyle = C.gold; ctx.fillRect(px + 7, by - 41, 3, 3); ctx.fillStyle = C.cream; ctx.fillRect(px + 7, by - 41, 1, 1);
}

// tomteluvan på en figur: x,y = cellens övre vänstra hörn, ch = cellens höjd, face = riktning
export function ritaLuva(ctx, x, y, ch, face, im = null) {
  const h = huvud(im, ch), hy = y + h.top - 2, hx = x + ((h.l + h.r) >> 1) - 4;   // ovanpå huvudet (js/vinter.js mäter det)
  const tip = face === 'left' ? -1 : 1;
  ctx.fillStyle = C.ink; ctx.fillRect(hx - 1, hy + 2, 10, 4); ctx.fillRect(hx + 1, hy, 6, 3);
  ctx.fillStyle = C.red; ctx.fillRect(hx + 2, hy + 1, 4, 2); ctx.fillRect(hx, hy + 3, 8, 1);
  ctx.fillStyle = C.red2; ctx.fillRect(hx + 5, hy + 1, 1, 2);
  ctx.fillStyle = C.cream; ctx.fillRect(hx - 1 + 1, hy + 4, 8, 1);   // pälskanten
  const px = tip > 0 ? hx + 7 : hx - 1;
  ctx.fillStyle = C.ink; ctx.fillRect(px - 1, hy - 1, 3, 3); ctx.fillStyle = C.cream; ctx.fillRect(px, hy, 1, 1);   // tofsen
}

// fallande snö i världen, bara utomhus (inte inne i skolan)
export function ritaSnofallVarld(ctx, w, cam, view, inne) {
  const t = performance.now() / 1000, n = Math.round(view.w * view.h / 900);
  for (let i = 0; i < n; i++) {
    const sp = 10 + (i * 37) % 14, fx = (i * 97.3) % view.w, x = cam.x + ((fx + Math.sin(t * 0.8 + i) * 6 + view.w) % view.w);
    const y = cam.y + ((i * 53.7 + t * sp) % view.h);
    if (inne(Math.floor(x / T), Math.floor(y / T))) continue;
    ctx.fillStyle = i % 4 ? 'rgba(255,255,255,0.8)' : '#ffffff';
    ctx.fillRect(Math.round(x), Math.round(y), i % 5 ? 1 : 2, i % 5 ? 1 : 2);
  }
}
// fallande snö över skärmen (UI-lagret)
export function ritaSnofall(c, W, H, top) {
  const t = performance.now() / 1000;
  for (let i = 0; i < 46; i++) {
    const sp = 9 + (i * 37) % 13, x0 = (i * 97) % W, x = Math.round((x0 + Math.sin(t * 0.8 + i) * 6 + W) % W);
    const y = Math.round(top + ((i * 53 + t * sp) % (H - top)));
    c.fillStyle = i % 4 ? 'rgba(255,255,255,0.75)' : 'rgba(255,255,255,0.95)';
    c.fillRect(x, y, i % 5 ? 1 : 2, i % 5 ? 1 : 2);
  }
}
