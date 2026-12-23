try { await import('file:///C:/GamesProjects/_lock/asc-vakt.mjs'); } catch { /* gemensam spärr för Apples timkvot, se APPSTORE-AUTOMATION.md */ }
// School Tycoon: test av produktsidan (Product Page Optimization, bonus 13) och framhävda köp i App Store Connect (2026-12-15).
//   node app/tools/asc-ppo.mjs lage       testen, varianterna med språk och bilder, framhävda köp och inskicken
//   node app/tools/asc-ppo.mjs kop        bild (app/store/kop/<köp>.png) + framhävt köp för Allt och Startpaketet (påslagna)
//   node app/tools/asc-ppo.mjs skapa      testet med varianterna A och B, en-US + sv, bilderna i app/store/ppo/<A|B>/<en|sv>/
//                                         (node tools/ppo-bilder.mjs). Kan köras om: fyller bara på det som saknas.
//   node app/tools/asc-ppo.mjs starta     första gången: skickar testet till App Review (eget inskick). Efter godkännandet: startar det
//                                         (Apple startar det inte själv – «Can't start experiment, must be reviewed!»)
// Rör inte appversionerna, Game Center, händelserna eller andra köp (1.1 sköts av en annan session).
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
import { fileURLToPath } from 'url';

const ROT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const ISS = '08e19ca3-bbeb-4a09-8096-06f1e3eb6e4b', KID = '94H7H2CY53';
const key = fs.readFileSync('C:/Users/palss/Downloads/AuthKey_94H7H2CY53.p8', 'utf8');
const APP = '6846571825', SKU = 'io.eightbitcat.schooltycoon.';
const b64 = (o) => Buffer.from(JSON.stringify(o)).toString('base64url');
function jwt() {
  const n = Math.floor(Date.now() / 1000);
  const h = b64({ alg: 'ES256', kid: KID, typ: 'JWT' }), p = b64({ iss: ISS, iat: n - 60, exp: n + 1140, aud: 'appstoreconnect-v1' });
  return `${h}.${p}.${crypto.sign('sha256', Buffer.from(`${h}.${p}`), { key, dsaEncoding: 'ieee-p1363' }).toString('base64url')}`;
}
async function call(method, p, body) {
  for (let i = 0; ; i++) {
    let r; try { r = await fetch(p.startsWith('http') ? p : 'https://api.appstoreconnect.apple.com' + p, { method, headers: { Authorization: `Bearer ${jwt()}`, 'Content-Type': 'application/json' }, body: body ? JSON.stringify(body) : undefined }); }
    catch (e) { if (i < 6) { await new Promise((f) => setTimeout(f, 4000 * (i + 1))); continue; } throw e; }
    const txt = await r.text();
    // 429: nyckeln delas av många sessioner (timgräns) – vänta längre, upp till ~10 min sammanlagt
    if (r.status === 429 && i < 12) { const s = Math.min(90, 15 * (i + 1)); console.log(`  (Apple: för många anrop, väntar ${s} s)`); await new Promise((f) => setTimeout(f, s * 1000)); continue; }
    if (r.status >= 500 && i < 6) { await new Promise((f) => setTimeout(f, 3000 * (i + 1))); continue; }
    let j = null; try { j = JSON.parse(txt); } catch { /* tomt */ }
    if (!r.ok) { const e = new Error(`${method} ${p} → ${r.status}: ${txt.slice(0, 900)}`); e.status = r.status; throw e; }
    return j;
  }
}
async function alla(p) { const out = []; let next = p; while (next) { const j = await call('GET', next); out.push(...(j.data || [])); next = j.links?.next || null; } return out; }
const rel = (type, id) => ({ data: { type, id } });
async function laddaUpp(typ, relationships, fil) {
  const buf = fs.readFileSync(fil);
  const res = (await call('POST', `/v1/${typ}`, { data: { type: typ, attributes: { fileName: path.basename(fil), fileSize: buf.length }, relationships } })).data;
  for (const op of res.attributes.uploadOperations) {
    const h = Object.fromEntries(op.requestHeaders.map((x) => [x.name, x.value]));
    const r = await fetch(op.url, { method: op.method, headers: h, body: buf.subarray(op.offset, op.offset + op.length) });
    if (!r.ok) throw new Error(`uppladdning ${fil} ${r.status}`);
  }
  await call('PATCH', `/v1/${typ}/${res.id}`, { data: { type: typ, id: res.id, attributes: { uploaded: true, sourceFileChecksum: crypto.createHash('md5').update(buf).digest('hex') } } });
  return res.id;
}

const TEST = 'Skärmbilder: kompisar och universitet';
const VARIANTER = { A: 'Kompisar och skolgård', B: 'Universitet' };
const SPRAK = { 'en-US': 'en', sv: 'sv' };
const BILDSET = [
  { typ: 'APP_IPHONE_67', prefix: 'iphone69-' },
  { typ: 'APP_IPHONE_65', prefix: 'iphone65-' },
  { typ: 'APP_IPAD_PRO_3GEN_129', prefix: 'ipad-' },
];
const KOP = ['allt', 'starter'];

const cmd = process.argv[2] || 'lage';
const testen = () => alla(`/v1/apps/${APP}/appStoreVersionExperimentsV2?limit=50`);
const behandlingar = (id) => alla(`/v2/appStoreVersionExperiments/${id}/appStoreVersionExperimentTreatments?limit=50`);
const lokaler = (id) => alla(`/v1/appStoreVersionExperimentTreatments/${id}/appStoreVersionExperimentTreatmentLocalizations?limit=50`);

if (cmd === 'lage') {
  for (const t of await testen()) {
    console.log(`test ${t.attributes.name} (${t.id}) ${t.attributes.state} trafik=${t.attributes.trafficProportion}% start=${t.attributes.startDate || '-'} slut=${t.attributes.endDate || '-'}`);
    for (const b of await behandlingar(t.id)) {
      console.log(`  variant ${b.attributes.name} (${b.id})`);
      for (const l of await lokaler(b.id)) {
        const sets = await alla(`/v1/appStoreVersionExperimentTreatmentLocalizations/${l.id}/appScreenshotSets?limit=20`);
        const n = []; for (const s of sets) n.push(`${s.attributes.screenshotDisplayType}:${(await alla(`/v1/appScreenshotSets/${s.id}/appScreenshots`)).length}`);
        console.log(`    ${l.attributes.locale.padEnd(6)} ${n.join(' ') || 'inga bilder'}`);
      }
    }
  }
  const lyft = await alla(`/v1/apps/${APP}/promotedPurchases?include=inAppPurchaseV2&limit=50`);
  console.log('framhävda köp:', lyft.length ? '' : 'inga');
  for (const x of lyft) console.log(`  ${x.id} ${x.attributes.state} på=${x.attributes.enabled} alla=${x.attributes.visibleForAllUsers} köp=${x.relationships?.inAppPurchaseV2?.data?.id}`);
  const ins = await alla(`/v1/reviewSubmissions?filter[app]=${APP}&limit=20`);
  for (const s of ins.slice(0, 6)) console.log(`inskick ${s.id} ${s.attributes.state} ${s.attributes.submittedDate || ''}`);
}

if (cmd === 'kop') {
  const iap = await alla(`/v1/apps/${APP}/inAppPurchasesV2?limit=200`);
  let lyft = await alla(`/v1/apps/${APP}/promotedPurchases?include=inAppPurchaseV2&limit=50`);
  for (const vara of KOP) {
    const k = iap.find((x) => x.attributes.productId === SKU + vara);
    if (!k) { console.log(`✗ ${vara}: köpet finns inte`); process.exitCode = 1; continue; }
    try {
      console.log(`${vara}: ${k.attributes.name} ${k.attributes.state}`);
      const bilder = (await call('GET', `/v2/inAppPurchases/${k.id}/images`)).data;
      if (!bilder.length) { await laddaUpp('inAppPurchaseImages', { inAppPurchase: rel('inAppPurchases', k.id) }, path.join(ROT, 'app/store/kop', vara + '.png')); console.log(`  + bild uppladdad`); }
      else console.log(`  ✓ bild finns (${bilder[0].attributes.state})`);
      const l = lyft.find((x) => x.relationships?.inAppPurchaseV2?.data?.id === k.id);
      if (!l) { const n = (await call('POST', '/v1/promotedPurchases', { data: { type: 'promotedPurchases', attributes: { visibleForAllUsers: true, enabled: true }, relationships: { app: rel('apps', APP), inAppPurchaseV2: rel('inAppPurchases', k.id) } } })).data; console.log(`  + framhävt (${n.attributes.state})`); }
      else if (!l.attributes.enabled) { await call('PATCH', `/v1/promotedPurchases/${l.id}`, { data: { type: 'promotedPurchases', id: l.id, attributes: { enabled: true, visibleForAllUsers: true } } }); console.log('  ✓ påslaget'); }
      else console.log(`  ✓ redan framhävt (${l.attributes.state})`);
    } catch (e) { console.log(`✗ ${vara}\n  ${e.message}`); process.exitCode = 1; }
  }
  lyft = await alla(`/v1/apps/${APP}/promotedPurchases?include=inAppPurchaseV2&limit=50`);
  const ordnade = KOP.map((v) => lyft.find((x) => x.relationships?.inAppPurchaseV2?.data?.id === iap.find((q) => q.attributes.productId === SKU + v)?.id)).filter(Boolean);
  const ovriga = lyft.filter((x) => !ordnade.includes(x));
  if (ordnade.length > 1) { try { await call('PATCH', `/v1/apps/${APP}/relationships/promotedPurchases`, { data: [...ordnade, ...ovriga].map((x) => ({ type: 'promotedPurchases', id: x.id })) }); console.log('✓ ordningen: Allt, Startpaketet'); } catch (e) { console.log('✗ ordningen: ' + e.message.slice(0, 300)); } }
}

if (cmd === 'skapa') {
  let t = (await testen()).find((x) => x.attributes.name === TEST);
  if (!t) {
    t = (await call('POST', '/v2/appStoreVersionExperiments', { data: { type: 'appStoreVersionExperiments', attributes: { name: TEST, platform: 'IOS', trafficProportion: 66 }, relationships: { app: rel('apps', APP) } } })).data;
    console.log(`+ test ${t.id}`);
  } else console.log(`✓ test finns ${t.id} (${t.attributes.state})`);
  const finns = await behandlingar(t.id);
  for (const [v, namn] of Object.entries(VARIANTER)) {
    let b = finns.find((x) => x.attributes.name === namn);
    if (!b) { b = (await call('POST', '/v1/appStoreVersionExperimentTreatments', { data: { type: 'appStoreVersionExperimentTreatments', attributes: { name: namn }, relationships: { appStoreVersionExperimentV2: rel('appStoreVersionExperiments', t.id) } } })).data; console.log(`+ variant ${v} ${namn}`); }
    const lok = await lokaler(b.id);
    for (const [loc, mapp0] of Object.entries(SPRAK)) {
      let l = lok.find((x) => x.attributes.locale === loc);
      if (!l) { l = (await call('POST', '/v1/appStoreVersionExperimentTreatmentLocalizations', { data: { type: 'appStoreVersionExperimentTreatmentLocalizations', attributes: { locale: loc }, relationships: { appStoreVersionExperimentTreatment: rel('appStoreVersionExperimentTreatments', b.id) } } })).data; console.log(`  + ${loc}`); }
      const mapp = path.join(ROT, 'app', 'store', 'ppo', v, mapp0);
      const sets = await alla(`/v1/appStoreVersionExperimentTreatmentLocalizations/${l.id}/appScreenshotSets?limit=20`);
      for (const B of BILDSET) {
        const filer = fs.readdirSync(mapp).filter((f) => f.startsWith(B.prefix) && f.endsWith('.png')).sort((a, c) => +a.match(/-(\d+)\.png$/)[1] - +c.match(/-(\d+)\.png$/)[1]);
        let set = sets.find((s) => s.attributes.screenshotDisplayType === B.typ);
        if (!set) set = (await call('POST', '/v1/appScreenshotSets', { data: { type: 'appScreenshotSets', attributes: { screenshotDisplayType: B.typ }, relationships: { appStoreVersionExperimentTreatmentLocalization: rel('appStoreVersionExperimentTreatmentLocalizations', l.id) } } })).data;
        const gamla = await alla(`/v1/appScreenshotSets/${set.id}/appScreenshots`);
        // Apple fyller en ny variant med dagens skärmbilder (samma filnamn som våra), så varken antal eller namn
        // säger något: jämför md5 (sourceFileChecksum) med våra filer
        const md5 = (f) => crypto.createHash('md5').update(fs.readFileSync(path.join(mapp, f))).digest('hex');
        const namn = gamla.map((g) => g.attributes.sourceFileChecksum).sort().join(','), vara = filer.map(md5).sort().join(',');
        if (namn === vara && !process.argv.includes('--om')) { console.log(`  ✓ ${v} ${loc} ${B.typ}: ${gamla.length} bilder finns`); continue; }
        for (const g of gamla) await call('DELETE', `/v1/appScreenshots/${g.id}`);
        for (const f of filer) await laddaUpp('appScreenshots', { appScreenshotSet: rel('appScreenshotSets', set.id) }, path.join(mapp, f));
        console.log(`  ✓ ${v} ${loc} ${B.typ}: ${filer.length} bilder uppladdade`);
      }
    }
  }
}

if (cmd === 'starta') {
  const t = (await testen()).find((x) => x.attributes.name === TEST);
  if (!t) throw new Error('inget test – kör skapa först');
  console.log(`test ${t.id} ${t.attributes.state}`);
  // först: försök starta direkt (Apple skickar det till granskning och startar efter godkännandet)
  try {
    const r = await call('PATCH', `/v2/appStoreVersionExperiments/${t.id}`, { data: { type: 'appStoreVersionExperiments', id: t.id, attributes: { started: true } } });
    console.log(`✓ startat: ${r.data.attributes.state}`);
  } catch (e) {
    console.log(`(start direkt gick inte: ${e.message.slice(0, 400)})`);
    // redan inskickat eller under granskning: vänta på Apple, skicka inte in en gång till
    if (t.attributes.state !== 'PREPARE_FOR_SUBMISSION') { console.log(`väntar på Apple (${t.attributes.state}) – kör starta igen när testet är godkänt`); process.exit(0); }
    // annars: ett eget inskick med bara testet (rör inte appversionens inskick)
    const s = (await call('POST', '/v1/reviewSubmissions', { data: { type: 'reviewSubmissions', attributes: { platform: 'IOS' }, relationships: { app: rel('apps', APP) } } })).data;
    await call('POST', '/v1/reviewSubmissionItems', { data: { type: 'reviewSubmissionItems', relationships: { reviewSubmission: rel('reviewSubmissions', s.id), appStoreVersionExperimentV2: rel('appStoreVersionExperiments', t.id) } } });
    const r = await call('PATCH', `/v1/reviewSubmissions/${s.id}`, { data: { type: 'reviewSubmissions', id: s.id, attributes: { submitted: true } } });
    console.log(`✓ inskickat ${s.id}: ${r.data.attributes.state}`);
  }
}
