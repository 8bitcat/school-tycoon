// Skärmbilder till testet av produktsidan (Product Page Optimization, bonus 13), ur det riktiga spelet (inte startskärmen,
// APPLE-FEL B 2.3.3), liggande och utan rubriker – samma mått som tools/storebilder.mjs.
//   node tools/ppo-bilder.mjs [en|sv] [iphone69|iphone65|ipad]
// Nya scener i app/store/ppo/scener/<språk>/<enhet>-<scen>.png, och de två varianterna sätts ihop av dem + de vanliga
// bilderna (app/store/skarmbilder/<språk>/) i app/store/ppo/<A|B>/<språk>/<enhet>-N.png:
//   A «Kompisar och skolgård»: topplistan med kompisarna, rasten på skolgården, skolbussen, sedan skolan/betyg/elever
//   B «Universitet»: föreläsningssalen, professorn vid tavlan, gymnasiet, sedan skolan/betyg/bygga
// Laddas upp med: node app/tools/asc-ppo.mjs skapa
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { startServer } from './serve.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const PORT = +(process.env.PP_PORT || 8986);
const SPRAK = process.argv[2] ? [process.argv[2]] : ['en', 'sv'];
const ENHET = {
  iphone69: { vp: [956, 440], dpr: 3 },
  iphone65: { vp: [896, 414], dpr: 3 },
  ipad: { vp: [1376, 1032], dpr: 2 },
};
const ENHETER = process.argv[3] ? [process.argv[3]] : Object.keys(ENHET);
export const VARIANTER = {
  A: ['kompisar', 'rast', 'bussen', 'std:1', 'std:3', 'std:4'],
  B: ['sal', 'professor', 'gymnasiet', 'std:1', 'std:3', 'std:6'],
};
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

// en skola på nivå `level` med två klassrum och två lärare, morgonen 07:40 (samma upplägg som stadier-/gata-prov)
async function skola(page, level, extra = {}) {
  await page.evaluate((i) => { const G = window.__st.G; G.persist = () => {}; G.levelOpen = () => true; window.__st.newGame(i); }, level);
  await wait(400);
  return page.evaluate(async ({ gard }) => {
    const { G } = window.__st, sim = G.sim, w = sim.w, S = sim.S; S.cash = 999999; G.game.st.intro = null;
    const W = await import('/js/world.js'), D = await import('/js/data.js');
    const size = D.ROOMS.class.start;
    W.buildRoom(w, 'class', w.bx + 1, w.by, size[0] + 1, size[1] + 1);
    W.buildRoom(w, 'class', w.bx + size[0] + 3, w.by, size[0], size[1]);
    const t = D.ROOMS.toilet?.start; if (t) { const c = W.canPlaceRoom(w, 'toilet', w.bx + 1, w.by + size[1] + 3, t[0], t[1]); if (c.ok) W.buildRoom(w, 'toilet', w.bx + 1, w.by + size[1] + 3, t[0], t[1]); }
    sim.afterBuild();
    const hire = (role) => { const cs = sim.candidates(role); return sim.hire(cs[cs.length - 1]); };
    hire('teacher'); hire('teacher'); S.rep = 70; sim.afterBuild();
    const lekar = [];
    if (gard) {
      // lekplatser på gården framför skolan, närmast ingången
      const cx = w.bx + w.bw / 2, cy = w.by + w.bh + 3;
      for (const k of ['football', 'swings', 'hopscotch', 'sandbox', 'jumprope']) {
        const p = W.findYardSpot(w, k, cx, cy); if (p && W.placeYard(w, k, p[0], p[1])) lekar.push(k);
      }
      sim.afterBuild();
    }
    sim.agents.clear(); S.min = 7 * 60 + 40; S.evAt = 0; sim.paused = false; sim.speed = 1;
    if (sim.street) { sim.street.B.done.am = -1; sim.street.B.phase = 'gone'; }
    return { stage: sim.stage?.name, elever: S.students.length, lekar };
  }, { gard: !!extra.gard });
}
const stang = (page) => page.evaluate(() => { window.__st.G.sim.S.cash = 18450; const g = window.__st.G.game; g.st.toast = null; g.st.panel = null; g.st.star = null; g.st.report = null; if (window.__st.G.sim.events) window.__st.G.sim.events.card = null; });

const fel = [];
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
try {
  for (const lang of SPRAK) for (const id of ENHETER) {
    const E = ENHET[id];
    const ut = path.join(ROOT, 'app', 'store', 'ppo', 'scener', lang);
    fs.mkdirSync(ut, { recursive: true });
    const ctx = await browser.newContext({ viewport: { width: E.vp[0], height: E.vp[1] }, deviceScaleFactor: E.dpr, isMobile: true, hasTouch: true, locale: lang === 'en' ? 'en-US' : 'sv-SE' });
    const page = await ctx.newPage();
    page.on('console', (m) => { if (m.type() === 'error' && !/manifest|404|schooltycoon\.8bitcat|appar\.8bitcat|Failed to load resource/.test(m.text())) fel.push(`[${lang}/${id}] ${m.text()}`); });
    page.on('pageerror', (e) => fel.push(`[${lang}/${id}] ${e.message}`));
    await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
    await page.route('https://schooltycoon.8bitcat.io/**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: '{"ok":false}' }));
    await page.addInitScript((l) => { try { localStorage.clear(); localStorage.setItem('schooltycoon.lang', l); } catch { /* */ } }, lang);
    await page.goto(`http://127.0.0.1:${PORT}/index.html`);
    await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 20000 });
    const ta = async (namn) => { await stang(page); await wait(450); await page.screenshot({ path: path.join(ut, `${id}-${namn}.png`) }); console.log(`${lang}/${id}-${namn}`); };

    // --- lågstadiet med skolgård: bussen på morgonen och rasten 09:05 ---
    for (let forsok = 1; forsok <= 6; forsok++) {
    const r0 = await skola(page, 0, { gard: true });
    if (lang === SPRAK[0] && id === ENHETER[0]) console.log('lågstadiet:', JSON.stringify(r0));
    await page.evaluate(() => {
      const { G } = window.__st, sim = G.sim, B = sim.street.B;
      for (let i = 0; i < 500 && !(B.phase === 'stop' && B.wait > 1); i++) { if (sim.events?.card) sim.events.choose(0); sim.update(0.05); }
      G.game.cam.z = 2.4; G.game.centerOn(sim.street.stopX - 3, sim.street.Y + 1.2);
    });
    await ta('bussen');
    await page.evaluate(() => {
      const { G } = window.__st, sim = G.sim, S = sim.S, w = sim.w;
      sim.speed = 3;
      const ute = () => [...sim.agents.values()].filter((a) => a.kind === 's' && a.goal === 'play' && !a.path).length;
      // eleverna leker på gården innan första lektionen (07:50–08:00)
      sim.speed = 1; for (let i = 0; i < 3000 && S.min < 8 * 60 - 1 && ute() < Math.min(9, S.students.length * 0.55); i++) { if (sim.events?.card) sim.events.choose(0); sim.update(0.05); }
      window.__ute = ute();
      const lek = [...w.objs.values()].filter((o) => o.yard);
      const mx = lek.length ? lek.reduce((s, o) => s + o.x + o.fw / 2, 0) / lek.length : w.bx + w.bw / 2;
      const my = lek.length ? lek.reduce((s, o) => s + o.y + o.fh / 2, 0) / lek.length : w.by + w.bh + 3;
      G.game.cam.z = 1.8; G.game.centerOn(mx, my - 0.5);
    });
    const ute = await page.evaluate(() => window.__ute);
    console.log(`  på gården: ${ute} (försök ${forsok})`);
    if (ute >= 5 || forsok === 6) break;
    }
    await ta('rast');

    // --- topplistan «Tävla med kompisar» ovanpå skolan (påhittade kompisar, inget från servern) ---
    await page.evaluate(() => {
      const { G } = window.__st, V = G.V, w = G.sim.w;
      G.game.cam.z = 1.4; G.game.centerOn(w.bx + w.bw / 2, w.by + w.bh / 2);
      const sk = (s, t, b, e) => ({ s, t, b, e });
      V.me = () => ({ kod: 'KLASSRUM', namn: 'Elsa Kritan 7' });
      V.nu = async () => {}; V.extra = () => ({ skola: sk(2, 3, 176, 22) });
      V.state = { vanner: [
        { kod: 'AAAABBBB', namn: 'Leo Globus 42', skola: sk(4, 2, 183, 31) },
        { kod: 'CCCCDDDD', namn: 'Maja Rasten 15', skola: sk(3, 4, 168, 27) },
        { kod: 'EEEEFFFF', namn: 'Omar Linjal 9', skola: sk(1, 5, 161, 18) },
        { kod: 'GGGGHHHH', namn: 'Saga Pennan 3', skola: sk(0, 2, 149, 13) },
      ], fragor: [], oppna: [], blockerade: [], dold: false };
      G.menus.show('tavla');
    });
    await wait(300);
    await page.evaluate(() => { const g = window.__st.G.game; g.st.toast = null; });
    await wait(300);
    await page.screenshot({ path: path.join(ut, `${id}-kompisar.png`) }); console.log(`${lang}/${id}-kompisar`);
    await page.evaluate(() => window.__st.G.menus.hide());

    // --- gymnasiet ---
    await skola(page, 3);
    await page.evaluate(() => {
      const { G } = window.__st, sim = G.sim, S = sim.S, w = sim.w;
      for (let i = 0; i < 1400 && S.min < 8 * 60 + 40; i++) { if (sim.events?.card) sim.events.choose(0); sim.update(0.05); }
      const r0 = [...w.rooms.values()].find((r) => r.type === 'class');
      G.game.cam.z = 2.2; if (r0) G.game.centerOn(r0.x + r0.w / 2 + 3, r0.y + r0.h / 2 + 1);
    });
    await ta('gymnasiet');

    // --- universitetet: föreläsningssalen och professorn vid tavlan ---
    await skola(page, 4);
    await page.evaluate(() => {
      const { G } = window.__st, sim = G.sim, S = sim.S, w = sim.w;
      for (let i = 0; i < 1400 && S.min < 8 * 60 + 40; i++) { if (sim.events?.card) sim.events.choose(0); sim.update(0.05); }
      const r0 = [...w.rooms.values()].find((r) => r.type === 'class');
      G.game.cam.z = 1.9; if (r0) G.game.centerOn(r0.x + r0.w / 2 + 2, r0.y + r0.h / 2 - 0.3);
    });
    await ta('sal');
    await page.evaluate(() => {
      const { G } = window.__st, sim = G.sim;
      for (let i = 0; i < 400 && ![...sim.agents.values()].some((x) => x.kind === 'p' && x.goal === 'teach' && !x.path); i++) sim.update(0.05);
      const a = [...sim.agents.values()].find((x) => x.kind === 'p' && x.goal === 'teach' && !x.path);
      sim.S.min = 8 * 60 + 30; sim.paused = true; sim.t = (10 - ((a?.ref.id || 0) * 1.7) % 10) / 0.6 + 1;
      if (a) { G.game.cam.z = 2.8; G.game.centerOn(a.x + 1.5, a.y + 0.2); }
    });
    await ta('professor');
    await ctx.close();

    // --- varianterna ---
    for (const [v, lista] of Object.entries(VARIANTER)) {
      const vm = path.join(ROOT, 'app', 'store', 'ppo', v, lang);
      fs.mkdirSync(vm, { recursive: true });
      lista.forEach((s, i) => {
        const src = s.startsWith('std:') ? path.join(ROOT, 'app', 'store', 'skarmbilder', lang, `${id}-${s.slice(4)}.png`) : path.join(ut, `${id}-${s}.png`);
        fs.copyFileSync(src, path.join(vm, `${id}-${i + 1}.png`));
      });
    }
  }
} finally {
  await browser.close();
  srv.close();
}
if (fel.length) { console.log('KONSOLFEL:\n' + fel.join('\n')); process.exitCode = 1; } else console.log('Inga konsolfel.');
