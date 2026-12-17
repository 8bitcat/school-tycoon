// Lägger in nya texter i alla språkfiler på en gång (apprapportens 46 delar, 17 dec).
//   node tools/lagg-texter.mjs <fil.json>
// fil.json: { "Svensk text": { "en": "…", "de": "…", "fr": "…", … alla 13 språk i tools/i18n-sprak.mjs } }
// En nyckel som redan finns i en fil hoppas över. Kör sedan node tools/i18n-sprak.mjs.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const IDS = ['de', 'fr', 'es', 'it', 'pt', 'nl', 'nb', 'da', 'fi', 'pl', 'tr', 'id', 'cs'];
const src = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const q = (s) => JSON.stringify(s);
let fel = 0;

// engelskan: 'Svensk': 'English', före sista '};'
{
  const f = path.join(ROOT, 'js/i18n-en.js');
  let s = fs.readFileSync(f, 'utf8');
  const nya = Object.entries(src).filter(([k]) => !s.includes(`  ${q(k)}:`) && !s.includes(`  '${k.replace(/'/g, "\\'")}':`));
  for (const [k, v] of nya) if (!v.en) { console.log('FEL saknar en: ' + k); fel++; }
  if (nya.length) {
    const i = s.lastIndexOf('};');
    s = s.slice(0, i) + nya.map(([k, v]) => `  ${q(k)}: ${q(v.en)},\n`).join('') + s.slice(i);
    fs.writeFileSync(f, s);
  }
  console.log(`en: ${nya.length} nya`);
}
for (const id of IDS) {
  const f = path.join(ROOT, 'js/i18n', id + '.js');
  let s = fs.readFileSync(f, 'utf8');
  const nya = Object.entries(src).filter(([k]) => !s.includes(`${q(k)}:`));
  for (const [k, v] of nya) if (!v[id]) { console.log(`FEL saknar ${id}: ${k}`); fel++; }
  if (nya.length) {
    const i = s.lastIndexOf('  },');
    s = s.slice(0, i) + nya.map(([k, v]) => `    ${q(k)}: ${q(v[id] || v.en)},\n`).join('') + s.slice(i);
    fs.writeFileSync(f, s);
  }
  console.log(`${id}: ${nya.length} nya`);
}
process.exit(fel ? 1 : 0);
