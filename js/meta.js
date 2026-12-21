// Kunskapsön (1.4): det som gäller över alla skolor – samlingarna, skoldjuren, prestationerna, «Nytt»-märkena och
// Game Center. Sparas för sig (schooltycoon.meta), inte i skolornas sparfiler, så att «Börja om» aldrig tar något.
//   samlat: { decorKey: true }     saker som någon gång ställts ut (i vilken skola som helst)
//   sets:   { setId: true }        samlingar vars belöning är hämtad
//   pets:   { petId: true }        upplåsta skoldjur (eller köpet Skoldjurspaketet)
//   prest:  { grupp: steg }        hämtade prestationssteg (0–3)
//   sett:   { nyckel: true }       «Nytt»-märken som spelaren har tittat på
//   yards:  antal byggda lekplatser (alla skolor), cashMax: rikaste skolkassan
import { SETS, SET_ORDER, PETS, PET_ORDER, LEVELS, DECOR } from './data.js';
import { gcAchieve, gcScore } from './gamecenter.js';

const KEY = 'schooltycoon.meta';
const read = () => { try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch { return {}; } };
export const meta = Object.assign({ samlat: {}, sets: {}, pets: {}, prest: {}, sett: {}, yards: 0, cashMax: 0 }, read());
export function saveMeta() { try { localStorage.setItem(KEY, JSON.stringify(meta)); } catch { /* full eller privat */ } }

// ---------- «Nytt»-märken (E6) ----------
export const isNew = (k) => !meta.sett[k];
export function seen(k) { if (!meta.sett[k]) { meta.sett[k] = true; saveMeta(); } }

// ---------- samlingarna ----------
export function setProgress(id) {
  const S0 = SETS[id];
  if (S0.pets) return { have: S0.pets.filter((p) => meta.pets[p]).length, of: S0.pets.length };
  return { have: S0.items.filter((k) => meta.samlat[k]).length, of: S0.items.length };
}
export const setComplete = (id) => { const p = setProgress(id); return p.have >= p.of; };
export const setsDone = () => SET_ORDER.filter((id) => meta.sets[id]).length;
// en sak ställs ut: markera den som samlad → true om den var ny
export function collect(decoKey) {
  if (!DECOR[decoKey]?.set || meta.samlat[decoKey]) return false;
  meta.samlat[decoKey] = true; saveMeta();
  return true;
}
// statyn är gratis i Inred när samlingen är hämtad
export const statueOpen = (setId) => !!meta.sets[setId];

// ---------- skoldjuren ----------
export const petOwned = (id) => !!meta.pets[id];
export const petList = () => PET_ORDER.filter((id) => meta.pets[id]);
export function petUnlock(id) { if (meta.pets[id]) return false; meta.pets[id] = true; saveMeta(); return true; }

// ---------- räkna över alla skolor (läser sparfilerna, bara vid dagens slut och när rutan öppnas) ----------
export function totals(G) {
  const T = { a: 0, cured: 0, research: 0, stars: 0, studentsMax: 0, days: 0, onStars: 0, cash: meta.cashMax || 0 };
  LEVELS.forEach((L, i) => {
    const st = G.levelStars(i).filter(Boolean).length;
    T.stars += st; if (L.world === 'on') T.onStars += st;
    const s = G.sim?.S?.level === i && !G.sim.S.fritt ? G.sim.S : G.readSave(i);   // fritt bygge räknas inte
    if (!s) return;
    for (const term of s.stats?.terms || []) T.a += term.count?.A || 0;
    T.cured += s.stats?.cured || 0;
    T.research += s.research?.done?.length || 0;
    T.studentsMax = Math.max(T.studentsMax, s.stats?.studentsMax || 0, s.students?.length || 0);
    T.days += Math.max(0, (s.day || 1) - 1);
    T.cash = Math.max(T.cash, s.cash || 0);
  });
  T.yards = meta.yards || 0;
  T.sets = setsDone();
  T.pets = petList().length;
  T.best = G.basta?.()?.b || 0;
  return T;
}

// ---------- prestationerna (E5): 12 grupper × brons, silver, guld ----------
// kr = belöning per steg till skolan som spelas. gc: Game Center-id för brons och guld (app/gamecenter.json).
export const PREST = [
  { id: 'betyg', icon: 'grade_A', name: 'A-fabriken', txt: '{0} A-betyg totalt', v: (T) => T.a, steg: [25, 150, 500] },
  { id: 'elever', icon: 'student', name: 'Full skola', txt: '{0} elever samtidigt', v: (T) => T.studentsMax, steg: [30, 80, 150] },
  { id: 'botade', icon: 'heart', name: 'Elevhälsan', txt: 'Hjälp {0} elever med krämpor', v: (T) => T.cured, steg: [25, 150, 500] },
  { id: 'forskning', icon: 'flask', name: 'Forskarskolan', txt: '{0} färdiga forskningar', v: (T) => T.research, steg: [3, 10, 25] },
  { id: 'stjarnor', icon: 'star', name: 'Stjärnskolan', txt: '{0} stjärnor totalt', v: (T) => T.stars, steg: [5, 12, 21] },
  { id: 'kassa', icon: 'coin', name: 'Kassakungen', txt: '{0} kr i en skolkassa', v: (T) => T.cash, steg: [50000, 200000, 1000000] },
  { id: 'lek', icon: 'gift', name: 'Rastens hjälte', txt: 'Bygg {0} lekplatser', v: (T) => T.yards, steg: [3, 8, 15] },
  { id: 'samlingar', icon: 'album', name: 'Samlaren', txt: 'Klara {0} samlingar', v: (T) => T.sets, steg: [1, 2, 4] },
  { id: 'husdjur', icon: 'paw', name: 'Djurvännen', txt: '{0} skoldjur', v: (T) => T.pets, steg: [1, 2, 4] },
  { id: 'dagar', icon: 'calendar', name: 'Skolåret', txt: '{0} skoldagar', v: (T) => T.days, steg: [20, 100, 300] },
  { id: 'on', icon: 'island', name: 'Öns rektor', txt: '{0} stjärnor på Kunskapsön', v: (T) => T.onStars, steg: [1, 3, 6] },
  { id: 'toppskola', icon: 'trophy', name: 'Toppskolan', txt: 'Snittbetyg {0} på en termin', v: (T) => T.best, steg: [150, 175, 190], fmt: (n) => ({ 150: 'C', 175: 'B', 190: 'A-' })[n] || String(n) },
];
export const PREST_KR = [400, 1500, 5000];
export const STEG = ['brons', 'silver', 'guld'];
// hur långt gruppen har kommit: nått steg (0–3) och hämtat steg
export function prestLage(p, T) {
  const v = p.v(T);
  const natt = p.steg.filter((n) => v >= n).length;
  return { v, natt, hamtat: meta.prest[p.id] || 0, nasta: p.steg[natt] ?? null };
}
export const prestAttHamta = (T) => PREST.filter((p) => prestLage(p, T).natt > (meta.prest[p.id] || 0)).length;
// hämtar nästa steg → kr som ska läggas i skolkassan (0 om inget)
export function prestHamta(id, T) {
  const p = PREST.find((q) => q.id === id); if (!p) return 0;
  const l = prestLage(p, T);
  if (l.natt <= l.hamtat) return 0;
  const steg = l.hamtat;          // steget som hämtas nu (0 = brons)
  meta.prest[id] = steg + 1; saveMeta();
  return PREST_KR[steg];
}
// Game Center: brons (steg 1) och guld (steg 3) per grupp, med delvis procent; topplistorna
export function gcSync(T, G0 = null) {
  for (const p of PREST) {
    const v = p.v(T);
    gcAchieve(`schooltycoon.${p.id}_b`, Math.min(100, Math.floor(100 * v / p.steg[0])));
    gcAchieve(`schooltycoon.${p.id}_g`, Math.min(100, Math.floor(100 * v / p.steg[2])));
  }
  // Idrottsön (apprapporten 21 dec, s106): fyra prestationer utan steg, meta.gcx sätts i game.js när det händer
  const x = meta.gcx || {};
  if (x.dag) gcAchieve('schooltycoon.idrott_dag', 100);
  if (x.sim) gcAchieve('schooltycoon.idrott_sim', 100);
  if (x.guld) gcAchieve('schooltycoon.idrott_guld', 100);
  if (G0?.levelStars?.(8)?.filter(Boolean).length >= 3) gcAchieve('schooltycoon.olympia_3', 100);
  if (T.best > 0) gcScore('basta', T.best);
  if (T.a > 0) gcScore('atotalt', T.a);
  if (T.stars > 0) gcScore('stjarnor', T.stars);
}

// ---------- upplåsning av skoldjuren ----------
// → listan med djur som blev upplåsta nu
export function checkPets(G, T) {
  const nya = [];
  for (const id of PET_ORDER) {
    if (meta.pets[id]) continue;
    const h = PETS[id].how;
    const ok = h.t === 'starsTotal' ? T.stars >= h.n
      : h.t === 'setDone' ? SET_ORDER.some((s) => s !== 'djur' && meta.sets[s])
      : h.t === 'levelStar' ? G.levelStars(h.level).some(Boolean)
      : h.t === 'levelStars' ? G.levelStars(h.level).filter(Boolean).length >= h.n : false;
    if (ok && petUnlock(id)) nya.push(id);
  }
  return nya;
}
