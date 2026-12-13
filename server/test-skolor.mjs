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
console.log(fel ? `${fel} FEL` : 'alla kontroller ok');
process.exit(fel ? 1 : 0);
