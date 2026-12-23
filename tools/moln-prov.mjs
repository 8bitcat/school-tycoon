// Provet för molnsparningen (js/moln.js, s107) med en låtsasplugin i stället för iCloud:
//   1. enhet A med en skola och tomt moln → skolan laddas upp
//   2. enhet B utan skola, molnet från A → skolan hämtas direkt (sidan laddas om) och «hämtades från iCloud» visas
//   3. enhet C med en egen skola, molnet från A → spelet frågar; Ja → A:s skola, Nej → C:s skola laddas upp
//   node tools/moln-prov.mjs
import { chromium } from 'playwright';
import { startServer } from './serve.mjs';

const PORT = +(process.env.PROV_PORT || 9850) + Math.floor(Math.random() * 100);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fel = 0;
const ok = (v, s) => { console.log((v ? 'OK  ' : 'FEL ') + s); if (!v) fel++; };

async function enhet(seed, moln, svar = null) {
  const ctx = await browser.newContext({ viewport: { width: 844, height: 390 } });
  await ctx.addInitScript(([seed, moln]) => {
    if (!sessionStorage.getItem('prov.seedat')) {
      sessionStorage.setItem('prov.seedat', '1');
      localStorage.clear();
      for (const [k, v] of Object.entries(seed)) localStorage.setItem(k, v);
    }
    const store = JSON.parse(sessionStorage.getItem('prov.moln') || 'null') || moln;
    window.__molnTest = {
      icloudGet: async ({ key }) => ({ ok: true, konto: true, value: store[key] }),
      icloudSet: async ({ key, value }) => { store[key] = value; sessionStorage.setItem('prov.moln', JSON.stringify(store)); window.__molnUt = value; return { ok: true }; },
    };
  }, [seed, moln]);
  const page = await ctx.newPage();
  const errs = [];
  page.on('pageerror', (e) => errs.push(e.message));
  let fragad = 0;
  page.on('dialog', (d) => { fragad++; svar ? d.accept() : d.dismiss(); });
  await page.route('https://**/*', (r) => (r.request().url().startsWith(`http://127.0.0.1:${PORT}`) ? r.continue() : r.fulfill({ status: 204, body: '' })));
  await page.goto(`http://127.0.0.1:${PORT}/?lang=sv`);
  await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 30000 });
  await page.waitForTimeout(1500);
  const res = await page.evaluate(() => ({ ls: Object.fromEntries(Object.keys(localStorage).map((k) => [k, localStorage.getItem(k)])), ut: window.__molnUt || null, flash: window.__st.G?.flash?.s || null }));
  await ctx.close();
  return { ...res, fragad, errs };
}

const skolaA = JSON.stringify({ v: 1, level: 0, namn: 'A', cash: 11111 }), skolaC = JSON.stringify({ v: 1, level: 0, namn: 'C', cash: 33333 });
const prog = JSON.stringify({ stars: {}, last: 0, days: [], started: true });
const bas = { 'schooltycoon.guide': 'klar', 'schooltycoon.prog': prog };

const A = await enhet({ ...bas, 'schooltycoon.save.ekbacka': skolaA, 'schooltycoon.lang': 'sv' }, {});
const paket = A.ut ? JSON.parse(A.ut) : null;
ok(paket?.data?.['schooltycoon.save.ekbacka'] === skolaA, '1. A:s skola laddades upp');
ok(paket && !('schooltycoon.lang' in paket.data) && !('schooltycoon.moln' in paket.data), '1. språket och enhetens egna nycklar följer inte med');
ok(!A.errs.length, '1. inga sidfel ' + A.errs.join(' | '));

const B = await enhet({ 'schooltycoon.guide': 'klar' }, { spar: A.ut });
ok(B.ls['schooltycoon.save.ekbacka'] === skolaA, '2. B fick A:s skola utan att frågas');
ok(B.fragad === 0, '2. ingen fråga på en enhet utan skola');
ok(/iCloud/.test(B.flash || ''), '2. «' + B.flash + '»');
ok(!B.errs.length, '2. inga sidfel ' + B.errs.join(' | '));

const Cja = await enhet({ ...bas, 'schooltycoon.save.ekbacka': skolaC }, { spar: A.ut }, true);
ok(Cja.fragad === 1 && Cja.ls['schooltycoon.save.ekbacka'] === skolaA, '3. C frågades och Ja gav A:s skola');
const Cnej = await enhet({ ...bas, 'schooltycoon.save.ekbacka': skolaC }, { spar: A.ut }, false);
ok(Cnej.fragad === 1 && Cnej.ls['schooltycoon.save.ekbacka'] === skolaC, '3. Nej behöll C:s skola');
ok(Cnej.ut && JSON.parse(Cnej.ut).data['schooltycoon.save.ekbacka'] === skolaC, '3. och C:s skola laddades upp i stället');

await browser.close(); srv.close?.();
console.log(fel ? `${fel} FEL` : 'MOLNSPARNINGEN GODKÄND');
process.exit(fel ? 1 : 0);
