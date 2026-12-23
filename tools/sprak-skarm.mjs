// Skärmbilder av alla språk (1.4): startskärmen, guiden med knappraden, personalrutan och språktavlan.
// Kollar också att inget fel hamnar i konsolen.   node tools/sprak-skarm.mjs [utmapp] [id …]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';
const OUT = process.argv[2] || 'shots/sprak';
const ALLA = ['sv', 'en', 'de', 'fr', 'es', 'it', 'pt', 'nl', 'nb', 'da', 'fi', 'pl', 'tr', 'id', 'cs'];
const IDS = process.argv.slice(3).length ? process.argv.slice(3) : ALLA;
fs.mkdirSync(OUT, { recursive: true });
const srv = await startServer(9023);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fel = 0;
for (const id of IDS) {
  const page = await (await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 2 })).newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e.message || e)));
  page.on('console', (m) => { if (m.type() === 'error' && !/8bitcat\.io/.test(m.text())) errors.push(m.text()); });
  await page.goto(`http://127.0.0.1:9023/?lang=${id}`);
  await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 20000 });
  await page.waitForTimeout(500);
  await page.screenshot({ path: `${OUT}/${id}-1-start.png` });
  await page.evaluate(() => { window.__st.G.play(); window.__st.G.guide.i = 1; });
  await page.waitForTimeout(400);
  await page.screenshot({ path: `${OUT}/${id}-2-guide.png` });
  await page.evaluate(() => { const G = window.__st.G; G.guide.skip(); G.game.openPanel('staff', 'teacher'); });
  await page.waitForTimeout(300);
  await page.screenshot({ path: `${OUT}/${id}-3-personal.png` });
  await page.evaluate(() => { const G = window.__st.G; G.game.st.panel = null; G.menus.show('settings'); });
  await page.waitForTimeout(300);
  await page.screenshot({ path: `${OUT}/${id}-4-installningar.png` });
  await page.evaluate(() => window.__st.G.menus.show('langs'));
  await page.waitForTimeout(300);
  await page.screenshot({ path: `${OUT}/${id}-5-sprak.png` });
  console.log(`${errors.length ? 'FEL ' : 'OK  '}${id}${errors.length ? ': ' + errors.slice(0, 2).join(' | ') : ''}`);
  if (errors.length) fel++;
  await page.close();
}
await browser.close(); srv.close();
console.log(fel ? `${fel} språk med fel` : 'ALLA SPRÅK UTAN FEL');
process.exit(fel ? 1 : 0);
