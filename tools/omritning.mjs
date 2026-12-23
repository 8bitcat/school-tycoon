// Före- och efterbilder till omritningen (OMRITNING.md): node tools/omritning.mjs <fore|efter> [scen,scen …]
// Bilderna hamnar i tools/out/omritning/<scen>-<fore|efter>.png. 844×390 i 3x (spelet är liggande), grafikkortet, fast slump.
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';
const LAGE = process.argv[2] || 'efter', BARA = process.argv[3]?.split(',');
const OUT = 'tools/out/omritning'; fs.mkdirSync(OUT, { recursive: true });
const PORT = +(process.env.PORT0 || 8961);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const fel = [];
async function sida(q = '') {
  const ctx = await browser.newContext({ viewport: { width: 844, height: 390 }, deviceScaleFactor: 3 });
  const page = await ctx.newPage();
  page.on('console', (m) => { if (m.type() === 'error' && !/Failed to load/.test(m.text())) fel.push(m.text()); });
  page.on('response', (r) => { if (r.status() === 404) fel.push('404 ' + r.url()); });
  page.on('pageerror', (e) => fel.push(String(e.stack || e)));
  await page.route('https://**', (r) => r.abort());
  await page.addInitScript(() => {
    let s = 12345; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
    try { localStorage.setItem('schooltycoon.guide', 'hoppad'); } catch { /* */ }
  });
  await page.goto(`http://127.0.0.1:${PORT}/?lang=sv&testkop=1&${q || 'jul=0&vinter=0'}`);
  await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 30000 });
  await page.waitForTimeout(500);
  page.ta = async (n, ms = 350) => { await page.waitForTimeout(ms); await page.screenshot({ path: `${OUT}/${n}-${LAGE}.png` }); console.log(n); };
  return page;
}
// rum: [typ, dx, dy, w, h]; saker: [nyckel, dx, dy]
async function skola(page, level, rum, saker, min, roller) {
  const r = await page.evaluate(async ({ level, rum, saker, min, roller }) => {
    const { G } = window.__st; G.levelOpen = () => true; G.persist = () => {};
    window.__st.newGame(level);
    await new Promise((f) => setTimeout(f, 300));
    const sim = G.sim, w = sim.w, S = sim.S, W = await import('/js/world.js'); S.cash = 999999; if (G.game.st.intro) G.game.st.intro = null;
    const ut = [];
    for (const [t, x, y, ww, hh] of rum) { const c = W.canPlaceRoom(w, t, w.bx + x, w.by + y, ww, hh); if (!c.ok) { ut.push(t + ': ' + c.why); continue; } W.buildRoom(w, t, w.bx + x, w.by + y, ww, hh); }
    for (const [k, x, y] of saker || []) { try { W.placeDecor(w, k, w.bx + x, w.by + y); } catch (e) { ut.push(k + ': ' + e.message); } }
    sim.afterBuild();
    for (const ro of roller) { try { const cs = sim.candidates(ro); sim.hire(cs[cs.length - 1]); } catch (e) { ut.push(ro + ': ' + e.message); } }
    S.rep = 70; sim.afterBuild();
    sim.agents.clear(); S.min = 7 * 60 + 40; S.evAt = 0; sim.paused = false; sim.speed = 1; sim.street.B.done.am = -1; sim.street.B.phase = 'gone';
    for (let i = 0; i < 6000 && S.min < min; i++) { if (sim.events.card) sim.events.choose(0); sim.update(0.05); }
    if (S.students[1] && !S.students[1].cond) { sim.giveCondition(S.students[1], 'sniffles'); S.students[1].cond.diag = true; }
    G.game.st.toast = null; G.game.st.report = null; G.game.st.star = null; G.game.st.panel = null; S.cash = 18450; sim.paused = true;
    return ut;
  }, { level, rum, saker, min, roller });
  if (r.length) console.log(level, r.join(' | '));
}
const kam = (page, z, x, y) => page.evaluate(([z, x, y]) => { const g = window.__st.G.game, w = window.__st.G.sim.w; g.cam.z = z; g.centerOn(w.bx + x, w.by + y); }, [z, x, y]);
const RUM2 = [['class', 1, 0, 7, 6], ['class', 9, 0, 7, 6], ['nurse', 17, 0, 4, 5], ['counsel', 22, 0, 4, 4], ['principal', 26, 0, 4, 4], ['toilet', 1, 9, 4, 4], ['lab', 6, 10, 6, 5], ['psych', 22, 7, 4, 4], ['staff', 26, 12, 4, 4], ['class', 14, 10, 7, 6]];
const SAK2 = [['plant', 8, 7], ['bench', 13, 8], ['locker_red', 17, 7], ['locker_blue', 18, 7], ['locker_green', 19, 7], ['vending', 21, 12], ['plant', 13, 13], ['trash_bin', 20, 8], ['water_fountain', 9, 7], ['trophy_case', 11, 7]];
const ROLL2 = ['teacher', 'teacher', 'teacher', 'nurse', 'counselor', 'principal', 'psychologist', 'researcher', 'janitor'];
const DEL = {
  async start() { const p = await sida(); await p.ta('start', 1200); await p.evaluate(() => { const G = window.__st.G; G.levelOpen = () => true; G.goto('map'); }); await p.ta('karta'); await p.evaluate(() => { window.__st.G.scene.world = 'on'; }); await p.ta('karta-on'); await p.context().close(); },
  async skolan() {
    const p = await sida(); await skola(p, 2, RUM2, SAK2, 9 * 60 - 10, ROLL2);
    await kam(p, 1, 15, 6.5); await p.ta('skolan');
    await kam(p, 2, 8, 3.2); await p.ta('klassrum');
    await kam(p, 2, 23.5, 3.2); await p.ta('elevhalsan');
    await kam(p, 2, 8, 12); await p.ta('labbet');
    await kam(p, 2, 24, 11.5); await p.ta('personalrum');
    const pan = async (n, a, b) => { await p.evaluate(([a, b]) => window.__st.G.game.openPanel(a, b), [a, b]); await p.ta(n); };
    await kam(p, 1, 15, 6.5);
    await pan('bygg', 'build'); await pan('anstall', 'staff', 'teacher'); await pan('elever', 'students'); await pan('inred', 'decor'); await pan('mal', 'goals'); await pan('forska', 'research');
    await p.evaluate(() => { const g = window.__st.G.game; g.st.panel = null; g.startBuild('library'); }); await p.ta('byggruta');
    await p.evaluate(() => { const g = window.__st.G.game; g.st.mode = null; g.st.ghost = null; window.__st.G.menus.show('shop'); }); await p.ta('butik');
    await p.evaluate(() => window.__st.G.menus.show('gift')); await p.ta('gava');
    await p.context().close();
  },
  async ute() {
    const p = await sida(); await skola(p, 0, [['class', 1, 0, 7, 6], ['class', 9, 0, 6, 5], ['toilet', 1, 8, 4, 4], ['nurse', 16, 0, 4, 5], ['staff', 17, 9, 4, 4]], [['plant', 8, 7]], 8 * 60 + 2, ['teacher', 'teacher', 'nurse', 'janitor']);
    await p.evaluate(async () => { const { G } = window.__st, W = await import('/js/world.js'), w = G.sim.w; for (const [k, dx, dy] of [['climber', -9, 1], ['swings', 4, 1], ['sandbox', -5, 1], ['basket', 8, 1], ['hopscotch', -12, 1]]) { try { W.placeYard(w, k, w.ex + dx, w.by + w.bh + dy); } catch { /* */ } } });
    await p.evaluate(() => { const { G } = window.__st, w = G.sim.w; G.game.cam.z = 1.5; G.game.centerOn(w.ex + 3, w.street - 1); }); await p.ta('gatan');
    await p.evaluate(() => { const { G } = window.__st, w = G.sim.w, sim = G.sim, S = sim.S; sim.paused = false; for (let i = 0; i < 6000 && S.min < 9 * 60 + 40; i++) { if (sim.events.card) sim.events.choose(0); sim.update(0.05); if (sim.periodNow().kind === 'rast' || sim.periodNow().kind === 'break') { if ((window._n = (window._n || 0) + 1) > 60) break; } } sim.paused = true; G.game.cam.z = 1.5; G.game.centerOn(w.ex, w.by + w.bh + 3); }); await p.ta('skolgarden');
    await p.context().close();
  },
  async aldre() {
    const p = await sida(); const R = ['teacher', 'teacher', 'janitor'];
    await skola(p, 3, [['class', 1, 0, 7, 6], ['cafe', 9, 0, 8, 6], ['library', 18, 0, 6, 5]], [], 9 * 60 - 10, R); await kam(p, 1.5, 12, 4); await p.ta('gymnasiet');
    await skola(p, 4, [['class', 1, 0, 10, 8], ['library', 13, 0, 6, 5], ['cafe', 20, 0, 8, 6]], [], 9 * 60 - 10, R); await kam(p, 1.5, 8, 4.5); await p.ta('universitetet');
    await p.context().close();
  },
  async oar() {
    const p = await sida(); const R = ['teacher', 'teacher', 'janitor'];
    await skola(p, 5, [['class', 1, 0, 7, 6], ['music', 9, 0, 7, 6], ['art', 17, 0, 7, 6]], [['jukebox', 10, 8], ['aquarium', 13, 8]], 9 * 60 + 18, R); await kam(p, 1.5, 14, 4.5); await p.ta('fargklick');
    await skola(p, 6, [['class', 1, 0, 10, 8], ['observatory', 13, 0, 8, 6]], [['astronaut_statue', 14, 8], ['rocket_model', 16, 8]], 9 * 60 + 18, R); await kam(p, 1.5, 14, 4.5); await p.ta('observatoriet');
    await skola(p, 7, [['class', 1, 0, 7, 6], ['gymhall', 9, 0, 8, 6], ['pool', 18, 0, 8, 6]], [], 9 * 60 + 18, R); await kam(p, 1.5, 16, 4.5); await p.ta('idrott');
    await p.context().close();
  },
  async vinter() {
    for (const [n, q] of [['jul', 'jul=1&vinter=0'], ['vintersport', 'jul=0&vinter=1']]) {
      const p = await sida(q); await skola(p, 0, [['class', 1, 0, 7, 6], ['class', 9, 0, 6, 5], ['toilet', 1, 8, 4, 4]], [], 9 * 60 + 20, ['teacher', 'teacher']);
      await p.evaluate(() => { const { G } = window.__st, w = G.sim.w; G.game.cam.z = 1.5; G.game.centerOn(w.ex + 1, w.by + w.bh + 3); }); await p.ta(n); await p.context().close();
    }
  },
  async betyg() {
    const p = await sida(); await skola(p, 2, RUM2, SAK2, 9 * 60, ROLL2);
    await p.evaluate(() => { const sim = window.__st.G.sim; sim.paused = false; sim.speed = 3; const g = window.__st.G.game; for (let d = 0; d < 8 && !g.st.report; d++) for (let i = 0; i < 3000 && !g.st.report; i++) { if (sim.events.card) sim.events.choose(0); sim.update(0.05); } });
    await p.ta('ceremoni', 2500); await p.mouse.click(420, 200); await p.ta('betyg', 5000);
    await p.context().close();
  },
};
try { await Promise.all(Object.entries(DEL).filter(([k]) => !BARA || BARA.includes(k)).map(([k, f]) => f().catch((e) => fel.push(k + ': ' + (e.stack || e))))); }
finally { await browser.close(); srv.close(); }
console.log(fel.length ? 'FEL:\n' + [...new Set(fel)].slice(0, 12).join('\n') : 'inga konsolfel');
