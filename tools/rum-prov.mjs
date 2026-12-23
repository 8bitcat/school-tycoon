// Provkör 1.1-tillägget «rum och saker»: större klassrum, köpa bänkar, vrida rum (dörren flyttas), flytta och vrida
// inredning, snackautomatens pengar. Skärmbilder + kontroller. node tools/rum-prov.mjs [utmapp] [--en]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';

const OUT = process.argv[2] || 'shots/rum';
fs.mkdirSync(OUT, { recursive: true });
const PORT = +(process.env.PROV_PORT || 8981);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 3 })).newPage();
const errors = [];
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e.stack || e)));
await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
// guiden (1.4.0) pausar en ny Ekbacka – de här proven gäller spelet, inte guiden (tools/guide-prov.mjs)
await page.addInitScript(() => { try { localStorage.setItem('schooltycoon.guide', 'hoppad'); } catch { /* */ } });
await page.goto(`http://127.0.0.1:${PORT}/?lang=${process.argv.includes('--en') ? 'en' : 'sv'}`);
await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
await page.evaluate(() => window.__st.newGame(0));
await page.waitForTimeout(300);
const shot = async (n) => { await page.waitForTimeout(500); await page.screenshot({ path: `${OUT}/${n}.png` }); };
const fail = [];
const check = (ok, msg) => { if (!ok) fail.push(msg); console.log((ok ? 'OK  ' : 'FEL ') + msg); };

// 1. byggläget: klassrummet börjar större, Vrid flyttar dörren
let r = await page.evaluate(() => {
  const { G } = window.__st, g = G.game; G.sim.S.cash = 99999; g.st.toast = null;
  g.startBuild('class'); const gh = g.st.ghost; const before = { ...gh.door };
  return { w: gh.w, h: gh.h, ok: gh.chk.ok, door: before };
});
check(r.w === 6 && r.h === 5 && r.ok, `nytt klassrum börjar 6x5 (fick ${r.w}x${r.h}, ok=${r.ok})`);
await shot('01-bygg-start');
const sides = await page.evaluate(() => {
  const { G } = window.__st, g = G.game, out = [];
  for (let i = 0; i < 4; i++) { g.turnGhost(); const d = g.st.ghost.door; out.push(d ? `${d.x},${d.y}->${d.ox},${d.oy}` : 'ingen'); }
  return out;
});
console.log('vrid i byggläget:', sides.join(' | '));
check(new Set(sides).size >= 3, 'Vrid ger dörren på minst tre olika väggar');
await shot('02-bygg-vriden');
// bygg med dörren åt väster
r = await page.evaluate(async () => {
  const { G } = window.__st, g = G.game, sim = G.sim, w = sim.w;
  const W = await import('/js/world.js');
  for (let i = 0; i < 4 && W.doorSide(g.st.ghost.door) !== 1; i++) g.turnGhost();
  const side = W.doorSide(g.st.ghost.door);
  const n0 = w.rooms.size;
  g.st.ghost && (await Promise.resolve());
  // tryck på Bygg (samma som knappen)
  const gh = g.st.ghost; const room = W.buildRoom(w, gh.type, gh.x, gh.y, gh.w, gh.h, gh.side); sim.S.cash -= gh.chk.cost; sim.afterBuild();
  g.st.mode = null; g.st.ghost = null;
  return { side, built: w.rooms.size - n0, id: room.id, door: room.door, desks: sim.deskCount(room) };
});
check(r.built === 1 && r.side === 1 && r.door.ox < r.door.x, `klassrum byggt med dörren åt väster (sida ${r.side})`);
const roomId = r.id;
console.log('bänkar i 6x5:', r.desks);
// 2. vrid det byggda rummet runt
const turns = await page.evaluate(async (id) => {
  const { G } = window.__st, sim = G.sim, w = sim.w; const W = await import('/js/world.js');
  const rm = w.rooms.get(id), out = [];
  for (let i = 0; i < 4; i++) { const d = W.turnRoom(w, rm); sim.afterBuild(); out.push({ side: d ? W.doorSide(d) : null, desks: sim.deskCount(rm), conn: W.allConnected(w), teach: rm.items.some((q) => w.objs.get(q)?.key === 'teacher_desk') }); }
  return out;
}, roomId);
console.log('vrid rummet:', JSON.stringify(turns));
check(turns.every((q) => q.side !== null && q.conn && q.teach && q.desks > 0), 'rummet vrids fyra gånger, nås och får möbler igen');
// 3. anställ lärare, köp två bänkar till
r = await page.evaluate(async (id) => {
  const { G } = window.__st, sim = G.sim, w = sim.w, S = sim.S; const W = await import('/js/world.js');
  const rm = w.rooms.get(id);
  // dörren söderut igen (som de flesta)
  for (let i = 0; i < 4 && W.doorSide(rm.door) !== 0; i++) W.turnRoom(w, rm);
  sim.afterBuild();
  const cs = sim.candidates('teacher'); sim.hire(cs[cs.length - 1]);
  const d0 = sim.deskCount(rm), s0 = S.students.filter((q) => q.cls === id).length;
  let placed = 0;
  for (let y = rm.y + 1; y < rm.y + rm.h && placed < 2; y++) for (let x = rm.x; x < rm.x + rm.w && placed < 2; x++) if (W.placeDecor(w, 'desk', x, y)) placed++;
  const out = W.placeDecor(w, 'desk', w.ex - 3, w.ey - 2);   // korridoren: ska nekas
  S.rep = 90; sim.afterBuild();
  return { d0, d1: sim.deskCount(rm), s0, s1: S.students.filter((q) => q.cls === id).length, placed, corridor: !!out };
}, roomId);
check(r.placed === 2 && r.d1 === r.d0 + 2, `två köpta bänkar räknas (${r.d0} → ${r.d1})`);
check(!r.corridor, 'en bänk går inte att ställa i korridoren');
check(r.s1 > r.s0, `fler elever skrivs in (${r.s0} → ${r.s1})`);
// 4. inredning i korridoren: snackautomat, bänk, skåp – vrid och flytta
r = await page.evaluate(async () => {
  const { G } = window.__st, sim = G.sim, w = sim.w; const W = await import('/js/world.js');
  const free = [];
  for (let y = w.by + 1; y < w.by + w.bh - 1; y++) for (let x = w.bx; x < w.bx + w.bw; x++) { const i = W.idx(w, x, y); if (!w.room[i] && !w.occ[i]) free.push([x, y]); }
  const put = (k) => { for (const [x, y] of free) { const o = W.placeDecor(w, k, x, y); if (o) return o; } return null; };
  const v = put('vending'), b = put('bench'), l = put('locker_red'), t = put('trash_bin');
  sim.afterBuild();
  const dirs = [];
  let cur = v;
  for (let i = 0; i < 4; i++) { cur = W.rotateObj(w, cur) || cur; dirs.push({ dir: cur.dir || 'down', spot: cur.spots.map((s) => `${s.x - cur.x},${s.y - cur.y},${s.face}`).join(' ') }); }
  let bc = b; const bdirs = [];
  for (let i = 0; i < 4; i++) { const n = W.rotateObj(w, bc); bdirs.push(n ? `${n.dir || 'down'} ${n.fw}x${n.fh} ${n.spots.length}` : 'nej'); if (n) bc = n; }
  // flytta skåpet två rutor
  const lx = l.x, ly = l.y; let moved = null;
  for (const [x, y] of free) if (Math.abs(x - lx) + Math.abs(y - ly) >= 2) { moved = W.moveObj(w, l, x, y); if (moved) break; }
  sim.afterBuild();
  return { vid: cur.id, dirs, bdirs, moved: moved ? [lx, ly, moved.x, moved.y, moved.id === l.id] : null, conn: W.allConnected(w), v: [cur.x, cur.y], b: [bc.x, bc.y], t: !!t };
});
console.log('automat vriden:', JSON.stringify(r.dirs));
console.log('bänk vriden:', r.bdirs.join(' | '));
check(new Set(r.dirs.map((d) => d.dir)).size >= 2, 'automaten vrids (riktningar där ingen kan köpa hoppas över)');
check(r.dirs.every((d) => d.spot.length > 0), 'automaten har alltid en köplats framför sig');
check(r.moved && r.moved[4], 'skåpet flyttas och behåller sitt id');
check(r.conn, 'allt går fortfarande att nå');
const vid = r.vid;
// sparning: riktning och plats följer med
r = await page.evaluate((vid) => {
  const { G } = window.__st; const o = G.sim.w.objs.get(vid); o.dir = undefined;
  G.sim.w.objs.forEach((q) => { if (q.deco === 'bench') q._mark = q.dir; });
  G.persist(); G.playLevel(0);
  const w = G.sim.w; return { benches: [...w.objs.values()].filter((q) => q.deco === 'bench').map((q) => `${q.dir || 'down'} ${q.fw}x${q.fh}`), desks: [...w.objs.values()].filter((q) => q.deco === 'desk').length };
}, vid);
console.log('efter laddning:', JSON.stringify(r));
check(r.desks === 2, 'köpta bänkar finns kvar efter laddning');
// 5. bilder: vriden inredning och rutorna
await page.evaluate(() => {
  const { G } = window.__st, g = G.game, w = G.sim.w; g.st.toast = null;
  const v = [...w.objs.values()].find((q) => q.deco === 'vending');
  g.cam.z = 3; g.centerOn(v.x, v.y); g.st.sel = { kind: 'obj', id: v.id };
});
await shot('03-automat-ruta');
// alla vridbara saker i fyra riktningar: en rad per sak (ner, vänster, upp, höger), med en elev på varje bänk
await page.evaluate(async () => {
  const { G } = window.__st, g = G.game, sim = G.sim, w = sim.w; const W = await import('/js/world.js');
  for (const o of [...w.objs.values()]) if (o.deco && !o.room) W.removeObj(w, o);
  const keys = ['vending', 'locker_blue', 'water_fountain', 'bookshelf_tall', 'trophy_case', 'bench'];
  // den sida av korridoren där flest rutor är fria
  const freeIn = (x0) => { let n = 0; for (let y = w.by + 1; y < w.by + 13; y++) for (let x = x0; x < x0 + 9; x++) { const i = W.idx(w, x, y); if (!w.room[i] && !w.occ[i]) n++; } return n; };
  const x0 = freeIn(w.bx) >= freeIn(w.bx + w.bw - 9) ? w.bx : w.bx + w.bw - 9, y0 = w.by + 1;
  const placed = [];
  keys.forEach((k, j) => ['down', 'left', 'up', 'right'].forEach((dir, i) => {
    const x = x0 + i * 2 + (k === 'bench' && i % 2 === 0 ? 0 : 0), y = y0 + j * 2;
    const o = W.placeDecor(w, k, x, y); if (!o) { placed.push(k + ':plats'); return; }
    const r = dir === 'down' ? o : W.moveObj(w, o, x, y, dir); placed.push(k + ':' + dir + ':' + (r ? 'ok' : 'nej'));
  }));
  sim.afterBuild(); g.st.sel = null; g.cam.z = 2; g.centerOn(x0 + 5, y0 + 5);
  window.__placed = placed;
});
console.log('vridna:', await page.evaluate(() => window.__placed.filter((q) => !q.endsWith('ok')).join(' ') || 'alla ok'));
await shot('04-vridna');
await page.evaluate(() => { const { G } = window.__st, w = G.sim.w; const b = [...w.objs.values()].filter((q) => q.deco === 'bench');
  // en elev på varje vriden bänk
  const kids = [...G.sim.agents.values()].filter((a) => a.kind === 's');
  b.forEach((o, i) => { const a = kids[i]; const sp = o.spots[0]; if (!a || !sp) return; a.path = null; a.x = sp.x; a.y = sp.y; a.pose = 'sit'; a.face = sp.face; a.goal = 'bench'; a.wait = 99; a.spot = sp; });
  G.game.centerOn(b[1].x + 2, b[0].y - 2); });
await shot('04b-vridna-bankar');
await page.evaluate(() => {
  const { G } = window.__st, g = G.game, w = G.sim.w; const rm = [...w.rooms.values()].find((q) => q.type === 'class');
  g.cam.z = 2; g.centerOn(rm.x + rm.w / 2, rm.y + rm.h / 2); g.st.sel = { kind: 'room', id: rm.id };
});
await shot('05-rum-ruta');
// 6. flyttläget i spelet: tryck var den ska stå
r = await page.evaluate(async () => {
  const { G } = window.__st, g = G.game, w = G.sim.w; const W = await import('/js/world.js');
  let o = null; for (let y = w.by + 2; y < w.by + w.bh - 2 && !o; y++) for (let x = w.bx; x < w.bx + w.bw && !o; x++) o = W.placeDecor(w, 'trash_bin', x, y);
  g.startMove(o);
  const mode = g.st.mode, x0 = o.x;
  let tx = null, n = o;
  for (let dx = 1; dx < 8 && tx === null; dx++) for (const sx of [dx, -dx]) {
    g.st.mode = 'move'; g.tryMoveAt(o.x + sx, o.y); n = w.objs.get(o.id);
    if (n.x !== x0) { tx = o.x + sx; break; }
  }
  return { mode, after: g.st.mode, x0, x1: n.x, tx };
});
check(r.mode === 'move' && r.after === null && r.x1 === r.tx, `flyttläget flyttar papperskorgen (${r.x0} → ${r.x1})`);
// 7. en hel dag med automaten: pengar in
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S; sim.speed = 3; const c0 = S.stats.vend || 0;
  for (let d = 0; d < 2; d++) { for (let i = 0; i < 3000 && S.phase === 'day'; i++) sim.update(0.05); for (let i = 0; i < 40; i++) sim.update(0.05); }
  const v = [...sim.w.objs.values()].find((q) => q.deco === 'vending');
  return { vend: (S.stats.vend || 0) - c0, earned: v?.earned || 0, students: S.students.length };
});
console.log('snackautomaten, 2 dagar:', JSON.stringify(r));
check(r.vend >= 80, `automaten ger pengar (${r.vend} kr på två dagar)`);
console.log(errors.length ? 'KONSOLFEL:\n' + errors.join('\n') : 'inga konsolfel');
console.log(fail.length ? `\n${fail.length} KONTROLLER FALLERADE` : '\nalla kontroller ok');
await browser.close(); srv.close();
process.exit(fail.length || errors.length ? 1 : 0);
