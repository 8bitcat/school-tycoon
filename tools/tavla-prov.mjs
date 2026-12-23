// Provkör «Tävla med kompisar» (1.3) mot den riktiga servern (schooltycoon.8bitcat.io):
// två spelare (A och B) får var sin skola med betyg, A lägger till B med vänkoden, båda ser varandras skolor i rätt
// ordning, världslistan har båda och demovännen. Skärmbilder: startskärmen, Kompisar, Hela världen, första gången.
// Testspelarna tas bort med /van/glom på slutet.   node tools/tavla-prov.mjs [utmapp]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';
const OUT = process.argv[2] || 'shots/tavla';
fs.mkdirSync(OUT, { recursive: true });
const PORT = +(process.env.PROV_PORT || 8993);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const fail = []; const check = (ok, m) => { if (!ok) fail.push(m); console.log((ok ? 'OK  ' : 'FEL ') + m); };
const errors = [];

async function spelare(lang = 'sv') {
  const page = await (await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 2 })).newPage();
  page.on('console', (m) => { if (m.type() === 'error' && !/stats\.8bitcat/.test(m.text())) errors.push(m.text()); });
  page.on('pageerror', (e) => errors.push(String(e.stack || e)));
  await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
  await page.goto(`http://127.0.0.1:${PORT}/?lang=${lang}`);
  await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
  await page.waitForTimeout(500);
  return page;
}
// en skola med en färdig termin: count = { A, B, C, D, E, F }
const skola = (page, level, count) => page.evaluate(([i, c]) => {
  const G = window.__st.G; G.levelOpen = () => true; window.__st.newGame(i);
  G.sim.S.stats.terms.push({ term: 1, count: c, bonus: 0 }); G.persist(); G.goto('start');
}, [level, count]);

const A = await spelare(), B = await spelare();
await A.screenshot({ path: `${OUT}/1-start.png` });
// första gången: rutan med rektorsnamnet
await A.evaluate(() => window.__st.G.menus.show('tavla'));
await A.waitForTimeout(400);
await A.screenshot({ path: `${OUT}/2-forsta.png` });

await skola(A, 0, { A: 4, B: 6, C: 3, D: 1, E: 0, F: 0 });     // 14 elever, snitt 17,3
await skola(B, 2, { A: 9, B: 6, C: 2, D: 0, E: 1, F: 0 });     // 18 elever, snitt 18,1
const basta = await A.evaluate(() => window.__st.G.basta());
check(basta && basta.s === 0 && basta.e === 14 && basta.b === 173, `A:s bästa termin ${JSON.stringify(basta)}`);

const reg = (page, namn) => page.evaluate(async (n) => { const V = window.__st.G.V; const k = await V.registrera(n); await V.nu(); return k; }, namn);
const ka = await reg(A, 'Alva Prov 11'), kb = await reg(B, 'Bo Prov 22');
check(/^[A-Z2-9]{8}$/.test(ka || '') && /^[A-Z2-9]{8}$/.test(kb || ''), `vänkoder ${ka} ${kb}`);

// A skriver in B:s kod (som i spelet: Ange kod → OK)
const lagg = await A.evaluate(async (k) => window.__st.G.V.lagg(k), kb);
check(lagg.ok && lagg.van?.namn === 'Bo Prov 22', 'A lägger till B med koden');
await B.evaluate(() => window.__st.G.V.nu());
const sa = await A.evaluate(async () => { const V = window.__st.G.V; await V.nu(); return { vanner: V.state.vanner, jag: V.rad.jag, topp: V.rad.topp }; });
const sb = await B.evaluate(async () => { const V = window.__st.G.V; await V.nu(); return { vanner: V.state.vanner, jag: V.rad.jag }; });
check(sa.vanner.find((v) => v.kod === kb)?.skola?.b === 181, `A ser B:s skola (${JSON.stringify(sa.vanner.map((v) => v.skola))})`);
check(sb.vanner.find((v) => v.kod === ka)?.skola?.s === 0, 'B ser A:s skola');
const ia = sa.topp.findIndex((x) => x.kod === ka), ib = sa.topp.findIndex((x) => x.kod === kb);
check(ib >= 0 && ia > ib && sa.topp.some((x) => x.kod === 'SKLADEMA'), `världslistan: B (${ib + 1}) före A (${ia + 1}), demovännen med`);
check(sa.jag.plats === ia + 1, `A:s plats ${sa.jag.plats}`);

// rutan: Kompisar och Hela världen
await A.evaluate(() => window.__st.G.menus.show('tavla'));
await A.waitForTimeout(600);
await A.screenshot({ path: `${OUT}/3-kompisar.png` });
await A.evaluate(() => { window.__st.G.tavla.flik = 'varld'; });
await A.waitForTimeout(400);
await A.screenshot({ path: `${OUT}/4-varlden.png` });
// en vänförfrågan syns hos mottagaren (B frågar demovännen = blir vän direkt; C frågar A)
const C = await spelare('en');
const kc = await reg(C, 'Cim Prov 33');
const fr = await C.evaluate(async (k) => window.__st.G.V.fraga(k), ka);
check(fr.ok && fr.skickad, 'C skickar en förfrågan till A');
await A.evaluate(async () => { window.__st.G.tavla.flik = 'van'; await window.__st.G.V.nu(); });
await A.waitForTimeout(400);
await A.screenshot({ path: `${OUT}/5-forfragan.png` });
check(await A.evaluate(() => window.__st.G.V.state.fragor.length === 1), 'A ser förfrågan');
await C.evaluate(() => window.__st.G.menus.show('tavla'));
await C.waitForTimeout(500);
await C.screenshot({ path: `${OUT}/6-engelska.png` });

// städa: testspelarna bort
for (const p of [A, B, C]) await p.evaluate(() => window.__st.G.V.glom());
const efter = await (await fetch('https://schooltycoon.8bitcat.io/van/lage', { method: 'POST', body: JSON.stringify({ kod: ka, hemlig: '0'.repeat(32) }) })).json();
check(efter.fel === 'nyckel', 'testspelarna är borttagna');
check(!errors.length, 'inga fel i konsolen' + (errors.length ? ': ' + errors.slice(0, 3).join(' | ') : ''));
await browser.close(); srv.close();
console.log(fail.length ? `${fail.length} FEL` : 'alla kontroller ok');
process.exit(fail.length ? 1 : 0);
