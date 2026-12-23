// Provkör Kunskapsön (1.4, utbyggnaden E1–E6): de nya skolorna, Musiksalen, Bildsalen, Observatoriet, skoldjuren,
// samlingarna, prestationerna, händelsen, skolkartans världar och butikens nya köp.
// node tools/on-prov.mjs [utmapp] [--lang en]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';
const OUT = process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'shots/on';
const LANG = process.argv.includes('--lang') ? process.argv[process.argv.indexOf('--lang') + 1] : 'sv';
fs.mkdirSync(OUT, { recursive: true });
const PORT = +(process.env.PROV_PORT || 8994);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 3 })).newPage();
const errors = [];
page.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errors.push(m.text()); });
page.on('response', (r) => { if (r.status() === 404) console.log('404:', r.url()); });
page.on('pageerror', (e) => errors.push(String(e.stack || e)));
await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
await page.goto(`http://127.0.0.1:${PORT}/?lang=${LANG}&testkop=1`);
await page.evaluate(() => { localStorage.clear(); });
await page.reload();
await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 20000 });
await page.waitForTimeout(800);
const shot = async (n, ms = 300) => { await page.waitForTimeout(ms); await page.screenshot({ path: `${OUT}/${n}.png` }); };
const fail = []; const check = (ok, m) => { if (!ok) fail.push(m); console.log((ok ? 'OK  ' : 'FEL ') + m); };

// 1. skolkartan: Kunskapsön låst, sedan öppen med köpet
await page.evaluate(() => { const G = window.__st.G; G.goto('map'); G.scene.world = 'on'; });
await shot('01-karta-on-last');
let r = await page.evaluate(() => window.__st.G.levelOpen(5));
check(!r, 'Kunskapsön är låst från början');
await page.evaluate(async () => { const S = await import('/js/shop.js'); await S.buy('kunskapson'); });
r = await page.evaluate(() => [window.__st.G.levelOpen(5), window.__st.G.levelOpen(6)]);
check(r[0] && r[1], 'köpet Kunskapsön öppnar båda skolorna');
await shot('02-karta-on-oppen');

// 2. Konstskolan Färgklick: sand, musiksal, bildsal, elever på rasten
async function bygg(level, rum) {
  await page.evaluate((i) => window.__st.newGame(i), level);
  await page.waitForTimeout(400);
  return page.evaluate(async (rum) => {
    const { G } = window.__st, sim = G.sim, w = sim.w, S = sim.S; S.cash = 999999;
    const W = await import('/js/world.js'), D = await import('/js/data.js');
    const sz = D.ROOMS.class.start;
    W.buildRoom(w, 'class', w.bx + 1, w.by, sz[0] + 1, sz[1] + 1);
    let x = w.bx + sz[0] + 3;
    const built = {};
    for (const t of rum) { const d = D.ROOMS[t], ww = d.max[0] >= 7 ? 7 : d.min[0], hh = 6; const r = W.buildRoom(w, t, x, w.by, ww, hh); built[t] = r ? r.items.length : -1; x += ww + 1; }
    W.buildRoom(w, 'toilet', w.bx + 1, w.by + sz[1] + 3, 4, 4);
    sim.afterBuild();
    const hire = (role) => { const cs = sim.candidates(role); return sim.hire(cs[cs.length - 1]); };
    hire('teacher'); sim.afterBuild();
    return { ground: w.ground, built, palms: [...w.objs.values()].filter((o) => o.key === 'palm').length, trees: [...w.objs.values()].filter((o) => o.key === 'tree').length };
  }, rum);
}
r = await bygg(5, ['music', 'art']);
console.log('färgklick:', JSON.stringify(r));
check(r.ground === 'sand' && r.palms > 0 && r.trees === 0, 'ön har sand och palmer');
check(r.built.music > 2 && r.built.art > 2, `Musiksalen och Bildsalen inreds (${r.built.music}, ${r.built.art} saker)`);
// skoldagen till och med eftermiddagsrasten: besök i rummen (sedan a104 går eleven bara om hen hinner fram, stanna och tillbaka)
r = await page.evaluate(() => {
  const { G } = window.__st, sim = G.sim, S = sim.S;
  sim.paused = false; sim.speed = 3;
  for (let i = 0; i < 4000 && S.min < 14 * 60 + 23; i++) { if (sim.events.card) sim.events.choose(0); sim.update(0.05); }
  const ks = [...sim.agents.values()].filter((a) => a.kind === 's');
  return { min: Math.round(S.min), culture: S.stats.culture || 0, inRooms: ks.filter((a) => ['jam', 'paint'].includes(a.goal)).length, students: ks.length };
});
console.log('rasten:', JSON.stringify(r));
check(r.culture > 0 || r.inRooms > 0, `eleverna besöker Musiksalen/Bildsalen på rasten (${r.culture} besök, ${r.inRooms} där nu)`);
await page.evaluate(() => { const { G } = window.__st, sim = G.sim; const m = [...sim.w.rooms.values()].find((q) => q.type === 'music'); sim.paused = true; G.game.cam.z = 2; G.game.centerOn(m.x + m.w, m.y + m.h / 2); });
await shot('03-musik-och-bild');

// 3. skoldjuren: låses upp med köpet, går runt och blir klappade
r = await page.evaluate(async () => {
  const S0 = await import('/js/shop.js'); await S0.buy('djurpaket');
  const { G } = window.__st, sim = G.sim; sim.paused = false;
  for (let i = 0; i < 1500; i++) sim.update(0.05);
  const pets = [...sim.agents.values()].filter((a) => a.kind === 'd');
  return { pets: pets.map((a) => a.ref.pet), moved: pets.filter((a) => a.path || a.walk > 0).length };
});
console.log('djur:', JSON.stringify(r));
check(r.pets.length === 4, `fyra skoldjur i skolan (${r.pets.join(', ')})`);
check(r.moved > 0, 'skoldjuren går runt');
await page.evaluate(() => { const { G } = window.__st, sim = G.sim; const a = [...sim.agents.values()].find((x) => x.kind === 'd'); sim.paused = true; G.game.cam.z = 3; G.game.centerOn(a.x, a.y); G.game.st.sel = { kind: 'agent', id: a.id }; });
await shot('04-skoldjur');
await page.evaluate(() => { window.__st.G.game.st.sel = null; });

// 4. Rymdakademin: observatoriet och föreläsningssalen
r = await bygg(6, ['observatory', 'music']);
console.log('polstjärnan:', JSON.stringify(r));
check(r.built.observatory > 2, `Observatoriet inreds (${r.built.observatory} saker)`);
await page.evaluate(() => { const { G } = window.__st, sim = G.sim, S = sim.S; sim.paused = false; sim.speed = 3; for (let i = 0; i < 4000 && S.min < 9 * 60 + 12; i++) { if (sim.events.card) sim.events.choose(0); sim.update(0.05); } const m = [...sim.w.rooms.values()].find((q) => q.type === 'observatory'); sim.paused = true; G.game.cam.z = 2; G.game.centerOn(m.x + m.w / 2, m.y + m.h / 2); });
await shot('05-observatoriet');

// 5. samlingarna: ställ ut Rymdsamlingen, hämta belöningen, statyn blir gratis
r = await page.evaluate(async () => {
  const { G } = window.__st, sim = G.sim, w = sim.w; const M = await import('/js/meta.js');
  for (const k of ['telescope', 'orrery', 'rocket_model', 'astronaut_statue']) M.collect(k);
  G.game.openPanel('goals', 'saml');
  return { done: M.setComplete('rymd'), claimed: !!M.meta.sets.rymd };
});
check(r.done && !r.claimed, 'Rymdsamlingen är komplett och väntar på belöningen');
await shot('06-samlingar');
r = await page.evaluate(async () => {
  const M = await import('/js/meta.js'), { G } = window.__st, S = G.sim.S; const kr0 = S.cash;
  M.meta.sets.rymd = true; M.saveMeta(); S.cash += 5000;
  G.game.openPanel('decor');
  return { statue: M.statueOpen('rymd'), plus: S.cash - kr0 };
});
check(r.statue, 'Guldraketen är upplåst i Inred');
await shot('07-inred');

// 6. prestationerna
r = await page.evaluate(async () => { const M = await import('/js/meta.js'), { G } = window.__st; G.game.openPanel('goals', 'prest'); const T = M.totals(G); return { n: M.PREST.length, T }; });
console.log('totals:', JSON.stringify(r.T));
check(r.n === 12 && r.T.pets === 4 && r.T.sets === 1, `12 prestationsgrupper, 4 djur och 1 samling räknas`);
await shot('08-prestationer');
await page.evaluate(() => window.__st.G.game.openPanel('goals', null));
await shot('09-mal');
await page.evaluate(() => window.__st.G.game.openPanel('build'));
await shot('10-bygg');
await page.evaluate(() => { window.__st.G.game.st.panel = null; });

// 7. händelsen och butiken
await page.evaluate(() => window.__st.G.menus.show('event'));
await shot('11-handelse');
await page.evaluate(() => window.__st.G.menus.show('shop'));
await shot('12-butik');
r = await page.evaluate(async () => { const M = await import('/js/meta.js'); M.meta.offer = Date.now(); M.meta.sessions = 3; window.__st.G.menus.show('offer'); return window.__st.G.offerOn(); });
check(r, 'Välkomstpaketet visas (72 h)');
await shot('13-erbjudande');
await page.evaluate(() => window.__st.G.menus.hide());
await shot('14-spelet');

console.log(errors.length ? 'KONSOLFEL:\n' + errors.slice(0, 8).join('\n') : 'inga konsolfel');
console.log(fail.length ? `\n${fail.length} KONTROLLER FALLERADE` : '\nalla kontroller ok');
await browser.close(); srv.close();
process.exit(fail.length || errors.length ? 1 : 0);
