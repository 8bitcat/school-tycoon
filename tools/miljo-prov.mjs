// Prov: miljöljudet (js/sound.js MILJO/GODKANDA). Två varv:
//  1) som spelet släpps (inga godkända slingor): musiken 'meny'/'dag' spelar som förut, ingen miljöslinga laddas,
//     knappen Miljöljud syns inte.
//  2) med alla skolslingor «godkända» bara i provet (sound.js skrivs om i webbläsaren, slingorna hämtas ur
//     D:\GamesProjects\miljoljud\inspelat): startskärmen spelar en slinga, lektionen 'lag:lektion', rasten 'lag:gard',
//     lunchen 'lag:rast', högstadiet 'aldre:…', ingen musik samtidigt, av-knappen tystar bara slingan, och svaret
//     med status 0 (iPhone) fungerar. Kör: node tools/miljo-prov.mjs
import { chromium } from 'playwright';
import { readFileSync } from 'node:fs';
import { startServer } from './serve.mjs';
const PORT = +(process.env.PROV_PORT || 8977), INSPELAT = 'D:/GamesProjects/miljoljud/inspelat';
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
let fel = 0;
const ok = (v, txt) => { console.log(`${v ? '✓' : '✗'} ${txt}`); if (!v) fel++; };

async function varv(godkand) {
  const page = await (await browser.newContext({ viewport: { width: 874, height: 402 } })).newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e)));
  await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
  const hamtade = [];
  if (godkand) {
    await page.route('**/js/sound.js', async (r) => {
      const res = await r.fetch(); let body = await res.text();
      body = body.replace('const GODKANDA = new Set([]);', `const GODKANDA = new Set(${JSON.stringify(godkand)});`);
      await r.fulfill({ response: res, body });
    });
    // iPhone: filservern svarar med status 0
    await page.addInitScript(() => {
      const orig = window.fetch.bind(window);
      window.fetch = async (u, o) => { const r = await orig(u, o); const s = String(u instanceof Request ? u.url : u);
        return /\/audio\/miljo\//.test(s) ? { ok: false, status: 0, arrayBuffer: () => r.arrayBuffer() } : r; };
    });
    await page.route('**/audio/miljo/*.m4a', (r) => { const f = r.request().url().split('/').pop(); hamtade.push(f);
      r.fulfill({ status: 200, contentType: 'audio/mp4', body: readFileSync(`${INSPELAT}/${f}`) }); });
  } else {
    await page.route('**/audio/miljo/**', (r) => { hamtade.push(r.request().url()); r.fulfill({ status: 404, body: '' }); });
  }
  await page.goto(`http://127.0.0.1:${PORT}/?lang=sv`);
  await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
  await page.mouse.click(437, 300);   // låser upp ljudet
  const st = () => page.evaluate(() => window.__ctSound.status());
  const vanta = (f, ms = 20000, arg = null) => page.waitForFunction(f, arg, { timeout: ms }).then(() => true, () => false);
  const tid = (min) => page.evaluate((m) => { const { G } = window.__st; G.sim.S.min = m; G.sim.paused = true; }, min);

  if (!godkand) {
    await page.waitForTimeout(3000);
    let s = await st();
    ok(s.music === 'meny' && !s.miljo, `utan godkända: startskärmen spelar musiken (music=${s.music}, miljo=${s.miljo})`);
    await page.evaluate(() => { const G = window.__st.G; G.levelOpen = () => true; window.__st.newGame(0); });
    await page.waitForTimeout(1500);
    for (const [m, namn] of [[9 * 60 + 5, 'rasten'], [10 * 60, 'lektionen'], [12 * 60, 'lunchen']]) {
      await tid(m); await page.waitForTimeout(400); s = await st();
      ok(s.music === 'dag' && !s.miljo, `utan godkända: ${namn} spelar musiken 'dag' (music=${s.music}, miljo=${s.miljo})`);
    }
    ok(hamtade.length === 0, `utan godkända: ingen slinga hämtas (${hamtade.length})`);
    const knapp = await page.evaluate(async () => (await import('/js/sound.js')).harMiljo());
    ok(knapp === false, 'utan godkända: knappen Miljöljud visas inte');
  } else {
    ok(await vanta(() => window.__ctSound.status().miljoFil), 'startskärmen: en miljöslinga spelar');
    let s = await st();
    ok(s.miljo === 'meny' && !s.music, `startskärmen: miljo=${s.miljo} (${s.miljoFil}), ingen musik (music=${s.music})`);
    await page.evaluate(() => { const G = window.__st.G; G.levelOpen = () => true; window.__st.newGame(0); });
    await page.waitForTimeout(500);
    for (const [m, scen, stage] of [[10 * 60, 'lag:lektion'], [9 * 60 + 5, 'lag:gard'], [12 * 60, 'lag:rast'], [10 * 60, 'aldre:lektion', 'hog'], [12 * 60, 'aldre:rast', 'hog']]) {
      if (stage) { await page.evaluate(() => { window.__st.G.goto('start'); }); await page.waitForTimeout(300);
        await page.evaluate(() => { const G = window.__st.G; G.levelOpen = () => true; window.__st.newGame(2); }); await page.waitForTimeout(500);
        ok(await page.evaluate(() => window.__st.G.sim.L.stage) === stage, `Norrberg är ${stage}`); }
      await tid(m); await page.waitForTimeout(200);
      const lista = { 'lag:lektion': ['skola-lektion-1', 'skola-lektion-2'], 'lag:rast': ['skola-rast-1', 'skola-rast-2'], 'lag:gard': ['skolgard-1', 'skolgard-2'],
        'aldre:lektion': ['skola-lektion-2'], 'aldre:rast': ['skola-rast-hogstadiet-1', 'skola-rast-hogstadiet-2'] }[scen];
      await vanta(([sc, l]) => { const x = window.__ctSound.status(); return x.miljo === sc && l.includes(x.miljoFil); }, 20000, [scen, lista]);
      s = await st();
      ok(s.miljo === scen && lista.includes(s.miljoFil) && !s.music, `${scen}: ${s.miljoFil} spelar, ingen musik (miljo=${s.miljo}, music=${s.music})`);
    }
    await page.evaluate(async () => (await import('/js/sound.js')).setMiljoOff(true));
    s = await st();
    ok(s.miljoOff && !s.muted, 'av-knappen tystar bara miljöljudet');
    await page.evaluate(async () => (await import('/js/sound.js')).setMiljoOff(false));
    ok(hamtade.length > 0, `slingorna hämtades med status 0: ${[...new Set(hamtade)].join(', ')}`);
  }
  ok(!errors.length, `inga sidfel ${errors.join(' | ')}`);
  await page.close();
}

await varv(null);
await varv(['skola-lektion-1', 'skola-lektion-2', 'skola-rast-1', 'skola-rast-2', 'skolgard-1', 'skolgard-2', 'skola-rast-hogstadiet-1', 'skola-rast-hogstadiet-2']);
await browser.close(); srv.close?.();
console.log(fel ? `MILJÖLJUD: UNDERKÄNT (${fel})` : 'MILJÖLJUD: GODKÄNT');
process.exit(fel ? 1 : 0);
