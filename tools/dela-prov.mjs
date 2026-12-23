// Prov för «Dela + Fler spel» (2026-12-15): delningen ger appens riktiga App Store-länk, Fler spel läser listan från
// appar.8bitcat.io/flerspel (utan appen själv, Apples ikoner) och visar den inbyggda reservlistan utan nät.
//   node tools/dela-prov.mjs        skärmbilder i shots/dela-*.png, avslutar med kod 1 om något prov faller
import { chromium } from 'playwright';
import fs from 'node:fs';
import { startServer } from './serve.mjs';
const PORT = +(process.env.PROV_PORT || 8977), BUNDLE = 'io.eightbitcat.schooltycoon', ID = '6846571825';
fs.mkdirSync('shots', { recursive: true });
const srv = await startServer(PORT);
const br = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const fel = [];
const ok = (villkor, text) => { console.log((villkor ? '✓ ' : '✗ ') + text); if (!villkor) fel.push(text); };

async function sida({ offline = false, lang = 'sv-SE' } = {}) {
  const ctx = await br.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 2, locale: lang });
  const page = await ctx.newPage();
  const errs = [], anrop = [];
  page.on('pageerror', (e) => errs.push(e.message));
  page.on('request', (r) => anrop.push(r.url()));
  await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
  if (offline) {
    await page.route('https://appar.8bitcat.io/**', (r) => r.abort());
    await page.route('https://*.mzstatic.com/**', (r) => r.abort());
  }
  // fånga det som delas i stället för att öppna en delningsruta
  await page.addInitScript(() => { window.__delat = []; navigator.share = async (d) => { window.__delat.push(d); }; });
  await page.goto(`http://127.0.0.1:${PORT}/?lang=sv`);
  await page.evaluate(() => localStorage.clear());
  await page.reload();
  await page.waitForFunction(() => window.__st?.scene === 'start');
  await wait(500);
  return { ctx, page, errs, anrop };
}

// 1. med nät
{
  const { ctx, page, errs, anrop } = await sida();
  await page.evaluate(() => window.__st.G.menus.show('more'));
  await page.waitForFunction((b) => Object.keys(localStorage).some((k) => k.startsWith('flerspel8:') && k.endsWith(b)), BUNDLE, { timeout: 8000 }).catch(() => {});
  await wait(1500);
  await page.screenshot({ path: 'shots/dela-flerspel.png' });
  const lista = await page.evaluate((b) => { const k = Object.keys(localStorage).find((x) => x.startsWith('flerspel8:') && x.endsWith(b)); return k ? JSON.parse(localStorage.getItem(k)).appar : null; }, BUNDLE);
  const hamt = anrop.find((u) => u.startsWith('https://appar.8bitcat.io/flerspel'));
  ok(!!hamt && hamt.includes(`utan=${BUNDLE}`), `Fler spel hämtar ${hamt || '(inget anrop)'}`);
  ok(Array.isArray(lista) && lista.length > 0, `listan från servern: ${lista?.length || 0} spel`);
  ok(lista && !lista.some((a) => a.bundle === BUNDLE || a.id === ID), 'School Tycoon står inte i sin egen lista');
  ok(anrop.some((u) => u.includes('mzstatic.com')), 'Apples ikoner laddas (mzstatic)');
  await page.evaluate(() => window.__st.G.menus.hide());

  // dela vänkoden
  await page.evaluate(() => window.__st.G.tavla.dela('ABCDEFGH'));
  const delat = await page.evaluate(() => window.__delat);
  console.log('  delat:', JSON.stringify(delat));
  ok(delat.length === 1 && delat[0].url === `https://apps.apple.com/app/id${ID}`, 'delningen ger https://apps.apple.com/app/id' + ID);
  ok(delat[0] && /ABCD-?EFGH/.test(delat[0].text || ''), 'vänkoden står i texten');
  ok(!JSON.stringify(delat).match(/8bitcat\.(io|github)/), 'ingen 8bitcat-webbsida i det som delas');
  ok(errs.length === 0, 'inga sidfel' + (errs.length ? ': ' + errs.join(' | ') : ''));
  await ctx.close();
}

// 2. utan nät: reservlistan med appens egna ikoner, och delningen kopierar länken när delningsrutan saknas
{
  const { ctx, page, errs } = await sida({ offline: true });
  await page.evaluate(() => window.__st.G.menus.show('more'));
  await wait(2000);
  await page.screenshot({ path: 'shots/dela-flerspel-offline.png' });
  ok(errs.length === 0, 'utan nät: inga sidfel' + (errs.length ? ': ' + errs.join(' | ') : ''));
  await ctx.close();
}
{
  const ctx = await br.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 2, permissions: ['clipboard-read', 'clipboard-write'] });
  const page = await ctx.newPage();
  await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
  await page.addInitScript(() => { delete Navigator.prototype.share; });
  await page.goto(`http://127.0.0.1:${PORT}/?lang=sv`);
  await page.waitForFunction(() => window.__st?.scene === 'start');
  await page.evaluate(() => window.__st.G.tavla.dela('ABCDEFGH'));
  const kop = await page.evaluate(() => navigator.clipboard.readText());
  console.log('  kopierat:', kop);
  ok(kop.endsWith(`https://apps.apple.com/app/id${ID}`) && /ABCD-?EFGH/.test(kop), 'utan delningsruta kopieras text + App Store-länken');
  await ctx.close();
}

await br.close(); srv.close();
console.log(fel.length ? `${fel.length} prov föll` : 'alla prov gick igenom');
process.exit(fel.length ? 1 : 0);
