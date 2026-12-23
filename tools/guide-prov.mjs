// Provspelar guiden (1.4, js/guide.js) med riktiga tryck, som en ny spelare: Spela → Nästa → Bygg → Klassrum →
// Bygg (✓) → Personal → Anställ → den gula lappen → Klar. Kollar att tryck utanför den utpekade knappen inte tas emot,
// att «Hoppa över» fungerar, att guiden inte visas igen och att «Visa guiden» i Inställningar öppnar den.
// Skärmbilder per steg.   node tools/guide-prov.mjs [utmapp] [språk]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';
const OUT = process.argv[2] || 'shots/guide';
const LANG = process.argv[3] || 'sv';
fs.mkdirSync(OUT, { recursive: true });
const PORT = +(process.env.PROV_PORT || 8995);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const fail = []; const check = (ok, m) => { if (!ok) fail.push(m); console.log((ok ? 'OK  ' : 'FEL ') + m); };
const errors = [], hits = [];

const page = await (await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 2 })).newPage();
page.on('console', (m) => { if (m.type() === 'error' && !/stats\.8bitcat|8bitcat\.io/.test(m.text())) errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e.stack || e)));
await page.addInitScript(() => Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }));   // stats8 tiger annars i tester
await page.route('https://stats.8bitcat.io/**', (r) => { hits.push(r.request().postData() || r.request().url()); r.fulfill({ status: 204, body: '' }); });
await page.goto(`http://127.0.0.1:${PORT}/?lang=${LANG}&stats8=1`);
await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 20000 });
await page.waitForTimeout(400);

const G = (f, a) => page.evaluate(f, a);
const step = () => G(() => ({ on: window.__st.G.guide.on, i: window.__st.G.guide.i }));
async function tap(rect, name) {
  if (!rect) { check(false, `${name}: rektangeln saknas`); return; }
  const [x, y] = await G(([a, b]) => window.__st.css(a, b), [rect[0] + rect[2] / 2, rect[1] + rect[3] / 2]);
  await page.mouse.click(x, y);
  await page.waitForTimeout(250);
}
const mal = (k) => G((key) => window.__st.G.game.rects[key], k);
const gbtn = (k) => G((key) => window.__st.G.guide.rects?.[key], k);
let n = 0;
const shot = async (s) => { await page.waitForTimeout(150); await page.screenshot({ path: `${OUT}/${String(++n).padStart(2, '0')}-${s}.png` }); };

await G(() => window.__st.G.play());
await page.waitForTimeout(500);
let s = await step();
check(s.on && s.i === 0, `guiden startar första gången (${JSON.stringify(s)})`);
await shot('valkommen');
await tap(await gbtn('next'), 'Nästa');
s = await step(); check(s.i === 1, 'Nästa → «Tryck på Bygg»');
await shot('tryck-bygg');
// ett tryck på Mål (utanför hålet) ska inte tas emot
await tap(await mal('bar:goals'), 'Mål');
check(!(await G(() => window.__st.G.game.st.panel)), 'tryck utanför den utpekade knappen tas inte emot');
await tap(await mal('bar:build'), 'Bygg');
s = await step(); check(s.i === 2, `Bygg → «Tryck på Klassrum» (${s.i})`);
await shot('tryck-klassrum');
await tap(await mal('build:class'), 'Klassrum');
s = await step(); check(s.i === 3, `Klassrum → byggläget (${s.i})`);
await shot('dra-och-bygg');
await tap(await mal('buildok'), 'Bygg ✓');
s = await step(); check(s.i === 4, `klassrummet byggt → «Tryck på Personal» (${s.i})`);
check(await G(() => [...window.__st.G.sim.w.rooms.values()].some((r) => r.type === 'class')), 'klassrummet finns');
await shot('tryck-personal');
await tap(await mal('bar:staff'), 'Personal');
s = await step(); check(s.i === 5, `Personal → «Tryck på Anställ» (${s.i})`);
await shot('tryck-anstall');
await tap(await mal('hire:teacher'), 'Anställ');
s = await step(); check(s.i === 6, `Anställ → den gula lappen (${s.i})`);
check(await G(() => window.__st.G.sim.S.staff.some((p) => p.role === 'teacher')), 'läraren är anställd');
await shot('gula-lappen');
await tap(await mal('note'), 'lappen');
s = await step(); check(s.i === 7, `lappen → sista steget (${s.i})`);
await shot('klart');
await tap(await gbtn('next'), 'Klar');
s = await step(); check(!s.on, 'Klar stänger guiden');
check(await G(() => localStorage.getItem('schooltycoon.guide')) === 'klar', 'guiden är markerad som klar');
check(!(await G(() => window.__st.G.sim.paused)), 'spelet går igen efter guiden');
await page.waitForTimeout(1500);
check(hits.some((h) => /intro_klar/.test(h)), 'statistiken fick intro_klar');

// inte igen vid nästa start
await G(() => { window.__st.G.goto('start'); window.__st.G.play(); });
await page.waitForTimeout(300);
check(!(await step()).on, 'guiden visas inte igen');
// Visa guiden i Inställningar, sedan Hoppa över
await G(() => window.__st.G.menus.show('settings'));
await page.waitForTimeout(300);
await shot('installningar');
await G(() => window.__st.G.showGuide());
await page.waitForTimeout(300);
s = await step(); check(s.on && s.i === 0, '«Visa guiden» öppnar guiden igen');
await tap(await gbtn('skip'), 'Hoppa över');
check(!(await step()).on, 'Hoppa över stänger guiden');

check(!errors.length, `inga fel i konsolen${errors.length ? ': ' + errors.slice(0, 3).join(' | ') : ''}`);
await browser.close(); srv.close();
console.log(fail.length ? `\n${fail.length} FEL` : '\nGUIDEN GODKÄND');
process.exit(fail.length ? 1 : 0);
