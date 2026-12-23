// Speltest i Chromium (Playwright): startskärm → ny skola → bygg klassrum, toaletter, skolsköterskan → anställ →
// kör dagar i hög fart → betygsrapport. Skärmbilder i shots/. Fångar konsolfel. Statistikanropen fångas och släpps
// aldrig igenom. Kör: node tools/prov.mjs [--snabb]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';

const PORT = +(process.env.PROV_PORT || 8975);
const srv = await startServer(PORT);
fs.mkdirSync('shots', { recursive: true });
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const ctx = await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 3, hasTouch: false });
const page = await ctx.newPage();
// stats8 tystnar under automatiska tester (navigator.webdriver) – dölj flaggan; anropen fångas nedan och når aldrig servern
await page.addInitScript(() => Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }));
const errors = [], stats = [];
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e.stack || e)));
await page.route('https://stats.8bitcat.io/**', (r) => { stats.push(r.request().postData()); r.fulfill({ status: 204, body: '' }); });
await page.goto(`http://127.0.0.1:${PORT}/?stats8=1&lang=sv`);
await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
await page.waitForTimeout(1500);
await page.screenshot({ path: 'shots/01-start.png' });

// ny skola
await page.evaluate(() => window.__st.newGame(0));
await page.waitForTimeout(600);
await page.screenshot({ path: 'shots/02-ny-skola.png' });

// bygg via motorn (samma vägar som knapparna)
const res = await page.evaluate(async () => {
  const { G } = window.__st;
  const g = G.game, sim = G.sim, w = sim.w;
  const out = {};
  const W = await import('/js/world.js');
  const build = (type, x, y, ww, hh) => { const chk = W.canPlaceRoom(w, type, x, y, ww, hh); if (!chk.ok) return chk.why; sim.S.cash -= chk.cost; W.buildRoom(w, type, x, y, ww, hh); sim.afterBuild(); return 'ok'; };
  out.class1 = build('class', w.bx + 1, w.by, 7, 6);
  out.class2 = build('class', w.bx + 9, w.by, 6, 5);
  out.toilet = build('toilet', w.bx + 1, w.by + 8, 4, 4);
  out.nurse = build('nurse', w.bx + 16, w.by, 4, 5);
  out.staff = build('staff', w.bx + 17, w.by + 9, 4, 4);
  const hire = (role) => { const cs = sim.candidates(role); const c = cs[cs.length - 1]; return sim.hire(c); };
  out.h1 = hire('teacher'); out.h2 = hire('teacher'); out.h3 = hire('nurse'); out.h4 = hire('janitor');
  out.students = sim.S.students.length; out.cash = sim.S.cash;
  return out;
});
console.log('bygge:', JSON.stringify(res));
await page.waitForTimeout(2500);
await page.screenshot({ path: 'shots/03-byggt.png' });
// klicka på knapparna i HUD:en (riktiga klick): Bygg-rutan
const S = await page.evaluate(() => ({ W: window.__st.G.game ? 1 : 0 }));
void S;
await page.evaluate(() => window.__st.G.game.openPanel('build'));
await page.waitForTimeout(300);
await page.screenshot({ path: 'shots/04-bygg-ruta.png' });
await page.evaluate(() => window.__st.G.game.openPanel('staff', 'teacher'));
await page.waitForTimeout(300);
await page.screenshot({ path: 'shots/05-personal.png' });
await page.evaluate(() => { window.__st.G.game.st.panel = null; });

// kör tiden fort: 3 dagar
const days = process.argv.includes('--snabb') ? 2 : 9;
for (let d = 0; d < days; d++) {
  await page.evaluate(() => { const sim = window.__st.G.sim; sim.speed = 3; for (let i = 0; i < 1500 && sim.S.phase === 'day'; i++) sim.update(0.05); for (let i = 0; i < 40; i++) sim.update(0.05); });
  if (d === 0) { await page.evaluate(() => { const sim = window.__st.G.sim; for (let i = 0; i < 130; i++) sim.update(0.05); sim.speed = 1; }); await page.waitForTimeout(800); await page.screenshot({ path: 'shots/06-dag2-lektion.png' }); }
}
const st = await page.evaluate(() => { const S = window.__st.G.sim.S; return { day: S.day, term: S.term, cash: S.cash, rep: S.rep, students: S.students.length, aBest: S.stats.aBest, cured: S.stats.cured, terms: S.stats.terms, stars: S.stars, know: S.students.map((s) => Math.round(s.know)).slice(0, 12), report: !!window.__st.G.game.st.report }; });
console.log('läge:', JSON.stringify(st));
await page.waitForTimeout(500);
await page.screenshot({ path: 'shots/07-efter.png' });
await page.evaluate(() => { window.__st.G.game.st.report = null; window.__st.G.game.openPanel('students'); });
await page.waitForTimeout(300);
await page.screenshot({ path: 'shots/08-elever.png' });
await page.evaluate(() => { window.__st.G.game.st.panel = null; window.__st.G.goto('map'); });
await page.waitForTimeout(300);
await page.screenshot({ path: 'shots/09-kartan.png' });
await page.evaluate(() => window.__st.G.menus.show('gift'));
await page.waitForTimeout(300);
await page.screenshot({ path: 'shots/10-gava.png' });
await page.evaluate(() => window.__st.G.menus.show('shop'));
await page.waitForTimeout(300);
await page.screenshot({ path: 'shots/11-butik.png' });
await page.evaluate(() => window.__st.G.menus.show('more'));
await page.waitForTimeout(500);
await page.screenshot({ path: 'shots/12-fler.png' });
await page.evaluate(() => document.dispatchEvent(new Event('visibilitychange')));
await page.waitForTimeout(500);
console.log('statistik:', stats.length, stats.slice(0, 3).join(' | ').slice(0, 400));
console.log(errors.length ? 'FEL:\n' + errors.join('\n') : 'inga konsolfel');
await browser.close();
srv.close();
