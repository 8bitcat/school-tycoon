// Provkör «livet i skolan» (1.1): bygger en skola med alla lekredskap, kör en lektion och en rast och tar
// skärmbilder (iPhone liggande, 3×). Fångar konsolfel.  node tools/liv-prov.mjs [utmapp]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';

const OUT = process.argv[2] || 'shots/liv';
fs.mkdirSync(OUT, { recursive: true });
const PORT = +(process.env.PROV_PORT || 8979);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const ctx = await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 3 });
const page = await ctx.newPage();
const errors = [];
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e.stack || e)));
await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
// guiden (1.4.0) pausar en ny Ekbacka – de här proven gäller spelet, inte guiden (tools/guide-prov.mjs)
await page.addInitScript(() => { try { localStorage.setItem('schooltycoon.guide', 'hoppad'); } catch { /* */ } });
await page.goto(`http://127.0.0.1:${PORT}/?lang=${process.argv.includes('--en') ? 'en' : 'sv'}`);
await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
await page.waitForTimeout(2500);
await page.screenshot({ path: `${OUT}/01-start.png` });
await page.evaluate(() => window.__st.newGame(0));
await page.waitForTimeout(300);
const res = await page.evaluate(async () => {
  const { G } = window.__st; const sim = G.sim, w = sim.w, S = sim.S;
  const W = await import('/js/world.js');
  S.cash = 99999;
  const out = {};
  const build = (type, x, y, ww, hh) => { const chk = W.canPlaceRoom(w, type, x, y, ww, hh); if (!chk.ok) return chk.why; W.buildRoom(w, type, x, y, ww, hh); sim.afterBuild(); return 'ok'; };
  out.c1 = build('class', w.bx + 1, w.by, 7, 6); out.c2 = build('class', w.bx + 9, w.by, 6, 5);
  out.toilet = build('toilet', w.bx + 1, w.by + 8, 4, 4); out.nurse = build('nurse', w.bx + 16, w.by, 4, 5); out.staff = build('staff', w.bx + 17, w.by + 9, 4, 4);
  const hire = (role) => { const cs = sim.candidates(role); return sim.hire(cs[cs.length - 1]); };
  hire('teacher'); hire('teacher'); hire('nurse'); hire('janitor');
  const cy = w.by + w.bh + 5;
  for (const [k, cx] of [['football', w.ex + 6], ['king', w.ex - 6], ['hopscotch', w.ex - 3], ['jumprope', w.ex + 3], ['swings', w.ex - 10], ['sandbox', w.ex + 13], ['basket', w.ex - 14], ['climber', w.ex + 16]]) {
    const p = W.findYardSpot(w, k, cx, cy); out[k] = p ? (W.placeYard(w, k, p[0], p[1]) ? 'ok' : 'nej') : 'plats saknas';
  }
  sim.afterBuild();
  out.students = S.students.length;
  return out;
});
console.log('bygge:', JSON.stringify(res));
// en lektion: in i klassrummet
const step = (sec, speed = 1) => page.evaluate(([s, sp]) => { const sim = window.__st.G.sim; sim.speed = sp; for (let i = 0; i < s * 20; i++) sim.update(0.05); }, [sec, speed]);
await page.evaluate(() => { const sim = window.__st.G.sim; sim.S.min = 8 * 60 + 5; sim.resume(); });
await step(1.5, 3);
// några stökiga och sjuka elever
await page.evaluate(() => { const S = window.__st.G.sim.S; S.students.slice(0, 3).forEach((s) => { s.happy = 20; }); window.__st.G.sim.giveCondition(S.students[4], 'sniffles'); window.__st.G.sim.giveCondition(S.students[6], 'sugar'); });
await step(4, 1);
await page.evaluate(() => { const g = window.__st.G.game, w = g.sim.w; g.st.toast = null; g.cam.z = 2; g.centerOn(w.bx + 6, w.by + 3); });
await page.waitForTimeout(2600);
await page.screenshot({ path: `${OUT}/02-lektion.png` });
await page.waitForTimeout(1700);
await page.screenshot({ path: `${OUT}/03-lektion-b.png` });
// rasten
await page.evaluate(() => { const sim = window.__st.G.sim; sim.S.min = 11 * 60 + 39; });
await step(0.5, 1); await step(4, 1); await page.evaluate(() => { const S = window.__st.G.sim.S; S.students.forEach((s) => { s.happy = 25; }); window.__st.G.sim.life.L.fightCd = 0; }); await step(1, 1);
const info = await page.evaluate(() => { const sim = window.__st.G.sim; const a = [...sim.agents.values()]; return { min: Math.round(sim.S.min), play: a.filter((x) => x.goal === 'play').length, out: a.filter((x) => x.goal === 'out').length, duty: a.filter((x) => x.goal === 'duty').length, fight: a.filter((x) => x.goal === 'fight').length }; });
console.log('rast:', JSON.stringify(info));
await page.evaluate(() => { const g = window.__st.G.game, w = g.sim.w; g.cam.z = 2; g.centerOn(w.ex, w.by + w.bh + 6); });
await page.waitForTimeout(1200);
await page.screenshot({ path: `${OUT}/04-rast.png` });
await page.evaluate(() => { const g = window.__st.G.game; g.cam.z = 1; g.centerOn(g.sim.w.ex, g.sim.w.by + g.sim.w.bh + 2); });
await page.waitForTimeout(1500);
await page.screenshot({ path: `${OUT}/05-rast-oversikt.png` });
// bygg-rutan och byggläget för skolgården
await page.evaluate(() => { const g = window.__st.G.game; g.openPanel('build'); });
await page.waitForTimeout(300);
await page.evaluate(() => { const s = [...document.querySelectorAll('canvas')][0]; void s; });
await page.screenshot({ path: `${OUT}/06-bygg.png` });
await page.evaluate(() => { const g = window.__st.G.game; g.st.panel = null; g.startYard('football'); });
await page.waitForTimeout(500);
await page.screenshot({ path: `${OUT}/07-bygg-gard.png` });
// hela dagar i hög fart: inga fel, och skolan fungerar som förut
await page.evaluate(() => { const g = window.__st.G.game; g.st.mode = null; g.st.ghost = null; });
const days = await page.evaluate(() => {
  const sim = window.__st.G.sim; sim.speed = 3; const out = [];
  for (let d = 0; d < 4; d++) { for (let i = 0; i < 2500 && sim.S.phase === 'day'; i++) { if (sim.events.card) sim.events.choose(0); sim.update(0.05); } for (let i = 0; i < 40; i++) sim.update(0.05); out.push({ day: sim.S.day, cash: Math.round(sim.S.cash), happy: Math.round(sim.S.students.reduce((s, x) => s + x.happy, 0) / sim.S.students.length), know: Math.round(sim.S.students.reduce((s, x) => s + x.know, 0) / sim.S.students.length) }); }
  return out;
});
console.log('dagar:', JSON.stringify(days));
console.log(errors.length ? 'FEL:\n' + errors.join('\n') : 'inga konsolfel');
await browser.close();
srv.close();
