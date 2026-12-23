// Provkör gatan (1.2): skolbussen på morgonen och eftermiddagen, cyklisterna, de som går, och att alla hinner in.
// node tools/gata-prov.mjs [utmapp]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';
const OUT = process.argv[2] || 'shots/gata';
fs.mkdirSync(OUT, { recursive: true });
const PORT = +(process.env.PROV_PORT || 8991);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 3 })).newPage();
const errors = [];
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e.stack || e)));
await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
// guiden (1.4.0) pausar en ny Ekbacka – de här proven gäller spelet, inte guiden (tools/guide-prov.mjs)
await page.addInitScript(() => { try { localStorage.setItem('schooltycoon.guide', 'hoppad'); } catch { /* */ } });
await page.goto(`http://127.0.0.1:${PORT}/?lang=sv`);
await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
await page.waitForTimeout(800);
const shot = async (n, ms = 300) => { await page.waitForTimeout(ms); await page.screenshot({ path: `${OUT}/${n}.png` }); };
const fail = []; const check = (ok, m) => { if (!ok) fail.push(m); console.log((ok ? 'OK  ' : 'FEL ') + m); };
await page.evaluate(() => window.__st.newGame(0));
await page.waitForTimeout(300);
let r = await page.evaluate(async () => {
  const { G } = window.__st, sim = G.sim, w = sim.w, S = sim.S; S.cash = 99999;
  const W = await import('/js/world.js');
  W.buildRoom(w, 'class', w.bx + 1, w.by, 7, 6); W.buildRoom(w, 'class', w.bx + 9, w.by, 6, 5); sim.afterBuild();
  const hire = (role) => { const cs = sim.candidates(role); return sim.hire(cs[cs.length - 1]); };
  hire('teacher'); hire('teacher'); S.rep = 70; sim.afterBuild();
  sim.agents.clear(); S.min = 7 * 60 + 40; S.evAt = 0; sim.paused = false; sim.speed = 1; sim.street.B.done.am = -1; sim.street.B.phase = 'gone';
  const { rideOf } = await import('/js/street.js');
  const n = { bus: 0, bike: 0, walk: 0 }; for (const st of S.students) n[rideOf(st)]++;
  return { students: S.students.length, rides: n, W: w.W, H: w.H, street: w.street };
});
console.log('skolan:', JSON.stringify(r));
check(r.rides.bus > 0 && r.rides.bike > 0 && r.rides.walk > 0, 'eleverna åker buss, cyklar och går');
// morgonen: kör fram till bussen står vid hållplatsen
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S, B = sim.street.B;
  const seen = new Set(); let maxLoad = 0, bikes = 0;
  for (let i = 0; i < 400 && !(B.phase === 'stop' && B.load.length < B.load.length + 1 && B.wait > 1); i++) { sim.update(0.05); seen.add(B.phase); maxLoad = Math.max(maxLoad, B.load.length); for (const x of sim.agents.values()) if (x.bike && x.path && Math.round(x.y) === sim.street.Y) bikes++; }
  G.game.cam.z = 3; G.game.centerOn(sim.street.stopX - 2, sim.street.Y + 1.5);
  return { phases: [...seen], phase: B.phase, load: B.load.length, maxLoad, bikes, min: Math.round(S.min) };
});
console.log('bussen kommer:', JSON.stringify(r));
check(r.phases.includes('in') && r.phase === 'stop', 'morgonbussen kör in och stannar vid hållplatsen');
check(r.bikes > 0, 'cyklister cyklar längs trottoaren');
await shot('01-bussen-stannar');
r = await page.evaluate(() => { const { G } = window.__st, sim = G.sim; for (let i = 0; i < 6; i++) sim.update(0.05); return 0; });
await shot('02-barnen-kliver-av');
// cyklister på trottoaren
await page.evaluate(() => { const { G } = window.__st, sim = G.sim; for (let i = 0; i < 300 && sim.S.min < 8 * 60 && ![...sim.agents.values()].some((x) => x.bike && x.path); i++) sim.update(0.05); const a = [...sim.agents.values()].find((x) => x.bike && x.path); if (a) G.game.centerOn(a.x, a.y - 1.5); window.__biker = !!a; window.__bk = [...sim.agents.values()].filter((x) => x.kind === 's').map((x) => [x.id, x.bike || '-', x.goal, +x.x.toFixed(1), +x.y.toFixed(1)]).slice(0, 17); window.__bmin = sim.S.min; });
await shot('03-cyklist');
console.log(JSON.stringify(await page.evaluate(() => [window.__bmin, window.__bk])));

// en cyklist mitt i farten (tvingad, för bilden)
await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, st = sim.street;
  const a = [...sim.agents.values()].find((x) => x.kind === 's');
  window.__bkSave = { id: a.id, x: a.x, y: a.y };
  a.x = st.stopX - 8; a.y = st.Y; a.bike = 'blue'; a.face = 'right'; a.path = [[st.stopX - 2, st.Y]]; a.walk = 0.3; a.goal = 'park';
  G.game.centerOn(st.stopX - 6, st.Y - 1);
});
await shot('03b-cyklist-i-farten', 100);
// resten av morgonen: alla ska hinna in
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S, B = sim.street.B;
  let unloaded = 0;
  for (let i = 0; i < 2000 && S.min < 8 * 60 + 14; i++) { sim.update(0.05); }
  for (const st of S.students) if (st.bus === S.day) unloaded++;
  const ks = [...sim.agents.values()].filter((a) => a.kind === 's');
  return { min: Math.round(S.min), unloaded, inne: ks.filter((a) => a.goal === 'desk' && !a.path).length, totalt: ks.length, bus: B.phase, parked: ks.filter((a) => sim.street && !a.bike && a.ref && a.goal).length };
});
console.log('lektionen börjar:', JSON.stringify(r));
check(r.unloaded > 0, `barnen kliver av bussen (${r.unloaded})`);
check(r.bus === 'gone' || r.bus === 'out', 'bussen kör iväg');
check(r.inne >= r.totalt - 3, `nästan alla sitter i bänken 8:14 (${r.inne} av ${r.totalt})`);
// eftermiddagen: bussen hämtar
console.log('före eftermiddagen:', JSON.stringify(await page.evaluate(() => { const { G } = window.__st, sim = G.sim, S = sim.S; const f = { min: S.min, paused: sim.paused, card: sim.events.card?.id, menu: G.menus.open, phase: S.phase }; if (sim.events.card) sim.events.choose(0); S.min = 14 * 60 + 58; S.evAt = 0; sim.paused = false; return f; })));
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S, B = sim.street.B;
  let maxStop = 0, maxAboard = 0, waitShot = false;
  for (let i = 0; i < 3000 && !(B.phase === 'stop' && B.trip === 'pm' && B.aboard.length >= 2); i++) {
    sim.update(0.05);
    maxStop = Math.max(maxStop, [...sim.agents.values()].filter((a) => a.goal === 'busstop').length);
  }
  G.game.centerOn(sim.street.stopX - 2, sim.street.Y + 1.5);
  return { phase: B.phase, trip: B.trip, aboard: B.aboard.length, maxStop, min: Math.round(S.min) };
});
console.log('hemfärden:', JSON.stringify(r));
check(r.maxStop > 0, `bussbarnen väntar vid hållplatsen (${r.maxStop})`);
check(r.trip === 'pm' && r.aboard >= 2, `eftermiddagsbussen hämtar barnen (${r.aboard} ombord)`);
await shot('04-hem-med-bussen');
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S, B = sim.street.B;
  let bikeHome = 0;
  for (let i = 0; i < 4000 && S.phase === 'day'; i++) { sim.update(0.05); for (const a of sim.agents.values()) if (a.bike && a.goal === 'home') bikeHome++; }
  return { phase: S.phase, bus: B.phase, left: [...sim.agents.values()].length, bikeHome, min: Math.round(S.min) };
});
console.log('kvällen:', JSON.stringify(r));
check(r.bikeHome > 0, 'cyklisterna cyklar hem');
check(r.phase !== 'day' || r.left === 0, 'alla kommer hem och dagen tar slut');
console.log(errors.length ? 'KONSOLFEL:\n' + errors.slice(0, 5).join('\n') : 'inga konsolfel');
console.log(fail.length ? `\n${fail.length} KONTROLLER FALLERADE` : '\nalla kontroller ok');
await browser.close(); srv.close();
process.exit(fail.length || errors.length ? 1 : 0);
