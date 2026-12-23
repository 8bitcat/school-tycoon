// Provkör 1.1.1: önskemål, händelsekort, snödag, kompisar och bråk, skåpen, hoppa hage, versionsraden.
// node tools/handelse-prov.mjs [utmapp] [--en]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';
const OUT = process.argv[2] || 'shots/handelse';
fs.mkdirSync(OUT, { recursive: true });
const PORT = +(process.env.PROV_PORT || 8987);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 3 })).newPage();
const errors = [];
page.on('console', (m) => {  if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e.stack || e)));
await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
// guiden (1.4.0) pausar en ny Ekbacka – de här proven gäller spelet, inte guiden (tools/guide-prov.mjs)
await page.addInitScript(() => { try { localStorage.setItem('schooltycoon.guide', 'hoppad'); } catch { /* */ } });
await page.goto(`http://127.0.0.1:${PORT}/?lang=${process.argv.includes('--en') ? 'en' : 'sv'}`);
await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
await page.waitForTimeout(1500);
const shot = async (n, ms = 500) => { await page.waitForTimeout(ms); await page.screenshot({ path: `${OUT}/${n}.png` }); };
await shot('01-start-version');
const fail = []; const check = (ok, m) => { if (!ok) fail.push(m); console.log((ok ? 'OK  ' : 'FEL ') + m); };
await page.evaluate(() => window.__st.newGame(0));
await page.waitForTimeout(300);
let r = await page.evaluate(async () => {
  const { G } = window.__st, sim = G.sim, w = sim.w, S = sim.S; S.cash = 99999;
  const W = await import('/js/world.js');
  W.buildRoom(w, 'class', w.bx + 1, w.by, 7, 6); W.buildRoom(w, 'class', w.bx + 9, w.by, 6, 5); W.buildRoom(w, 'toilet', w.bx + 1, w.by + 8, 4, 4); W.buildRoom(w, 'staff', w.bx + 17, w.by + 9, 4, 4); sim.afterBuild();
  const hire = (role) => { const cs = sim.candidates(role); return sim.hire(cs[cs.length - 1]); };
  hire('teacher'); hire('teacher'); hire('janitor'); S.rep = 70; sim.afterBuild();
  let n = 0; for (const k of ['locker_red', 'locker_blue', 'locker_green', 'trophy_case']) for (let x = w.bx + 16; x < w.bx + w.bw && n < 4; x++) { if (W.placeDecor(w, k, x, w.by + 1)) { n++; break; } }
  const cy = w.by + w.bh + 5;
  for (const [k, cx] of [['hopscotch', w.ex - 3], ['king', w.ex - 7], ['jumprope', w.ex + 3]]) { const p = W.findYardSpot(w, k, cx, cy); W.placeYard(w, k, p[0], p[1]); }
  sim.afterBuild();
  return { students: S.students.length, decor: n };
});
console.log('skolan:', JSON.stringify(r));
// önskemål och händelsekort
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S, g = G.game; S.day = 3; S.termDay = 3; g.st.toast = null;
  sim.events.newWish(); sim.events.show();
  return { wish: sim.events.wishText(), card: sim.events.card?.title, paused: sim.paused };
});
console.log('önskan och kort:', JSON.stringify(r));
check(!!r.wish && !!r.card && r.paused, 'en önskan och ett händelsekort visas, spelet pausas');
await shot('02-kort');
r = await page.evaluate(() => { const { G } = window.__st, sim = G.sim; const c0 = sim.S.cash; sim.events.choose(0); return { paused: sim.paused, card: !!sim.events.card, dc: sim.S.cash - c0 }; });
check(!r.paused && !r.card, `valet stänger kortet (kassan ändrades ${r.dc} kr)`);
await shot('03-onskan');
// uppfyll önskan (om den går att uppfylla direkt med inredning eller lekplats)
r = await page.evaluate(async () => {
  const { G } = window.__st, sim = G.sim, S = sim.S, w = sim.w; const W = await import('/js/world.js');
  const wi = S.wish; if (!wi) return { skip: 'ingen' };
  const c0 = S.cash;
  if (wi.kind === 'yard') { const p = W.findYardSpot(w, wi.key, w.ex + 8, w.by + w.bh + 6); W.placeYard(w, wi.key, p[0], p[1]); }
  else if (wi.kind === 'deco' || wi.kind === 'desks') {
    const key = wi.kind === 'desks' ? 'desk' : wi.key; let need = wi.kind === 'desks' ? 2 : 1;
    const rm = wi.room ? w.rooms.get(wi.room) : null;
    const xs = rm ? [rm.x, rm.x + rm.w] : [w.bx, w.bx + w.bw], ys = rm ? [rm.y + 1, rm.y + rm.h] : [w.by + 1, w.by + w.bh - 1];
    for (let y = ys[0]; y < ys[1] && need; y++) for (let x = xs[0]; x < xs[1] && need; x++) if (W.placeDecor(w, key, x, y)) need--;
  } else return { skip: wi.kind };
  sim.afterBuild(); for (let i = 0; i < 30; i++) sim.update(0.05);
  return { done: !S.wish, got: S.cash - c0, kind: wi.kind };
});
console.log('önskan:', JSON.stringify(r));
if (!r.skip) check(r.done && r.got > 0, `önskan uppfylls och ger pengar (+${r.got} kr)`);
// en hel dag: skåpen (morgon, rast och på väg hem)
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S; sim.startDay(); if (sim.events.card) sim.events.choose(0); sim.agents.clear(); S.min = 7 * 60 + 30; S.evAt = 0; S.evDay = S.day; if (sim.events.card) sim.events.choose(0); sim.paused = false; sim.resume(); sim.speed = 1;
  let lock = 0, open = 0;
  const seen = {}; let pz = 0; for (let i = 0; i < 2000; i++) { if (sim.events.card) sim.events.choose(0); sim.update(0.05); if (sim.paused && !pz) pz = Math.round(S.min) + ':' + (sim.events.card?.id || '-') + ':' + G.menus.open; for (const a of sim.agents.values()) { seen[a.goal] = (seen[a.goal] || 0) + 1; if (a.goal === 'locker' && !a.path) lock++; } for (const o of sim.w.objs.values()) if (o.openT > 0) open++; }
  const ls = []; for (const o of sim.w.objs.values()) if (o.spots) for (const s of o.spots) if (s.use === 'locker') ls.push(s.taken || 0);
  return { paused: sim.paused, lock, open, min: Math.round(S.min), ls, studs: [...sim.agents.values()].filter((a) => a.kind === 's').length, day: S.day, per: sim.period?.()?.kind };
});
console.log('skåpen under dagen:', JSON.stringify(r));
check(r.lock > 0 && r.open > 0, 'eleverna går till skåpen och dörren öppnas');
// snödag på rasten: snöbollar, kompisar, bråk
await page.evaluate(() => { const { G } = window.__st, sim = G.sim, S = sim.S; S.snow = S.day; S.snowCalm = 0; S.min = 8 * 60 + 58; S.evAt = 0; if (sim.events.card) sim.events.choose(0); sim.paused = false; sim.life.L.nFights = 0; S.students.forEach((s) => { s.friends = []; s.foe = 0; }); });
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S;
  for (let i = 0; i < 4000 && S.min < 12 * 60 + 25; i++) { if (sim.events.card) sim.events.choose(0); sim.update(0.05); }
  const fr = S.students.reduce((n, s) => n + (s.friends?.length || 0), 0) / 2;
  return { min: Math.round(S.min), friendPairs: fr, fights: sim.life.L.nFights, snowballs: 0 };
});
console.log('rasten och lunchen med snö:', JSON.stringify(r));
check(r.friendPairs >= 2, `eleverna blir kompisar (${r.friendPairs} par)`);
check(r.fights >= 1, `det blir bråk på rasten (${r.fights})`);
await page.evaluate(() => { const g = window.__st.G.game, w = g.sim.w; g.st.toast = null; g.cam.z = 2; g.centerOn(w.ex, w.by + w.bh + 4); });
await shot('04-snorast', 300);
await shot('05-snorast-b', 900);
// en vanlig rast i korridoren: tvinga ett slagsmål för bilden
await page.evaluate(() => { const { G } = window.__st, sim = G.sim; const kids = [...sim.agents.values()].filter((a) => a.kind === 's' && !a.hide && !a.path); const a = kids[0], b = kids[1]; if (a && b) { b.x = a.x + 1; b.y = a.y; sim.life.L.fightCd = 0; sim.life.fight(a, b); } for (let i = 0; i < 25; i++) sim.update(0.05); G.game.cam.z = 3; G.game.centerOn(a.x, a.y); });
await shot('06-slagsmal', 400);
// elevkortet med kompisar
await page.evaluate(() => { const { G } = window.__st, sim = G.sim; const a = [...sim.agents.values()].find((x) => x.kind === 's' && x.ref.friends?.length); if (a) { G.game.st.sel = { kind: 'agent', id: a.id }; G.game.centerOn(a.x, a.y); } });
await shot('07-elevkort', 300);
// tre hela dagar: inga fel, händelser och önskemål kommer av sig själva
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S; sim.speed = 3; G.game.st.sel = null; let cards = 0, wishes = 0;
  for (let d = 0; d < 3; d++) {
    for (let i = 0; i < 4000 && S.phase === 'day'; i++) { sim.update(0.05); if (sim.events.card) { cards++; sim.events.choose(Math.floor(Math.random() * sim.events.card.opts.length)); } }
    if (S.wish) wishes++;
    for (let i = 0; i < 40; i++) sim.update(0.05);
    G.game.st.report = null;
  }
  return { cards, wishes, day: S.day, cash: Math.round(S.cash), happy: Math.round(S.students.reduce((s, x) => s + x.happy, 0) / S.students.length), know: Math.round(S.students.reduce((s, x) => s + x.know, 0) / S.students.length) };
});
console.log('tre dagar:', JSON.stringify(r));
check(r.cards >= 1, `händelsekort kommer av sig själva (${r.cards} på tre dagar)`);
console.log(errors.length ? 'KONSOLFEL:\n' + errors.join('\n') : 'inga konsolfel');
console.log(fail.length ? `\n${fail.length} KONTROLLER FALLERADE` : '\nalla kontroller ok');
await browser.close(); srv.close();
process.exit(fail.length || errors.length ? 1 : 0);
