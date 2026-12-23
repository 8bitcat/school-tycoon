// Prov: iPhone-felet där Capacitors filserver svarar ljudfiler (och ibland json) med status 0 och ok = false.
// fetch() byts mot en variant som ger {ok:false, status:0} för allt lokalt (assets/, audio/). Alla ljud ska laddas,
// inget ska hamna i «failed», och grafiken ska ändå komma fram. Kör: node tools/ljud-status0-prov.mjs
import { chromium } from 'playwright';
import { startServer } from './serve.mjs';
const PORT = +(process.env.PROV_PORT || 8976);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
const page = await (await browser.newContext({ viewport: { width: 874, height: 402 } })).newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));
await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
await page.addInitScript(() => {
  const orig = window.fetch.bind(window);
  window.__noll = 0;
  window.fetch = async (u, o) => {
    const r = await orig(u, o);
    const s = String(u instanceof Request ? u.url : u);
    if (!/\/(audio|assets)\//.test(s)) return r;
    window.__noll++;
    return { ok: false, status: 0, arrayBuffer: () => r.arrayBuffer(), json: () => r.json(), text: () => r.text() };
  };
});
await page.goto(`http://127.0.0.1:${PORT}/?lang=sv`);
await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
await page.mouse.click(437, 300);   // ett tryck låser upp ljudet, som på telefonen
await page.waitForFunction(() => { const s = window.__ctSound?.status(); return s && s.ctx && s.loaded.length + s.failed.length >= 10; }, null, { timeout: 30000 }).catch(() => {});
await page.waitForTimeout(6000);
const st = await page.evaluate(() => ({ ...window.__ctSound.status(), noll: window.__noll }));
const grafik = await page.evaluate(async () => { const A = (await import("/js/assets.js")).assets; return A ? Object.keys(A.objects || {}).length : -1; }).catch(() => -2);
await browser.close(); srv.close?.();
console.log(`status 0-svar: ${st.noll} · laddade ljud: ${st.loaded.length} · misslyckade: ${st.failed.length} ${st.failed.join(',')} · musik: ${st.music} · möbler: ${grafik}`);
const ok = st.noll > 0 && grafik > 0 && st.loaded.length >= 10 && st.failed.length === 0 && !errors.length;
if (errors.length) console.log('sidfel:', errors.join('\n'));
console.log(ok ? 'LJUD MED STATUS 0: GODKÄNT' : 'LJUD MED STATUS 0: UNDERKÄNT');
process.exit(ok ? 0 : 1);
