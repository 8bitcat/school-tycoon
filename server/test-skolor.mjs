// Skolorna och topplistan (src/skolor.js) i Node, utan nät.   node server/test-skolor.mjs
import { SkolLogik, MIN_ELEVER } from './src/skolor.js';
import { minneslager } from './src/minne.js';
import crypto from 'node:crypto';

let fel = 0;
const check = (ok, what) => { console.log((ok ? 'OK   ' : 'FEL  ') + what); if (!ok) fel++; };
let tid = Date.UTC(2026, 11, 13, 12);
const pushar = [];
const skicka = async (env, token, m) => { pushar.push({ token, ...m }); return { status: 200, glom: false }; };
const lager = minneslager();
const logik = new SkolLogik(lager, { SPELNAMN: 'School Tycoon', STANDARDNAMN: 'Rektor', DEMO: '1', DEMO_KOD: 'SKLADEMA', DEMO_NAMN: 'Demo Rektor' }, () => tid, skicka);
let ipn = 0;
const post = async (vag, d) => { const r = await logik.svara(new Request('https://x' + vag, { method: 'POST', headers: { 'cf-connecting-ip': 'ip' + (ipn++ % 50) }, body: JSON.stringify(d) })); return { status: r.status, ...(await r.json()) }; };
const spelare = async (namn) => { const h = crypto.randomBytes(16).toString('hex'), r = await post('/van/ny', { hemlig: h, namn, sprak: 'sv' }); return { kod: r.kod, hemlig: h, namn }; };
const som = (s, d = {}) => ({ kod: s.kod, hemlig: s.hemlig, ...d });

const A = await spelare('Alva Krita 12'), B = await spelare('Bo Glob 40'), C = await spelare('Cecilia Uggla 77');
await post('/van/token', som(A, { token: 'a'.repeat(64), tz: -60 }));
await post('/van/token', som(B, { token: 'b'.repeat(64), tz: -60 }));
await post('/van/lagg', som(A, { van: B.kod }));

let a = await post('/van/lage', som(A, { skola: { s: 0, b: 160, e: 14, t: 2 } }));
let b = await post('/van/lage', som(B, { skola: { s: 1, b: 170, e: 20, t: 3 } }));
await post('/van/lage', som(C, { skola: { s: 4, b: 190, e: 6, t: 1 } }));
a = await post('/van/lage', som(A));
check(a.ok && a.vanner.find((v) => v.kod === B.kod)?.skola?.b === 170, 'vännens skola följer med i vanner');
check(a.jag?.skola?.b === 160 && a.jag.plats === 2, `min skola och plats (${a.jag?.plats})`);
const kods = a.topp.map((x) => x.kod);
check(kods.indexOf(B.kod) < kods.indexOf(A.kod) && kods.includes('SKLADEMA'), 'världslistan i betygsordning, demovännen finns med');
check(!kods.includes(C.kod), `skola med färre än ${MIN_ELEVER} elever kommer inte in i världslistan`);
check(a.topp.find((x) => x.kod === B.kod)?.van === true, 'vänner markeras i världslistan');

// A går om B → B får en push
pushar.length = 0;
a = await post('/van/lage', som(A, { skola: { s: 0, b: 175, e: 15, t: 3 } }));
check(pushar.length === 1 && pushar[0].token === 'b'.repeat(64) && /gick om dig/.test(pushar[0].body) && pushar[0].data?.typ === 'forbi', 'den man går om får en push');
check(a.jag.plats === 1 && a.topp[0].kod === A.kod, `ny plats ${a.jag.plats}`);
pushar.length = 0;
await post('/van/lage', som(B, { skola: { s: 1, b: 180, e: 20, t: 4 } }));
await post('/van/lage', som(A, { skola: { s: 0, b: 185, e: 15, t: 4 } }));
check(pushar.filter((p) => p.token === 'b'.repeat(64)).length === 0, 'högst en förbi-push per vän och halvdygn');
check(pushar.some((p) => p.token === 'a'.repeat(64)), 'B som går om A ger A en push');

// dold syns inte för främlingar; blockering döljer
await post('/van/dold', som(B, { dold: true }));
let c = await post('/van/lage', som(C));
check(!c.topp.some((x) => x.kod === B.kod), 'dold spelare syns inte för främlingar');
a = await post('/van/lage', som(A));
check(a.topp.some((x) => x.kod === B.kod), 'men för sina vänner');
await post('/van/dold', som(B, { dold: false }));
await post('/van/blockera', som(C, { van: A.kod }));
c = await post('/van/lage', som(C));
a = await post('/van/lage', som(A));
check(!c.topp.some((x) => x.kod === A.kod) && !a.topp.some((x) => x.kod === C.kod), 'blockerade syns inte åt något håll');

// trasig skola ignoreras, glöm tar bort ur listan
await post('/van/lage', som(A, { skola: { s: 'x', b: 999 } }));
a = await post('/van/lage', som(A));
check(a.jag.skola.b === 185, 'trasig skola ändrar inget');
await post('/van/glom', som(B));
a = await post('/van/lage', som(A));
check(!a.topp.some((x) => x.kod === B.kod) && !a.vanner.some((v) => v.kod === B.kod), 'glömd spelare försvinner ur listorna');
// veckoligan (s5): kompisarna, bästa terminen i veckan, förra veckans plats
{
  const { veckaId } = await import('./src/skolor.js');
  check(veckaId(Date.UTC(2026, 11, 17)) === '2026-W51' && veckaId(Date.UTC(2027, 0, 1)) === '2026-W53' && veckaId(Date.UTC(2026, 0, 1)) === '2026-W01', 'veckonumren (ISO)');
  const D = await spelare('Dan Raket 21'), E = await spelare('Eva Nova 33');
  await post('/van/lagg', som(D, { van: E.kod }));
  const w = veckaId(tid);
  await post('/van/lage', som(D, { vecka: { s: 0, b: 150, e: 12, t: 2, w } }));
  await post('/van/lage', som(D, { vecka: { s: 0, b: 140, e: 12, t: 3, w } }));      // sämre: räknas inte
  await post('/van/lage', som(E, { vecka: { s: 1, b: 170, e: 15, t: 5, w } }));
  await post('/van/lage', som(E, { vecka: { s: 1, b: 199, e: 15, t: 6, w: '2020-W01' } }));   // fel vecka: ignoreras
  let d = await post('/van/lage', som(D));
  check(d.liga?.w === w && d.liga.jag?.b === 150 && d.liga.slut > 0, 'veckans bästa termin sparas, en sämre ersätter den inte');
  check(d.vanner.find((x) => x.kod === E.kod)?.vecka?.b === 170, 'kompisens vecka följer med, fel vecka ignoreras');
  check(d.liga.forra === null, 'ingen förra vecka än');
  tid += 7 * 864e5;
  d = await post('/van/lage', som(D));
  let e = await post('/van/lage', som(E));
  check(d.liga.jag === null && d.vanner.find((x) => x.kod === E.kod)?.vecka === null, 'listan nollas nästa vecka');
  check(e.liga.forra && d.liga.forra && e.liga.forra.plats < d.liga.forra.plats && e.liga.forra.av === d.liga.forra.av && e.liga.forra.av >= 2 && e.liga.forra.av <= 10, `förra veckans plats i gruppen: E före D (${JSON.stringify(e.liga.forra)} / ${JSON.stringify(d.liga.forra)})`);
  const dPlats = d.liga.forra.plats;
  await post('/van/lage', som(E, { vecka: { s: 1, b: 120, e: 15, t: 7, w: veckaId(tid) } }));
  d = await post('/van/lage', som(D));
  check(d.liga.forra?.plats === dPlats && d.vanner.find((x) => x.kod === E.kod)?.vecka?.b === 120, 'förra veckan står kvar när kompisen spelat den nya veckan');
  // världsligan (s101): tio i gruppen, datorrektorer på de tomma platserna, samma för alla, grupp två för den elfte
  check(d.liga.grupp?.length === 10 && d.liga.grupp.filter((x) => x.jag).length === 1 && d.liga.grupp.some((x) => x.bot), `gruppen har tio, jag en gång och datorrektorer (${d.liga.grupp?.length})`);
  e = await post('/van/lage', som(E));
  check(JSON.stringify(e.liga.grupp.filter((x) => x.bot)) === JSON.stringify(d.liga.grupp.filter((x) => x.bot)) && e.liga.grupp.some((x) => x.kod === D.kod), 'samma grupp och samma datorrektorer för båda');
  const tidig = d.liga.grupp.filter((x) => x.bot && x.skola).length;
  tid += 5 * 864e5;
  d = await post('/van/lage', som(D));
  check(d.liga.grupp.filter((x) => x.bot && x.skola).length >= tidig && d.liga.grupp.filter((x) => x.bot).every((x) => x.skola && x.skola.b >= 94 && x.skola.b <= 183), 'datorrektorerna får resultat under veckan');
  const nya = []; for (let i = 0; i < 11; i++) nya.push(await spelare('Ny ' + i));
  let sista = null; for (const x of nya) sista = await post('/van/lage', som(x));
  const forsta = await post('/van/lage', som(nya[0]));
  check(!sista.liga.grupp.some((x) => x.kod === nya[0].kod) && forsta.liga.grupp.filter((x) => !x.bot).length <= 10, 'den elfte nya hamnar i en ny grupp');
}
console.log(fel ? `${fel} FEL` : 'alla kontroller ok');
process.exit(fel ? 1 : 0);
