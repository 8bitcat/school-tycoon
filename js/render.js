// Ritar skolan: golv, väggrader, tunna väggar, möbler och figurer i djupordning, pratbubblor, byggrutan.
import { T, floorAt, roomAt, isBuildingWall, inBuilding, idx } from './world.js';
import { ROOMS, CONDITIONS, DAY_END, GRADE_COLOR, gradeOf } from './data.js';
import { floorImg, wallImg, objImg, objDef, charImg, iconImg, uiDef, streetImg, cellH } from './assets.js';
import { text, tw, C } from './ui.js';
import { julAktiv, snoHar, snoRuta, ritaGran, granPlats, ritaLuva, ritaSnofallVarld } from './jul.js';
import { vinterHar, ritaBana, paBanan, ritaVintermossa, ritaSkridskor } from './vinter.js';
import { owns } from './kop.js';
import { meta } from './meta.js';

const FLOOR_FALL = { corridor: '#ebdfcd', wood: '#efb87a', carpet_blue: '#4470cc', carpet_green: '#6cc04e', carpet_red: '#dc4c44', tile_white: '#fffdf6', tile_blue: '#58a2e4', checker: '#329c94', lab: '#b9aca2', staff: '#f07c38', grass: '#6cc04e', paving: '#b9aca2' };
const ROW = { down: 0, up: 1, right: 2, left: 2 };

function drawFloor(ctx, w, x, y) {
  const name = floorAt(w, x, y);
  const im = floorImg(name, x, y);
  if (im) ctx.drawImage(im, x * T, y * T);
  else { ctx.fillStyle = FLOOR_FALL[name] || '#888'; ctx.fillRect(x * T, y * T, T, T); }
}
function wallFace(ctx, name, x, y) {
  const im = wallImg(name);
  if (im) ctx.drawImage(im, x * T, y * T);
  else { ctx.fillStyle = '#ebdfcd'; ctx.fillRect(x * T, y * T, T, T); ctx.fillStyle = '#685c60'; ctx.fillRect(x * T, y * T, T, 3); }
}
// Omritningen (23 dec 2026): ljuset kommer uppifrån vänster. Väggarna har ljus ovansida och mörkare framsida,
// konturen är varmt mörk (aldrig svart) och allt som står på golvet har en mjuk skugga nedåt höger.
const VK = '#4f3a40', TEGEL = ['#f08a72', '#dc4c44', '#ae343c', '#7c2638'], SKUGGA = 'rgba(58,34,48,0.2)';
// tunn vägg ovanifrån: lodrät (x i px, y0..y1) eller vågrät
function thinV(ctx, x, y0, y1) { ctx.fillStyle = VK; ctx.fillRect(x - 2, y0, 4, y1 - y0); ctx.fillStyle = '#f2ebdf'; ctx.fillRect(x - 1, y0, 1, y1 - y0); ctx.fillStyle = '#cfbfb0'; ctx.fillRect(x, y0, 1, y1 - y0); }
function thinH(ctx, x0, x1, y) { ctx.fillStyle = VK; ctx.fillRect(x0, y - 4, x1 - x0, 5); ctx.fillStyle = '#f2ebdf'; ctx.fillRect(x0, y - 3, x1 - x0, 1); ctx.fillStyle = '#cfbfb0'; ctx.fillRect(x0, y - 2, x1 - x0, 1); ctx.fillStyle = '#91857f'; ctx.fillRect(x0, y - 1, x1 - x0, 1); }
// dörrkarmens trä
function karm(ctx, x, y, w, h) { ctx.fillStyle = '#703f2a'; ctx.fillRect(x, y, w, h); ctx.fillStyle = '#d2925a'; ctx.fillRect(x, y, w > h ? w : 1, w > h ? 1 : h); }
// tegelväggen utifrån: ljus ovansida, tegelfogar och mörk nederkant
function tegelH(ctx, x0, x1, y) { ctx.fillStyle = '#501c2c'; ctx.fillRect(x0, y - 1, x1 - x0, 5); ctx.fillStyle = TEGEL[0]; ctx.fillRect(x0 + 1, y, x1 - x0 - 2, 1); ctx.fillStyle = TEGEL[1]; ctx.fillRect(x0 + 1, y + 1, x1 - x0 - 2, 1); ctx.fillStyle = TEGEL[2]; ctx.fillRect(x0 + 1, y + 2, x1 - x0 - 2, 1); for (let x = x0 + 6; x < x1 - 1; x += 8) ctx.fillRect(x, y + 1, 1, 1); }
function tegelV(ctx, x, y0, y1, ljus) { ctx.fillStyle = '#501c2c'; ctx.fillRect(x, y0, 4, y1 - y0); ctx.fillStyle = ljus ? TEGEL[0] : TEGEL[1]; ctx.fillRect(x + 1, y0, 1, y1 - y0); ctx.fillStyle = ljus ? TEGEL[1] : TEGEL[2]; ctx.fillRect(x + 2, y0, 1, y1 - y0); ctx.fillStyle = TEGEL[2]; for (let y = y0 + 5; y < y1; y += 8) ctx.fillRect(x + 1, y, 2, 1); }
// skuggan under en sak: bildens nedersta rader, förskjutna nedåt höger (en gång per bild)
const SKB = new WeakMap();
function markskugga(im) {
  let s = SKB.get(im); if (s) return s;
  const w = im.width, h = im.height, n = Math.min(7, h), trad = h >= 38 && w >= 30 && w < 40;
  s = document.createElement('canvas'); s.width = w + 3; s.height = n + 2; s.dy = h - n;
  const c = s.getContext('2d');
  c.drawImage(im, 0, h - n, w, n, 1, 1, w, n); c.drawImage(im, 0, h - n, w, n, 2, 2, w, n);
  if (trad) { for (const [dx, y] of [[5, 0], [2, 1], [0, 2], [0, 3], [0, 4], [1, 5], [3, 6], [7, 7]]) c.fillRect(dx, y, w + 2 - 2 * dx, 1); }
  c.globalCompositeOperation = 'source-in'; c.fillStyle = 'rgb(58,34,48)'; c.fillRect(0, 0, s.width, s.height);
  SKB.set(im, s); return s;
}
// vilken bild en möbel visar just nu (vriden, öppen dörr)
function objBild(o, t) {
  const dir = o.dir || 'down', open = o.openT > 0 && dir !== 'up' && (dir === 'down' ? objImg(o.key + '_open', t) : objImg(o.key + '_side_open', t));
  return [open || (dir === 'up' ? objImg(o.key + '_back', t) : dir !== 'down' ? objImg(o.key + '_side', t) : null) || objImg(o.key, t), open, dir];
}

export function drawWorld(ctx, sim, cam, view, opt = {}) {
  const w = sim.w, t = sim.t;
  const x0 = Math.max(0, Math.floor(cam.x / T)), y0 = Math.max(0, Math.floor(cam.y / T));
  const x1 = Math.min(w.W - 1, Math.ceil((cam.x + view.w) / T)), y1 = Math.min(w.H - 1, Math.ceil((cam.y + view.h) / T) + 1);
  // 1. golv
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) drawFloor(ctx, w, x, y);
  // julen (js/jul.js): snö på gården
  if (snoHar(sim)) for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) snoRuta(ctx, floorAt(w, x, y), x, y);
  // Vintersportveckan (js/vinter.js): skridskobanan på skolgården
  if (vinterHar(sim)) ritaBana(ctx, w, t);
  // skräp
  for (const [k, v] of w.litter) {
    const x = k % w.W, y = (k / w.W) | 0;
    if (x < x0 || x > x1 || y < y0 || y > y1) continue;
    // synligt skräp med skugga och kontur (apprapporten 17 dec, a9): ett skrynklat papper, en röd godispapper och vid mycket skräp ett bananskal
    const X = x * T, Y = y * T, sk = (px, py, wv, hv) => { ctx.fillStyle = 'rgba(58,34,48,0.28)'; ctx.fillRect(px, py + hv, wv + 1, 1); };
    const lapp = (px, py, wv, hv, ljus, mork) => { sk(px, py, wv, hv); ctx.fillStyle = '#685c60'; ctx.fillRect(px - 1, py, wv + 2, hv); ctx.fillRect(px, py - 1, wv, hv + 2); ctx.fillStyle = ljus; ctx.fillRect(px, py, wv, hv); ctx.fillStyle = mork; ctx.fillRect(px + 1, py + hv - 1, wv - 1, 1); };
    const vr = k % 3;
    lapp(X + 3 + vr, Y + 8, 4, 3, '#fffdf6', '#d8cdb8');
    lapp(X + 10 - vr, Y + 5 + vr, 3, 2, '#dc4c44', '#ae343c');
    if (v > 0.6) lapp(X + 6, Y + 12, 4, 2, '#ffe272', '#c99a2e');
  }
  // skolgårdens planer och kritmålningar
  sim.life?.ground(ctx);
  sim.street?.ground(ctx);
  // 2. väggrader: byggnadens norra vägg och varje rums översta rad
  for (let x = w.bx; x < w.bx + w.bw; x++) {
    if (roomAt(w, x, w.by)) continue;
    wallFace(ctx, 'wall_corridor', x, w.by);
  }
  for (const r of w.rooms.values()) {
    const def = ROOMS[r.type];
    for (let x = r.x; x < r.x + r.w; x++) {
      if (r.door.y === r.y && r.door.x === x) { wallFace(ctx, def.wall, x, r.y); wallFace(ctx, 'wall_door_open', x, r.y); continue; }
      wallFace(ctx, def.wall, x, r.y);
    }
  }
  // väggföremål
  for (const o of w.objs.values()) {
    if (!o.wall) continue;
    // föreläsningstavlan: formlerna kommer upp under lektionen, ren tavla annars
    const key = o.key === 'lecture_board' && sim.periodNow?.().kind !== 'lesson' ? 'lecture_board_clean' : o.key;
    const im = objImg(key, t) || (o.key === 'wall_window' ? wallImg('wall_window') : null);
    if (im) ctx.drawImage(im, o.x * T, o.y * T + T - im.height);
    else { ctx.fillStyle = '#5c3524'; ctx.fillRect(o.x * T + 2, o.y * T + 3, o.fw * T - 4, 10); }
  }
  // korridorens fönster
  for (let x = w.bx + 1; x < w.bx + w.bw - 1; x += 4) if (!roomAt(w, x, w.by) && ![...w.objs.values()].some((o) => o.wall && o.y === w.by && x >= o.x && x < o.x + o.fw)) wallFace(ctx, 'wall_window', x, w.by);
  // skugga på golvet: under väggraderna och till höger om rummens västra vägg
  ctx.fillStyle = 'rgba(58,34,48,0.16)';
  for (let x = w.bx; x < w.bx + w.bw; x++) if (!roomAt(w, x, w.by)) ctx.fillRect(x * T, (w.by + 1) * T, T, 2);
  for (const r of w.rooms.values()) { const X = r.x * T, Y = (r.y + 1) * T, Wd = r.w * T; ctx.fillRect(X, Y, Wd, 3); ctx.fillRect(X + 4, Y + 3, 2, (r.h - 1) * T - 7); if (!(r.door.oy > r.door.y)) ctx.fillRect(X, (r.y + r.h) * T + 1, Wd, 2); else { ctx.fillRect(X, (r.y + r.h) * T + 1, r.door.x * T - X, 2); ctx.fillRect((r.door.x + 1) * T, (r.y + r.h) * T + 1, X + Wd - (r.door.x + 1) * T, 2); } }
  // 3. tunna väggar
  for (const r of w.rooms.values()) {
    const d = r.door, px0 = r.x * T, px1 = (r.x + r.w) * T, py0 = (r.y + 1) * T, py1 = (r.y + r.h) * T;
    const side = (x, isDoorSide, dy) => {
      if (!isDoorSide) { thinV(ctx, x, py0 - 2, py1); return; }
      thinV(ctx, x, py0 - 2, dy * T); thinV(ctx, x, (dy + 1) * T, py1);
      karm(ctx, x - 2, dy * T, 4, 2); karm(ctx, x - 2, (dy + 1) * T - 2, 4, 2);
    };
    side(px0 + 2, d.x === r.x && d.ox < r.x, d.y);
    side(px1 - 2, d.x === r.x + r.w - 1 && d.ox > d.x, d.y);
    if (d.oy > d.y && d.y === r.y + r.h - 1) {
      thinH(ctx, px0, d.x * T, py1); thinH(ctx, (d.x + 1) * T, px1, py1);
      karm(ctx, d.x * T, py1 - 4, 2, 5); karm(ctx, (d.x + 1) * T - 2, py1 - 4, 2, 5);
    } else thinH(ctx, px0, px1, py1);
  }
  // byggnadens ytterväggar (väster, öster, söder med ingången)
  const bx0 = w.bx * T, bx1 = (w.bx + w.bw) * T, by0 = w.by * T, by1 = (w.by + w.bh) * T;
  ctx.fillStyle = SKUGGA; ctx.fillRect(bx1 + 4, by0 + 4, 3, by1 - by0 + 2); ctx.fillRect(bx0, by1 + 4, w.ex * T - bx0, 2); ctx.fillRect((w.ex + 1) * T, by1 + 4, bx1 - (w.ex + 1) * T + 7, 2);
  tegelV(ctx, bx0 - 4, by0, by1, true); tegelV(ctx, bx1, by0, by1, false);
  tegelH(ctx, bx0 - 4, w.ex * T, by1); tegelH(ctx, (w.ex + 1) * T, bx1 + 4, by1);
  karm(ctx, w.ex * T - 2, by1 - 6, 3, 10); karm(ctx, (w.ex + 1) * T - 1, by1 - 6, 3, 10);
  // takkant ovanför väggraden
  tegelH(ctx, bx0 - 4, bx1 + 4, by0 - 3);

  // 4. möbler och figurer i djupordning
  const list = [];
  ctx.globalAlpha = 0.22;
  for (const o of w.objs.values()) {
    if (o.wall || o.zone || o.x + o.fw < x0 - 1 || o.x > x1 + 1 || o.y > y1 + 1 || o.y + o.fh < y0 - 2) continue;
    const [im, , dir] = objBild(o, 0); if (!im || /^pool/.test(o.key)) continue;
    const sk = markskugga(im), X = o.x * T + ((o.fw * T - im.width) >> 1), Y = (o.y + o.fh) * T - im.height + sk.dy;
    if (dir === 'left') { ctx.save(); ctx.translate(X + im.width + 2, Y); ctx.scale(-1, 1); ctx.drawImage(sk, 0, 0); ctx.restore(); } else ctx.drawImage(sk, X, Y);
  }
  ctx.globalAlpha = 1;
  for (const o of w.objs.values()) {
    if (o.wall || o.zone) continue;   // lekplatserna ritas av life.js
    if (o.x + o.fw < x0 - 1 || o.x > x1 + 1 || o.y > y1 + 1 || o.y + o.fh < y0 - 2) continue;
    // vriden bänk: bakifrån står ryggstödet framför den som sitter; från sidan ritas bänken före dem som sitter på den
    const side = o.key === 'bench' && (o.dir === 'left' || o.dir === 'right');
    list.push({ k: side ? (o.y + 1) * T : (o.y + o.fh) * T + (o.dir === 'up' && o.key === 'bench' ? 1 : 0), o });
  }
  for (const a of sim.agents.values()) {
    if (a.x < x0 - 1 || a.x > x1 + 1 || a.y < y0 - 1 || a.y > y1 + 2) continue;
    list.push({ k: (a.y + 1) * T + 0.5, a });
  }
  if (julAktiv()) { const g = granPlats(w); if (g.x >= x0 - 1 && g.x <= x1 + 1 && g.y >= y0 - 1 && g.y <= y1 + 3) list.push({ k: (g.y + 1) * T, f: (c) => ritaGran(c, w, t) }); }
  sim.life?.depth(list);
  list.sort((p, q) => p.k - q.k);
  for (const it of list) {
    if (it.o) drawObj(ctx, it.o, t, opt);
    else if (it.a) drawAgent(ctx, it.a, sim, opt);
    else it.f(ctx);
  }
  if (sim.bygg?.length) ritaBygge(ctx, sim);
  sim.street?.top(ctx);
  sim.life?.top(ctx);
  // skylten «På utflykt» på klassrumsdörren medan klassen är borta (apprapporten 21 dec, a103)
  for (const u of sim.S.utfl || []) {
    if (u.day !== sim.S.day || u.klar || u.hemma) continue;
    const r = w.rooms.get(u.room); if (!r?.door) continue;
    const s = sim.T('På utflykt'), sw = tw(s) + 6, sx = Math.round(r.door.x * T + 8 - sw / 2), sy = Math.round(r.door.y * T) - 4;
    ctx.fillStyle = '#35222c'; ctx.fillRect(sx - 1, sy - 1, sw + 2, 11); ctx.fillStyle = '#ffe272'; ctx.fillRect(sx, sy, sw, 9);
    ctx.fillStyle = '#965a36'; ctx.fillRect(sx + 2, sy - 3, 1, 2); ctx.fillRect(sx + sw - 3, sy - 3, 1, 2);
    text(ctx, s, sx + 3, sy + 2, { color: '#ae343c' });
  }
  // 5. bubblor ovanpå allt
  for (const a of sim.agents.values()) {
    if (a.kind !== 's') continue;
    const st = a.ref;
    if (!st.cond || a.hide) continue;
    const bx = Math.round((a.x + (a.ox || 0)) * T), by = Math.round((a.y + (a.oy || 0)) * T - (a.hop || 0)) - 22;
    bubble(ctx, bx, by, st.cond.diag ? CONDITIONS[st.cond.id].icon : null, t);
  }
  // «+1» och pengarna under pratbubblorna, så att bubblans text alltid går att läsa (apprapporten 21 dec, a101)
  for (const f of sim.floats) text(ctx, f.text, Math.round(f.x * T + 8), Math.round(f.y * T), { align: 'center', color: f.color, shadow: C.ink, big: !!f.big });
  sim.life?.bubbles(ctx, { x0: cam.x, y0: cam.y + (opt.hudTop || 0) / (cam.z || 1), x1: cam.x + view.w, y1: cam.y + view.h - (opt.hudBottom || 0) / (cam.z || 1) });
  if (opt.showGrades) {
    for (const a of sim.agents.values()) {
      if (a.kind !== 's') continue;
      const g = sim.forecast ? sim.forecast(a.ref) : gradeOf(a.ref.know);
      if (!g) continue;
      const gx = Math.round(a.x * T) + 4, gy = Math.round(a.y * T) - 6;
      ctx.fillStyle = C.ink; ctx.fillRect(gx - 1, gy - 1, 7, 8); ctx.fillStyle = GRADE_COLOR[g]; ctx.fillRect(gx, gy, 5, 6);
      text(ctx, g, gx + 1, gy + 1, { color: '#fff' });
    }
  }
  if (snoHar(sim)) ritaSnofallVarld(ctx, w, cam, view, (x, y) => inBuilding(w, x, y));
  // kvällsdunkel
  const S = sim.S;
  let dark = 0;
  if (S.phase === 'night') dark = 0.55 - Math.abs(sim.night - 0.7) / 0.7 * 0.55 + 0.25;
  else if (S.min > DAY_END) dark = Math.min(0.35, (S.min - DAY_END) / 50 * 0.35);
  if (dark > 0) { ctx.fillStyle = `rgba(20,16,40,${dark.toFixed(3)})`; ctx.fillRect(cam.x, cam.y, view.w + T, view.h + T); }
}

// Lyxpaketets skoluniformer (apprapporten 17 dec, p8): tröjan i varje bildruta blir en marinblå kavaj, med en röd slips
// framifrån. Färger som också finns i huvudet (hår, hud) och konturen lämnas, så att långt hår och armar inte färgas.
function uniformBild(im, sprite) { return charImg('uniform_' + sprite) || im; }   // ritade i tools/pix/ny/figurer.py

// hudfärgen ur figurens ansikte (framifrån): den vanligaste färgen mitt i ansiktet
const HUD = new Map();
// elevens bild som på skolan, med Lyxpaketets uniform (terminsavslutningen)
export function elevBild(sprite) { const im = charImg(sprite); return im && owns('lyx') && meta.uniform !== false ? uniformBild(im, sprite) : im; }
function hudfarg(im, sprite, CH) {
  if (HUD.has(sprite)) return HUD.get(sprite);
  let f = '#f6cc9e';
  try {
    const c = document.createElement('canvas'); c.width = 16; c.height = CH;
    const g = c.getContext('2d'); g.drawImage(im, 0, 0, 16, CH, 0, 0, 16, CH);
    const d = g.getImageData(4, CH - 24 + 8, 8, 6).data, n = new Map();
    for (let i = 0; i < d.length; i += 4) { if (d[i + 3] < 200 || d[i] + d[i + 1] + d[i + 2] < 150) continue; const k = (d[i] << 16) | (d[i + 1] << 8) | d[i + 2]; n.set(k, (n.get(k) || 0) + 1); }
    let best = 0; for (const [k, v] of n) if (v > best) { best = v; f = '#' + k.toString(16).padStart(6, '0'); }
  } catch { /* behåll standardfärgen */ }
  HUD.set(sprite, f); return f;
}

// vaktmästaren bär en kvast och sopar där skräpet ligger (apprapporten 17 dec, a9)
function ritaKvast(ctx, a, x, y, CH, face, moving, t) {
  const fot = y + CH - 1, sopar = !moving && a.cleaning != null;
  const v = face === 'left' ? -1 : 1;
  let hx, hy, bx;   // skaftets topp (handen) och borstens mitt vid golvet
  if (sopar) { const s = Math.round(Math.sin(t * 9) * 3); hx = x + 8 + v * 4; hy = fot - 18; bx = x + 8 + v * 12 + s; }
  else { hx = x + (v > 0 ? 15 : 0); hy = fot - 21; bx = hx + v * (moving ? 2 : 1); }
  const by = fot - 2, n = Math.max(Math.abs(bx - hx), by - hy);
  for (let i = 0; i <= n; i++) {   // skaftet: mörk kontur runt en brun linje
    const px = Math.round(hx + (bx - hx) * i / n), py = Math.round(hy + (by - 3 - hy) * i / n);
    ctx.fillStyle = '#35222c'; ctx.fillRect(px - 1, py, 3, 1); ctx.fillStyle = '#bd7d4a'; ctx.fillRect(px, py, 1, 1);
  }
  ctx.fillStyle = '#35222c'; ctx.fillRect(bx - 3, by - 3, 7, 5);
  ctx.fillStyle = '#ffe272'; ctx.fillRect(bx - 2, by - 2, 5, 3); ctx.fillStyle = '#dc922e'; ctx.fillRect(bx - 2, by, 5, 1);
  if (sopar && Math.floor(t * 6) % 2) { ctx.fillStyle = '#e2d6c0'; ctx.fillRect(bx + v * 4, by - 1, 2, 2); ctx.fillRect(bx + v * 6, by - 3, 1, 1); }   // dammet yr
}

// rummet byggs fram (apprapporten 17 dec, a8): en presenning dras ner nerifrån och upp bakom en byggställning, med dammoln i 1 s
function ritaBygge(ctx, sim) {
  const nu = performance.now();
  sim.bygg = sim.bygg.filter((b) => nu - b.t0 < 1100);
  for (const b of sim.bygg) {
    const k = Math.min(1, (nu - b.t0) / 1000), X = b.x * T, Y = b.y * T, W = b.w * T, H = b.h * T;
    const kvar = Math.round(H * (1 - k));   // presenningen krymper uppåt: rummet syns nerifrån
    if (kvar > 0) {
      ctx.fillStyle = '#c9a777'; ctx.fillRect(X, Y, W, kvar);
      ctx.fillStyle = '#b38c5c'; for (let yy = Y + 3; yy < Y + kvar; yy += 6) ctx.fillRect(X, yy, W, 1);
      ctx.fillStyle = '#8a6440'; ctx.fillRect(X, Y + kvar - 1, W, 1);
    }
    if (k < 0.95) {   // byggställningen: stolpar, plankor och kryss
      ctx.fillStyle = '#5a4048';
      for (let xx = X; xx <= X + W; xx += 2 * T) ctx.fillRect(Math.min(xx, X + W - 2), Y - 4, 2, H + 4);
      for (let yy = Y + 4; yy < Y + H; yy += 2 * T) { ctx.fillStyle = '#5a4048'; ctx.fillRect(X, yy, W, 2); ctx.fillStyle = '#e0b86a'; ctx.fillRect(X, yy, W, 1); }
      ctx.fillStyle = '#7a6658';
      for (let xx = X; xx + 2 * T <= X + W; xx += 2 * T) for (let i = 0; i < 2 * T; i += 2) ctx.fillRect(xx + i, Y + 4 + Math.round(i * (H - 8) / (2 * T)), 2, 2);
    }
    // dammoln längs kanten där presenningen slutar och vid golvet
    const r0 = 3 + Math.round(k * 7), ly = Y + Math.max(kvar, 0), steg = Math.max(8, Math.round(W / 6));
    ctx.fillStyle = k < 0.7 ? '#efe4d0' : '#e2d6c0';
    for (let xx = X + 2, i = 0; xx < X + W; xx += steg, i++) {
      const dy = ((i * 7) % 5) - 2, r = r0 - (i % 2) * 2;
      if (r <= 0) continue;
      ctx.fillRect(xx - r, ly + dy - Math.round(r / 2), r * 2, r);
      ctx.fillRect(xx - Math.round(r / 2), ly + dy - r, r, r * 2);
      ctx.fillRect(xx - r, Y + H + dy - Math.round(r / 2) - 2, r * 2, r);
    }
  }
}

function drawObj(ctx, o, t, opt) {
  // vriden sak: sidobild (vänd åt höger, speglas åt vänster) eller baksida; saknas bilden används framsidan
  const [im, open, dir] = objBild(o, t);
  const bx = o.x * T, bottom = (o.y + o.fh) * T;
  if (im && dir === 'left') { ctx.save(); ctx.translate(bx + ((o.fw * T + im.width) >> 1), bottom - im.height); ctx.scale(-1, 1); ctx.drawImage(im, 0, 0); ctx.restore(); }
  else if (im) ctx.drawImage(im, bx + ((o.fw * T - im.width) >> 1), bottom - im.height);
  if (im && o.openT > 0 && !open && dir === 'down') {   // reserv tills den öppna bilden finns: mörk öppning i dörren
    ctx.fillStyle = '#35222c'; ctx.fillRect(bx + 4, bottom - im.height + 5, 8, im.height - 9);
    ctx.fillStyle = '#ffe272'; ctx.fillRect(bx + 6, bottom - 12, 4, 3);
  }
  if (!im) {
    ctx.fillStyle = C.ink; ctx.fillRect(bx + 1, bottom - 14, o.fw * T - 2, 13);
    ctx.fillStyle = '#d2925a'; ctx.fillRect(bx + 2, bottom - 13, o.fw * T - 4, 11);
  }
  if (opt.selObj === o.id) { ctx.strokeStyle = C.gold; ctx.lineWidth = 1; ctx.strokeRect(bx + 0.5, (o.y) * T + 0.5, o.fw * T - 1, o.fh * T - 1); }
}

function drawAgent(ctx, a, sim, opt) {
  if (a.hide) return;   // i ett slagsmålsmoln
  const p = a.ref;
  const sprite = p.sprite;
  const im0 = charImg(sprite);
  const prov = a.kind === 's' && sim.S?.lyxProv && sim.S.lyxProv.id === p.id && sim.S.lyxProv.dag === sim.S.day && !owns('lyx');   // p104: provar uniformen i dag
  const im = im0 && a.kind === 's' && (prov || owns('lyx') && meta.uniform !== false) ? uniformBild(im0, sprite) : im0;   // Lyxpaketets skoluniformer
  let col = 0;
  const moving = !!a.path || a.amove;
  const pose = moving ? 'stand' : (a.poseT || a.pose);
  if (moving) { const ph = Math.floor((a.walk || 0) * (a.run ? 2.4 : 1.6)) % 4; col = [1, 0, 2, 0][ph]; }
  else if (pose === 'sit' || pose === 'lie') col = 3;
  if (!moving && pose === 'stand' && a.kind === 'p' && a.spot && ['treat', 'research'].includes(a.spot.use)) col = 3;
  let face = a.faceT || a.face || 'down';
  let row = ROW[face];
  // professorn vid katedern: skriver på tavlan en stund (rad 3, bakifrån) och vänder sig sedan mot salen
  if (/^professor_/.test(sprite) && a.goal === 'teach' && !moving && sim.periodNow?.().kind === 'lesson') {
    const ph = (sim.t * 0.6 + (p.id || 0) * 1.7) % 10;
    if (ph < 5.5) { face = 'up'; row = 3; col = Math.floor(sim.t * 3) % 4; }
  }
  const gy = Math.round((a.y + (a.oy || 0)) * T);
  const ko = a.kind === 's' && a.task?.state === 'queue' && !a.path ? (Math.floor(sim.t * 1.5 + (p.id || 0)) % 2) : 0;   // trampar på stället i kön
  // cellens höjd: barnen 24, tonåringar 28, studenter och professorer 30 (Fables ark, 3 eller 4 rader)
  const CH = cellH(sprite);
  let x = Math.round((a.x + (a.ox || 0)) * T) + (a.shake || 0) + ko, y = gy + T - CH - Math.round(a.hop || 0);
  // Vintersportveckan: eleverna på isen glider fram och tillbaka och har skridskor, och ute har de vintermössa
  const vinterUte = a.kind === 's' && vinterHar(sim) && !julAktiv() && !inBuilding(sim.w, Math.round(a.x), Math.round(a.y));
  const skrinner = vinterUte && paBanan(sim.w, a.x, a.y);
  if (skrinner && !moving) {
    const ph = sim.t * 1.4 + (p.id || 0) * 1.7;
    x += Math.round(Math.sin(ph) * 5);
    if (pose !== 'sit' && pose !== 'lie') { face = Math.cos(ph) > 0 ? 'right' : 'left'; row = ROW[face]; col = Math.floor(ph * 1.2) % 2 ? 1 : 2; }
  }
  if (pose === 'sit' && !moving) y -= a.spot?.use === 'sitbench' && a.spot.face === 'up' ? 7 : 3;   // bänk bakifrån: huvudet över ryggstödet
  if (pose === 'sit' && !moving && a.spot?.use === 'student' && a.spot.rowX == null) y += CH - 24;   // längre elever sjunker ner i den lilla stolen (annars skymmer de bänken framför)
  if (pose === 'lie' && !moving && a.kind !== 'd') y -= 6;
  if (a.kind === 'd' && pose === 'sit' && !moving) y += 3;   // skoldjuren sitter på golvet
  // eleverna i bänkarna skriver: en liten nick då och då
  if (a.kind === 's' && a.goal === 'desk' && !moving && ((sim.t * 1.3 + p.id * 0.37) % 3) < 0.22) y += 1;
  // Idrottsön (s9): i bassängen (till midjan i vattnet) och vid basketkorgen (studsar med bollen)
  const simmar = !moving && a.goal === 'swim' && a.spot?.use === 'swim';
  const basket = !moving && a.goal === 'sport' && a.spot?.use === 'sport' && pose === 'stand';
  if (simmar) y -= T + 4 + (Math.floor(sim.t * 2 + (p.id || 0)) % 2);
  if (basket) y -= Math.round(Math.abs(Math.sin(sim.t * 5 + (p.id || 0))) * 3);
  // skugga
  if (!simmar) {
    const sx = Math.round((a.x + (a.ox || 0)) * T) + (a.kind === 'd' ? 3 : 2), sy = gy + T - 3, sw = a.kind === 'd' ? 11 : 13;
    ctx.fillStyle = 'rgba(58,34,48,0.24)'; ctx.fillRect(sx + 2, sy - 1, sw - 4, 1); ctx.fillRect(sx, sy, sw, 2); ctx.fillRect(sx + 2, sy + 2, sw - 4, 1);
  }
  // på cykel: cykeln under och eleven en bit upp, i sidled (Fables sadel: höfterna 8 px över marken)
  const bi = a.bike && streetImg('bike_' + a.bike);
  if (bi) {
    const left = face === 'left' || (face !== 'right' && (a.bikeL ?? false));
    const bx = x - 2, by = gy + T - 16;
    if (left) { ctx.save(); ctx.translate(bx + 20, by); ctx.scale(-1, 1); ctx.drawImage(bi, 0, 0); ctx.restore(); } else ctx.drawImage(bi, bx, by);
    const ky = gy + T - 32 - (moving ? (Math.floor((a.walk || 0) * 3) % 2) : 0);
    if (im) {
      if (left) { ctx.save(); ctx.translate(bx - 1 + 16, ky); ctx.scale(-1, 1); ctx.drawImage(im, 0, ROW.right * CH, 16, CH, 0, 24 - CH, 16, CH); ctx.restore(); }
      else ctx.drawImage(im, 0, ROW.right * CH, 16, CH, bx - 1, ky + 24 - CH, 16, CH);
    }
    return;
  }
  // eleverna i bänkarna lever (apprapporten 17 dec, a10): räcker upp handen, vänder huvudet mot bänkgrannen och skriver
  let lyft = false, vrid = 0;
  if (im && a.kind === 's' && a.goal === 'desk' && !moving && pose === 'sit' && face === 'up' && a.spot?.rowX == null && sim.periodNow?.().kind === 'lesson') {
    const per = 8 + (p.id % 5), tt = sim.t + p.id * 2.3, c = tt % per, n = Math.floor(tt / per), m = (n + p.id) % 4;
    if (m === 0 && c < 1.6) lyft = true;
    else if (m === 2 && c < 1.4) vrid = (p.id + n) % 2 ? 1 : -1;
    else if (c > 3 && c < 5) x += Math.floor(sim.t * 4) % 2;   // skriver: axlarna rör sig lite
  }
  if (im && vrid) {   // huvudet från sidobilden, kroppen bakifrån (sittbilderna har huvudet på samma höjd)
    const hh = CH - 24 + 15;
    if (vrid < 0) { ctx.save(); ctx.translate(x + 16, y); ctx.scale(-1, 1); ctx.drawImage(im, 3 * 16, ROW.right * CH, 16, hh, 0, 0, 16, hh); ctx.restore(); }
    else ctx.drawImage(im, 3 * 16, ROW.right * CH, 16, hh, x, y, 16, hh);
    ctx.drawImage(im, 3 * 16, ROW.up * CH + hh, 16, CH - hh, x, y + hh, 16, CH - hh);
    if (julAktiv()) ritaLuva(ctx, x, y, CH, vrid < 0 ? 'left' : 'right', im);
  } else if (im) {
    if (face === 'left') { ctx.save(); ctx.translate(x + 16, y); ctx.scale(-1, 1); ctx.drawImage(im, col * 16, row * CH, 16, CH, 0, 0, 16, CH); ctx.restore(); }
    else ctx.drawImage(im, col * 16, row * CH, 16, CH, x, y, 16, CH);
    if (simmar) {   // vattnet över benen och en krusning runt midjan
      const wy = gy - 11;
      ctx.fillStyle = '#58a2e4'; ctx.fillRect(x + 1, wy, 14, 7);
      ctx.fillStyle = '#96d2f0'; for (let i = 0; i < 14; i += 2) ctx.fillRect(x + 1 + i, wy + ((i / 2 + Math.floor(sim.t * 3)) % 2), 2, 1);
    }
    if (basket) {   // bollen studsar mellan händerna och golvet
      const ph = Math.abs(Math.sin(sim.t * 5 + (p.id || 0))), bx = x + 11, byb = gy + T - 6 - Math.round(ph * (CH - 14));
      ctx.fillStyle = '#35222c'; ctx.fillRect(bx - 1, byb - 1, 6, 6); ctx.fillStyle = '#f07c38'; ctx.fillRect(bx, byb, 4, 4); ctx.fillStyle = '#ffe272'; ctx.fillRect(bx, byb, 1, 1);
    }
    // på kurs (s7): en uppslagen bok över huvudet
    if (a.kind === 'p' && p.kurs) { const by = y + (CH - 24) - 7 + (Math.floor(sim.t * 2) % 2); ctx.fillStyle = '#35222c'; ctx.fillRect(x + 4, by - 1, 9, 6); ctx.fillStyle = '#fffdf6'; ctx.fillRect(x + 5, by, 3, 4); ctx.fillRect(x + 9, by, 3, 4); ctx.fillStyle = '#58a2e4'; ctx.fillRect(x + 8, by, 1, 4); }
    if (prov) {   // p104: en lapp med en guldstjärna över huvudet, så att man hittar eleven som provar uniformen
      const ly = y + (CH - 24) - 15 + (Math.floor(sim.t * 2) % 2), lx = x + 3;
      ctx.fillStyle = '#35222c'; ctx.fillRect(lx, ly, 10, 9); ctx.fillStyle = '#fffdf6'; ctx.fillRect(lx + 1, ly + 1, 8, 7);
      ctx.fillStyle = '#e0a030'; ctx.fillRect(lx + 4, ly + 2, 2, 1); ctx.fillRect(lx + 3, ly + 3, 4, 1); ctx.fillRect(lx + 2, ly + 4, 6, 1); ctx.fillRect(lx + 3, ly + 5, 4, 1); ctx.fillRect(lx + 3, ly + 6, 1, 1); ctx.fillRect(lx + 6, ly + 6, 1, 1);
      ctx.fillStyle = '#ffe272'; ctx.fillRect(lx + 4, ly + 3, 1, 1);
    }
    if (a.kind === 's' && julAktiv()) ritaLuva(ctx, x, y, CH, face, im);
    else if (vinterUte) ritaVintermossa(ctx, x, y, CH, p.id || 0, im);
    if (skrinner) ritaSkridskor(ctx, x, gy);
  } else {
    ctx.fillStyle = C.ink; ctx.fillRect(x + 4, y + 4, 8, 19);
    ctx.fillStyle = a.kind === 's' ? '#58a2e4' : '#dc4c44'; ctx.fillRect(x + 5, y + 12, 6, 10);
    ctx.fillStyle = '#f6cc9e'; ctx.fillRect(x + 5, y + 5, 6, 6);
  }
  if (lyft) {   // uppräckt hand på höger sida, i elevens egen hudfärg
    const o = CH - 24, hud = hudfarg(im, sprite, CH), ax = x + 12, top = y + o + 3 + (Math.floor(sim.t * 3) % 2), axel = y + o + 13;
    ctx.fillStyle = '#35222c'; ctx.fillRect(ax - 1, top + 2, 4, axel - top - 1); ctx.fillRect(ax - 1, top - 1, 5, 5);   // kontur: armen och handen
    ctx.fillStyle = hud; ctx.fillRect(ax, top + 3, 2, axel - top - 3); ctx.fillRect(ax, top, 3, 3);
    ctx.fillStyle = 'rgba(58,34,48,0.3)'; ctx.fillRect(ax + 2, top + 2, 1, 1);
  }
  if (a.kind === 'p' && p.role === 'janitor') ritaKvast(ctx, a, x, y, CH, face, moving, sim.t);
  // hemma från utflykten (apprapporten 21 dec, a103): en vimpel i handen resten av dagen
  if (a.kind === 's' && p.souv === sim.S.day && !a.bike && !(pose === 'sit' && !moving)) {
    const vx = face === 'left' ? x + 2 : x + 13, vy = y + (CH - 24) + 6, fl = Math.floor(sim.t * 4 + p.id) % 2, dir = face === 'left' ? -1 : 1;
    ctx.fillStyle = '#35222c'; ctx.fillRect(vx - 1, vy - 1, 3, 11);
    ctx.fillStyle = '#965a36'; ctx.fillRect(vx, vy, 1, 10);
    const fc = ['#dc4c44', '#4470cc', '#357f3e', '#ffe272'][p.id % 4];
    for (let k = 0; k < 6; k++) { const hh = Math.max(1, 4 - Math.floor(k * 0.7)); ctx.fillStyle = '#35222c'; ctx.fillRect(vx + dir * (k + 1), vy - 1 + (fl && k > 2 ? 1 : 0), 1, hh + 2); }
    for (let k = 0; k < 6; k++) { const hh = Math.max(1, 4 - Math.floor(k * 0.7)) ; ctx.fillStyle = fc; ctx.fillRect(vx + dir * (k + 1), vy + (fl && k > 2 ? 1 : 0), 1, hh); }
  }
  // föreläsningssalen: stolsryggarna ritas över den som sitter (Fables lecture_row_back)
  if (a.spot?.rowX != null && pose === 'sit' && !moving && !a.path) {
    const bk = objImg('lecture_row_back', 0);
    if (bk) ctx.drawImage(bk, (a.spot.x - a.spot.rowX) * 16, 0, 16, bk.height, a.spot.x * T, (a.spot.y + 1) * T - bk.height, 16, bk.height);
  }
  // kön och behandlingen hos skolsköterskan m.fl. (apprapporten 17 dec, a25)
  if (a.kind === 's' && a.task) {
    if (a.task.state === 'queue') {   // en liten klocka: eleven väntar på sin tur
      const cx = x + 13, cy = y + (CH - 24) + 2;
      ctx.fillStyle = C.ink; ctx.fillRect(cx - 1, cy - 1, 7, 7); ctx.fillStyle = '#fffdf6'; ctx.fillRect(cx, cy, 5, 5);
      ctx.fillStyle = C.ink; ctx.fillRect(cx + 2, cy + 1, 1, 2); const ph = Math.floor(sim.t * 2) % 4; ctx.fillRect(cx + 2 + [0, 1, 0, -1][ph], cy + 2 + [-1, 0, 1, 0][ph], 1, 1);
    } else if (a.task.state === 'treat' && a.task.total) {   // behandlingsmätare
      const k = Math.max(0, Math.min(1, 1 - a.task.left / a.task.total)), bx = x + 1, by = y + (CH - 24) - 4;
      ctx.fillStyle = C.ink; ctx.fillRect(bx - 1, by - 1, 16, 4); ctx.fillStyle = '#ebdfcd'; ctx.fillRect(bx, by, 14, 2); ctx.fillStyle = '#6cc04e'; ctx.fillRect(bx, by, Math.round(14 * k), 2);
    }
  }
  if (a.moln > 0) {   // misslyckad behandling: ett litet regnmoln
    a.moln -= 1 / 60;
    const mx = x + 3, my = y + (CH - 24) - 8;
    ctx.fillStyle = C.ink; ctx.fillRect(mx, my + 1, 11, 4); ctx.fillRect(mx + 2, my, 7, 6);
    ctx.fillStyle = '#85737a'; ctx.fillRect(mx + 1, my + 2, 9, 2); ctx.fillRect(mx + 3, my + 1, 5, 4);
    ctx.fillStyle = '#58a2e4'; const d = Math.floor(sim.t * 8) % 3; ctx.fillRect(mx + 3, my + 7 + d, 1, 2); ctx.fillRect(mx + 7, my + 8 + ((d + 1) % 3), 1, 2);
  }
  if (opt.selAgent === a.id) {
    ctx.fillStyle = C.gold; ctx.fillRect(x + 6, y - 5, 4, 1); ctx.fillRect(x + 7, y - 4, 2, 2);
  }
  // personal som är trött: zzz
  if (a.kind === 'p' && p.energy < 0.3 && Math.floor(sim.t * 2) % 2) text(ctx, 'Z', x + 12, y - 2, { color: C.blue });
}

function bubble(ctx, x, y, iconName, t) {
  const bob = Math.round(Math.sin(t * 3 + x) * 1);
  y += bob;
  const def = uiDef('bubble');
  if (def?.img) {
    const im = def.img, s = def.slice || 5, W = 18, H = 17;
    // enkel 9-slice med spets: rita hela bilden uttöjd i mitten
    ctx.drawImage(im, 0, 0, s, s, x - 1, y, s, s);
    ctx.drawImage(im, im.width - s, 0, s, s, x + W - 1 - s, y, s, s);
    ctx.drawImage(im, 0, im.height - s, s, s, x - 1, y + H - s, s, s);
    ctx.drawImage(im, im.width - s, im.height - s, s, s, x + W - 1 - s, y + H - s, s, s);
    ctx.drawImage(im, s, 0, im.width - 2 * s, s, x - 1 + s, y, W - 2 * s, s);
    ctx.drawImage(im, s, im.height - s, im.width - 2 * s, s, x - 1 + s, y + H - s, W - 2 * s, s);
    ctx.drawImage(im, 0, s, s, im.height - 2 * s, x - 1, y + s, s, H - 2 * s);
    ctx.drawImage(im, im.width - s, s, s, im.height - 2 * s, x + W - 1 - s, y + s, s, H - 2 * s);
    ctx.drawImage(im, s, s, im.width - 2 * s, im.height - 2 * s, x - 1 + s, y + s, W - 2 * s, H - 2 * s);
  } else {
    ctx.fillStyle = C.ink; ctx.fillRect(x - 1, y, 18, 15); ctx.fillStyle = '#fff'; ctx.fillRect(x, y + 1, 16, 13);
    ctx.fillStyle = C.ink; ctx.fillRect(x + 7, y + 15, 3, 2);
  }
  if (iconName) { const im = iconImg(iconName); if (im) ctx.drawImage(im, x + 2, y + 2); }
  else text(ctx, '?', x + 8, y + 4, { big: true, align: 'center', color: C.red });
}

// byggrutan (spöket) när ett rum placeras
export function drawGhost(ctx, g, ok, t) {
  const x = g.x * T, y = g.y * T, w = g.w * T, h = g.h * T;
  if (g.yard) {   // lekplats: bara en ruta, ingen vägg och inget storlekshandtag
    ctx.fillStyle = ok ? 'rgba(108,192,78,0.4)' : 'rgba(220,76,68,0.4)'; ctx.fillRect(x, y, w, h);
    const blink = Math.floor(t * 4) % 2 ? C.gold : '#fff';
    ctx.fillStyle = blink; ctx.fillRect(x, y, w, 1); ctx.fillRect(x, y + h - 1, w, 1); ctx.fillRect(x, y, 1, h); ctx.fillRect(x + w - 1, y, 1, h);
    return;
  }
  ctx.fillStyle = ok ? 'rgba(108,192,78,0.35)' : 'rgba(220,76,68,0.35)';
  ctx.fillRect(x, y, w, h);
  ctx.fillStyle = ok ? 'rgba(62,143,74,0.5)' : 'rgba(168,50,58,0.5)';
  ctx.fillRect(x, y, w, T);    // väggraden
  const blink = Math.floor(t * 4) % 2 ? C.gold : '#fff';
  ctx.fillStyle = blink;
  ctx.fillRect(x, y, w, 1); ctx.fillRect(x, y + h - 1, w, 1); ctx.fillRect(x, y, 1, h); ctx.fillRect(x + w - 1, y, 1, h);
  // dörren
  if (ok && g.door) { ctx.fillStyle = '#965a36'; ctx.fillRect(g.door.x * T + 4, g.door.y * T + 4, 8, 8); }
  // handtaget i hörnet ritas i HUD:en (js/game.js drawHandle), lika stort oavsett zoom
}
export function drawTileCursor(ctx, x, y, fw, ok, t) {
  ctx.fillStyle = ok ? 'rgba(108,192,78,0.45)' : 'rgba(220,76,68,0.45)';
  ctx.fillRect(x * T, y * T, fw * T, T);
  const def = uiDef('cursor_tile');
  if (def?.img) for (let i = 0; i < fw; i++) ctx.drawImage(def.img, (x + i) * T, y * T);
}
export { inBuilding, isBuildingWall, idx };
