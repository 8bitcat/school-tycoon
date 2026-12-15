// Kollar språkfilerna js/i18n/<id>.js och butikstexterna app/appstore-<id>.md (svenska och engelska är källan).
// Samma kontroll som Burger Tycoon (tools/i18n-sprak.mjs), utan burgarnamnen.
//   node tools/i18n-sprak.mjs            alla språk
//   node tools/i18n-sprak.mjs de fr      bara de här
// Fel (exit 1): saknad nyckel, platshållare som inte stämmer, tecken som pixeltypsnittet saknar, saknade köptexter,
// butikstext över Apples gränser. Varning: korta texter som blivit mycket längre än engelskan (knappar och rutor).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { EN } from '../js/i18n-en.js';
import { SMALL, BIG } from '../js/core/floor-pix.js';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const IDS = ['de', 'fr', 'es', 'it', 'pt', 'nl', 'nb', 'da', 'fi', 'pl', 'tr', 'id', 'cs'];
// samma omvandling som floor-pix.js norm(): versaler och typografiska tecken
const ALIAS = { '’': "'", '‘': "'", '´': "'", '“': '"', '”': '"', '„': '"', '«': '"', '»': '"', '–': '-', '—': '-', ' ': ' ', ' ': ' ' };
const norm = (s) => String(s).replace(/…/g, '...').toUpperCase().replace(/[’‘´“”„«»–—  ]/g, (c) => ALIAS[c]);
const missing = (s) => [...norm(String(s).replace(/\{\d\}/g, ''))].filter((ch) => ch !== ' ' && ch !== '\n' && (!SMALL[ch] || !BIG[ch]));
const ph = (s) => (String(s).match(/\{\d\}/g) || []).sort().join('');
const LIM = { Name: 30, Subtitle: 30, 'Promotional Text': 170, Description: 4000, Keywords: 100 };
const IAP = JSON.parse(fs.readFileSync(path.join(ROOT, 'app/store/iap-sprak/iap-en.json'), 'utf8'));

const ids = process.argv.slice(2).length ? process.argv.slice(2) : IDS;
let fel = 0;
const err = (id, s) => { fel++; console.log(`  FEL ${id}: ${s}`); };
for (const id of ids) {
  console.log(`\n${id}`);
  const f = path.join(ROOT, 'js/i18n', id + '.js');
  if (!fs.existsSync(f)) err(id, 'js/i18n/' + id + '.js saknas');
  else {
    const P = (await import(pathToFileURL(f).href + '?t=' + Date.now())).default || {};
    const T = P.t || {};
    const bad = new Set();
    let longer = 0;
    for (const k of Object.keys(EN)) {
      const v = T[k];
      if (typeof v !== 'string' || !v.trim()) { err(id, `saknar ${JSON.stringify(k)}`); continue; }
      if (ph(v) !== ph(EN[k])) err(id, `platshållare ${JSON.stringify(k)} → ${JSON.stringify(v)}`);
      missing(v).forEach((ch) => bad.add(ch));
      const e = EN[k].replace(/\{\d\}/g, 'xx').length, l = v.replace(/\{\d\}/g, 'xx').length;
      if (e <= 24 && l > Math.max(e * 1.5, e + 6)) { longer++; if (longer <= 15) console.log(`  lång: ${JSON.stringify(EN[k])} → ${JSON.stringify(v)}`); }
    }
    for (const k of Object.keys(T)) if (!(k in EN)) console.log(`  överflödig nyckel ${JSON.stringify(k)}`);
    if (bad.size) err(id, `tecken som pixeltypsnittet saknar: ${[...bad].map((c) => `«${c}» U+${c.codePointAt(0).toString(16).toUpperCase()}`).join(' ')}`);
    console.log(`  ${Object.keys(T).length} texter${longer ? `, ${longer} långa` : ''}`);
  }
  const iapF = path.join(ROOT, 'app/store/iap-sprak', `iap-${id}.json`);
  if (!fs.existsSync(iapF)) err(id, `app/store/iap-sprak/iap-${id}.json saknas`);
  else {
    const J = JSON.parse(fs.readFileSync(iapF, 'utf8'));
    for (const k of Object.keys(IAP)) {
      const [n, d] = J[k] || [];
      if (!n || !d) err(id, `köpet ${k} saknar namn eller text`);
      else { if (n.length > 30) err(id, `köpet ${k}: namnet är ${n.length} tecken (högst 30)`); if (d.length > 45) err(id, `köpet ${k}: texten är ${d.length} tecken (högst 45)`); }
    }
  }
  const mdF = path.join(ROOT, 'app', `appstore-${id}.md`);
  if (!fs.existsSync(mdF)) { err(id, `app/appstore-${id}.md saknas`); continue; }
  const MD = fs.readFileSync(mdF, 'utf8').replace(/\r\n/g, '\n');
  for (const [rub, max] of Object.entries(LIM)) {
    const m = MD.match(new RegExp(`\\*\\*${rub}\\*\\*[^\\n]*\\n\`\`\`\\n([\\s\\S]*?)\\n\`\`\``));
    if (!m) { err(id, `butikstexten saknar **${rub}**`); continue; }
    const v = m[1].trim();
    if (v.length > max) err(id, `${rub} är ${v.length} tecken (högst ${max})`);
    if (rub === 'Keywords' && /,\s/.test(v)) err(id, 'Keywords: inga mellanslag efter kommatecken');
  }
}
console.log(fel ? `\n${fel} fel` : '\nSPRÅKEN GODKÄNDA');
process.exit(fel ? 1 : 0);
