// Skärmbilder till App Store ur riktigt spel (aldrig startskärmen, APPLE-FEL B 2.3.3), liggande, utan rubriker:
// exakt så som spelet ser ut på enheten. En utbyggd Norrbergs skola (labbet finns) byggs via motorn, tiden körs fram
// och bilderna tas mitt i en lektion, i byggläget, i personalrutan, i elevrutan och på betygsskärmen.
//   node tools/storebilder.mjs [en|sv] [iphone69|iphone65|ipad]
//   → app/store/skarmbilder/<en|sv>/iphone69-N.png (2868×1320), iphone65-N.png (2688×1242), ipad-N.png (2752×2064)
// Laddas upp med: node app/tools/asc-app.mjs bilder [--om]
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { startServer } from './serve.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const PORT = +(process.env.PP_PORT || 8984);
const URL = `http://127.0.0.1:${PORT}/index.html?testkop=1&jul=0&vinter=0`;   // utan jul- och vinterpynt: bilderna ligger uppe hela året
const SPRAK = process.argv[2] ? [process.argv[2]] : ['en', 'sv'];
const ENHET = {
  iphone69: { vp: [956, 440], dpr: 3 },    // 2868×1320 – iPhone 6,9"
  iphone65: { vp: [896, 414], dpr: 3 },    // 2688×1242 – iPhone 6,5"
  ipad: { vp: [1376, 1032], dpr: 2 },      // 2752×2064 – iPad 13"
};
const ENHETER = process.argv[3] ? [process.argv[3]] : Object.keys(ENHET);
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

// bygger skolan (samma vägar som knapparna) och kör fram till dag 3, mitt i en lektion
async function byggSkola(page) {
  return page.evaluate(async () => {
    const { G } = window.__st;
    G.persist = () => {};
    G.levelOpen = () => true;   // bara bildtagningen: Norrbergs skola utan att klara de två första
    G.playLevel(2, true);
    await new Promise((r) => setTimeout(r, 300));
    const sim = G.sim, w = sim.w, S = sim.S, W = await import('/js/world.js');
    S.cash = 99999; G.game.st.intro = null;
    // händelser och elevråd svaras direkt, annars täcker rutan bilden
    const upd = sim.update.bind(sim); sim.update = (d) => { if (sim.events.card) sim.events.choose(0); return upd(d); };
    S.rep = 70;
    const out = {};
    const bygg = (namn, type, x, y, ww, hh) => { const c = W.canPlaceRoom(w, type, w.bx + x, w.by + y, ww, hh); if (!c.ok) { out[namn] = c.why; return; } W.buildRoom(w, type, w.bx + x, w.by + y, ww, hh); sim.afterBuild(); out[namn] = 'ok'; };
    bygg('klass1', 'class', 1, 0, 7, 6);
    bygg('klass2', 'class', 9, 0, 7, 6);
    bygg('skoterska', 'nurse', 17, 0, 4, 5);
    bygg('kurator', 'counsel', 22, 0, 4, 4);
    bygg('rektor', 'principal', 26, 0, 4, 4);
    bygg('toa', 'toilet', 1, 9, 4, 4);
    bygg('labb', 'lab', 6, 10, 6, 5);
    bygg('psykolog', 'psych', 22, 7, 4, 4);
    bygg('personal', 'staff', 26, 12, 4, 4);
    bygg('klass3', 'class', 14, 10, 7, 6);
    const anst = (role, n = 1) => { for (let i = 0; i < n; i++) { const cs = sim.candidates(role); const c = cs.reduce((a, b) => (b.skill > a.skill ? b : a), cs[0]); sim.hire(c); } };
    anst('teacher', 3); anst('nurse'); anst('counselor'); anst('principal'); anst('psychologist'); anst('researcher'); anst('janitor');
    // lite inredning i korridoren
    for (const [k, x, y] of [['plant', 8, 7], ['bench', 13, 8], ['locker_red', 17, 7], ['locker_blue', 18, 7], ['locker_green', 19, 7], ['water_fountain', 9, 7], ['trophy_case', 11, 7], ['vending', 21, 12], ['plant', 13, 13], ['trash_bin', 20, 8]]) {
      try { W.placeDecor ? W.placeDecor(w, k, w.bx + x, w.by + y) : W.tryPlace(w, k, w.bx + x, w.by + y); } catch { /* upptagen ruta */ }
    }
    sim.afterBuild();
    out.elever = S.students.length;
    return out;
  });
}
async function korDagar(page, n) {
  await page.evaluate((n) => {
    const sim = window.__st.G.sim; sim.speed = 3;
    for (let d = 0; d < n; d++) { for (let i = 0; i < 1600 && sim.S.phase === 'day'; i++) sim.update(0.05); for (let i = 0; i < 40; i++) sim.update(0.05); }
  }, n);
}
async function tillLektion(page) {
  // in i dagen tills andra lektionen pågår och några elever har krämpor
  await page.evaluate(() => {
    const sim = window.__st.G.sim; sim.speed = 3;
    for (let i = 0; i < 6000; i++) {
      sim.update(0.05);
      const p = sim.periodNow?.(); if (i < 200 || !p || p.kind !== 'lesson') continue;
      // de flesta eleverna sitter i bänkarna och minst en har en krämpa (bubbla eller på väg till hjälp)
      const ag = sim.S.students.map((s) => sim.agents.get('s' + s.id)).filter(Boolean);
      const vidBank = ag.filter((a) => a.goal === 'desk' && !a.path).length;
      if (vidBank >= ag.length * 0.7 && sim.S.students.some((s) => s.cond)) break;
    }
    sim.speed = 1; sim.S.cash = 18450;
    const g = window.__st.G.game; g.st.toast = null; g.st.report = null; g.st.star = null; g.st.panel = null;
  });
  await wait(900);
}

const fel = [];
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
try {
  for (const lang of SPRAK) for (const id of ENHETER) {
    const E = ENHET[id];
    const ut = path.join(ROOT, 'app', 'store', 'skarmbilder', lang);
    fs.mkdirSync(ut, { recursive: true });
    const ctx = await browser.newContext({ viewport: { width: E.vp[0], height: E.vp[1] }, deviceScaleFactor: E.dpr, isMobile: true, hasTouch: true, locale: lang === 'en' ? 'en-US' : 'sv-SE' });
    const page = await ctx.newPage();
    page.on('console', (m) => { if (m.type() === 'error' && !/manifest|404/.test(m.text())) fel.push(`[${lang}/${id}] ${m.text()}`); });
    page.on('pageerror', (e) => fel.push(`[${lang}/${id}] ${e.message}`));
    // stats8 får inte skicka något från bildtagningen
    await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
    await page.addInitScript((l) => { try { localStorage.clear(); localStorage.setItem('schooltycoon.guide', 'hoppad'); localStorage.setItem('schooltycoon.lang', l); } catch { /* */ } }, lang);
    await page.goto(URL);
    await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 20000 });
    const b = await byggSkola(page);
    if (lang === SPRAK[0] && id === ENHETER[0]) console.log('skolan:', JSON.stringify(b));
    await korDagar(page, 2);
    await tillLektion(page);
    const ta = async (n, namn) => { await page.screenshot({ path: path.join(ut, `${id}-${n}.png`) }); console.log(`${lang}/${id}-${n} (${namn})`); };
    // 1: hela skolan i full gång
    await page.evaluate(() => { const g = window.__st.G.game, w = window.__st.G.sim.w; g.cam.z = 1; g.centerOn(w.bx + w.bw / 2 - 0.5, w.by + w.bh / 2 - 1.6); });
    await wait(400); await ta(1, 'skolan');
    // 2: inzoomat på klassrummet och skolsköterskan
    await page.evaluate(() => { const g = window.__st.G.game, w = window.__st.G.sim.w; g.cam.z = 2; g.centerOn(w.bx + 13, w.by + 3.5); });
    await wait(500); await ta(2, 'nära');
    // 4: personal – anställ lärare
    await page.evaluate(() => window.__st.G.game.openPanel('staff', 'teacher'));
    await wait(400); await ta(5, 'personal');
    // 5: byggläget – ett bibliotek dras ut
    await page.evaluate(() => { const g = window.__st.G.game; const w = window.__st.G.sim.w; g.st.panel = null; g.cam.z = 1; g.centerOn(w.bx + w.bw / 2 - 0.5, w.by + w.bh / 2 - 1.6); g.startBuild('library'); });
    await wait(400); await ta(6, 'bygga');
    // 6: betygsskärmen efter terminen (sist i tid, nummer 3 i butiken)
    await page.evaluate(() => { const g = window.__st.G.game; g.st.mode = null; g.st.ghost = null; });
    // elever och betygsprognos en bit in i terminen (dag 6)
    await korDagar(page, 3);
    await tillLektion(page);
    await page.evaluate(() => { const g = window.__st.G.game, w = window.__st.G.sim.w; g.cam.z = 1; g.centerOn(w.bx + w.bw / 2 - 0.5, w.by + w.bh / 2 - 1.6); g.openPanel('students'); });
    await wait(400); await ta(4, 'elever');
    await page.evaluate(() => { window.__st.G.game.st.panel = null; });
    // fram till terminens betyg: avslutningen i aulan visas först, sedan betygsrutan
    await page.evaluate(() => { const { G } = window.__st, sim = G.sim, g = G.game; sim.speed = 3; for (let i = 0; i < 24000 && !g.st.report; i++) sim.update(0.05); g.st.star = null; g.st.panel = null; g.st.toast = null; });
    await wait(1200); await page.mouse.click(E.vp[0] / 2, E.vp[1] / 2); await wait(4500);
    await page.evaluate(() => { const g = window.__st.G.game; g.st.star = null; g.st.toast = null; });
    await wait(300); await ta(3, 'betyg');
    await ctx.close();
  }
} finally {
  await browser.close();
  srv.close();
}
if (fel.length) { console.log('KONSOLFEL:\n' + fel.join('\n')); process.exitCode = 1; } else console.log('Inga konsolfel.');
