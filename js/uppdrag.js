// Rektorns dagliga uppdrag (apprapporten 17 dec, s1): tre små uppdrag varje dag med belöning i kr, så att
// dagsuppdraget från händelsen «Kunskapsön öppnar» (js/handelse.js) fortsätter efter händelsen.
// Uppdragen väljs efter kalenderdagen bland dem som passar skolan och mäts som skillnad i skolans siffror sedan
// uppdraget började. Byter spelaren skola mäts det som inte är klart om från den nya skolan.
import { meta, saveMeta } from './meta.js';

const DAG = 864e5;
const dagNr = (ms) => Math.floor((ms - new Date(ms).getTimezoneOffset() * 6e4) / DAG);

// k = skolans läge: { deco, rooms, staff, vending, pets, culture, lab }
export const RUPP = [
  { id: 'bota', txt: 'Hjälp {0} elever med krämpor', n: 3, icon: 'heart', v: (S) => S.stats?.cured || 0 },
  { id: 'dagar', txt: 'Spela {0} skoldagar', n: 2, icon: 'calendar', v: (S) => S.day || 0 },
  { id: 'inred', txt: 'Ställ ut {0} saker i Inred', n: 3, icon: 'heart', v: (S, k) => k.deco },
  { id: 'automat', txt: 'Sälj snacks för {0} kr', n: 100, icon: 'coin', v: (S) => S.stats?.vend || 0, krav: (k) => k.vending },
  { id: 'rum', txt: 'Bygg {0} rum', n: 1, icon: 'hammer', v: (S, k) => k.rooms },
  { id: 'anstall', txt: 'Anställ {0} personal', n: 1, icon: 'teacher', v: (S, k) => k.staff },
  { id: 'klappa', txt: 'Klappa skoldjuren {0} gånger', n: 5, icon: 'paw', v: (S) => S.stats?.petted || 0, krav: (k) => k.pets },
  { id: 'kultur', txt: '{0} besök i Musik- eller Bildsalen', n: 6, icon: 'music', v: (S) => S.stats?.culture || 0, krav: (k) => k.culture },
  { id: 'forska', txt: 'Forska fram {0} sak', n: 1, icon: 'flask', v: (S) => S.research?.done?.length || 0, krav: (k) => k.lab },
];
const BAS_KR = [300, 500, 800];
export const rektorKr = (i, S) => Math.round(BAS_KR[i] * (1 + (S?.level || 0) * 0.5) / 50) * 50;

function dagens(S, k, now) {
  const d = dagNr(now);
  let R = meta.rupp;
  if (!R || R.d !== d) {
    const ok = RUPP.filter((u) => !u.krav || u.krav(k));
    const start = (d * 3) % ok.length, val = [];
    for (let i = 0; val.length < 3 && i < ok.length; i++) val.push(ok[(start + i) % ok.length]);
    R = meta.rupp = { d, lvl: S.level, lista: val.map((u) => ({ id: u.id, bas: u.v(S, k), klar: false, tagen: false })) };
    saveMeta();
  } else if (R.lvl !== S.level) {   // en annan skola: det som inte är klart mäts om härifrån
    for (const x of R.lista) if (!x.klar) { const u = RUPP.find((q) => q.id === x.id); x.bas = u ? u.v(S, k) : 0; }
    R.lvl = S.level; saveMeta();
  }
  return R;
}

// → [{ u, have, n, klar, tagen, kr }]
export function rektorUppdrag(S, k, now = Date.now()) {
  if (!S || S.fritt) return [];
  const R = dagens(S, k, now);
  let andrat = false;
  const ut = R.lista.map((x, i) => {
    const u = RUPP.find((q) => q.id === x.id) || RUPP[0];
    const have = Math.max(0, u.v(S, k) - x.bas);
    if (!x.klar && have >= u.n) { x.klar = true; andrat = true; }
    return { u, have: Math.min(have, u.n), n: u.n, klar: x.klar, tagen: x.tagen, kr: rektorKr(i, S) };
  });
  if (andrat) saveMeta();
  return ut;
}
export const rektorAttHamta = (S, k, now = Date.now()) => rektorUppdrag(S, k, now).filter((x) => x.klar && !x.tagen).length;
export function hamtaRektor(i, S) {
  const x = meta.rupp?.lista?.[i];
  if (!x || !x.klar || x.tagen) return 0;
  x.tagen = true; saveMeta();
  return rektorKr(i, S);
}
