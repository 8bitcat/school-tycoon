// Listar alla svenska textnycklar som spelet översätter (t('…'), sim.T('…') och texterna i data.js/kop.js)
// och vilka som saknas i js/i18n-en.js.  node tools/i18n-lista.mjs [--saknas]
import fs from 'fs';
import { EN } from '../js/i18n-en.js';
import * as D from '../js/data.js';
import { PRODUCTS } from '../js/kop.js';
import { PREST } from '../js/meta.js';
import { EVENT, UPPDRAG } from '../js/handelse.js';
const keys = new Set();
for (const f of fs.readdirSync('js').filter((f) => f.endsWith('.js'))) {
  const s = fs.readFileSync('js/' + f, 'utf8');
  for (const m of s.matchAll(/\b(?:t|T)\(\s*'((?:[^'\\]|\\.)*)'/g)) keys.add(m[1].replace(/\\'/g, "'"));
  if (f === 'guide.js') for (const m of s.matchAll(/\btxt: '((?:[^'\\]|\\.)*)'/g)) keys.add(m[1].replace(/\\'/g, "'"));   // guidens steg
}
const add = (v) => { if (typeof v === 'string' && v) keys.add(v); };
for (const tab of [D.ROOMS, D.DECOR, D.ROLES, D.CONDITIONS, D.RESEARCH, PRODUCTS]) for (const o of Object.values(tab)) { add(o.name); add(o.desc); add(o.plural); }
for (const tr of D.TRAITS) { add(tr.name); add(tr.desc); }
for (const L of D.LEVELS) { add(L.name); add(L.intro); }
for (const v of Object.values(D.GOAL_TEXT)) add(v);
for (const tab of [D.SETS, D.PETS, D.WORLDS]) for (const o of Object.values(tab)) { add(o.name); add(o.desc); }
for (const v of Object.values(D.PET_HOW)) add(v);
for (const p of PREST) { add(p.name); add(p.txt); }
add(EVENT.name); for (const u of UPPDRAG) { add(u.txt); add(u.name); }
const list = [...keys].sort();
const miss = list.filter((k) => !(k in EN));
if (process.argv.includes('--saknas')) console.log(JSON.stringify(miss, null, 0).replace(/","/g, '",\n"'));
console.log(`${list.length} nycklar, ${miss.length} saknas på engelska`);
