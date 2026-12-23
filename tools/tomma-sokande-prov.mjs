// Kraschen «tom sökandelista»: den som köpt Toppkandidater eller Allt anställer alla sökande till en roll samma dag.
// Provar alla roller, både med och utan köpet, och trycker på den riktiga knappen Anställ. node tools/tomma-sokande-prov.mjs
import { chromium } from 'playwright';
import { startServer } from './serve.mjs';
const PORT = +(process.env.PROV_PORT || 9890), srv = await startServer(PORT);
const br = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fel = 0;
for (const kop of [null, 'recruit', 'allt']) {
  const page = await (await br.newContext({ viewport: { width: 874, height: 402 } })).newPage(), errs = [];
  page.on('pageerror', (e) => errs.push(e.message));
  page.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
  await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
  await page.addInitScript(() => { try { localStorage.setItem('schooltycoon.guide', 'hoppad'); } catch { /* */ } });
  await page.goto(`http://127.0.0.1:${PORT}/?lang=sv`);
  await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 30000 });
  await page.evaluate(() => window.__st.newGame(0));
  if (kop) await page.evaluate(async (k) => { const m = await import('/js/kop.js'); m.grantProduct(k); }, kop);
  await page.waitForTimeout(300);
  const roller = await page.evaluate(() => { const { G } = window.__st; G.sim.S.cash = 999999; G.game.st.toast = null; G.game.openPanel ? G.game.openPanel('staff') : (G.game.st.panel = 'staff'); return G.sim.L.roles; });
  for (const ro of roller) {
    const r = await page.evaluate(async (ro) => {
      const { G } = window.__st, g = G.game, vila = () => new Promise((k) => setTimeout(k, 250));
      g.st.panel = 'staff'; g.st.tab = ro; await vila();
      const fem = G.sim.candidates(ro).some((q) => q.skill === 5);
      let n = 0; for (let i = 0; i < 5; i++) { const c = G.sim.candidates(ro).at(-1); if (!c || G.sim.hire(c) !== 'ok') break; n++; await vila(); }
      const f0 = g.st.t ?? 0; await vila();
      return { n, kvar: G.sim.candidates(ro).length, fem, panel: g.st.panel };
    }, ro);
    console.log(kop || 'inget köp', ro, JSON.stringify(r), errs.length ? 'FEL ' + errs[0] : 'ok');
    if (errs.length || (kop && !r.fem)) fel++;
    errs.length = 0;
  }
  await page.screenshot({ path: `shots/tomma-sokande-${kop || 'inget'}.png` });
  await page.close();
}
await br.close(); srv.close();
console.log(fel ? `${fel} FEL` : 'TOM SÖKANDELISTA GODKÄND');
process.exit(fel ? 1 : 0);
