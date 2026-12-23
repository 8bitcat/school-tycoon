// Granskningsbilden till köpen i App Store Connect: butiken i spelet på en iPhone (2208×1242, JPEG), engelska.
//   node tools/iap-bild.mjs   → app/store/iap/granskning.jpg   (laddas upp med node app/tools/asc-iap.mjs allt / bild)
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { startServer } from './serve.mjs';

const PORT = +(process.env.PP_PORT || 8986);   // aldrig 8792
const UT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'app', 'store', 'iap', 'granskning.jpg');
fs.mkdirSync(path.dirname(UT), { recursive: true });
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
try {
  const page = await browser.newPage({ viewport: { width: 736, height: 414 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true });
  await page.addInitScript(() => { try { localStorage.clear(); localStorage.setItem('schooltycoon.lang', 'en'); } catch { /* */ } });
  await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
  await page.goto(`http://127.0.0.1:${PORT}/index.html?testkop=1`);
  await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
  // en skola på gång i bakgrunden, sedan butiken (väskan uppe till höger)
  await page.evaluate(() => window.__st.G.playLevel(0));
  await page.waitForTimeout(1500);
  await page.evaluate(() => window.__st.G.menus.show('shop'));
  await page.waitForTimeout(800);
  await page.screenshot({ path: UT, type: 'jpeg', quality: 92 });
  console.log('✓', UT);
} finally { await browser.close(); srv.close?.(); }
