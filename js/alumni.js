// ALUMNIVÄGGEN (apprapporten 17 dec, s6): elever som slutar med A kommer tillbaka som vuxna med ett yrke och hänger
// på väggen under Mål → Alumner. 20 yrken att samla (gemensamt för alla skolor, i meta.alumni), alla 20 ger en belöning.
//   meta.alumni = { <yrke>: { n: namn, l: skolans nummer, d: tid } }, meta.alumniKlar = true när belöningen är hämtad
import { meta, saveMeta } from './meta.js';

export const YRKEN = [
  { id: 'lakare', namn: 'Läkare', sprite: 'nurse', icon: 'room_nurse' },
  { id: 'astronaut', namn: 'Astronaut', sprite: 'researcher', icon: 'rocket' },
  { id: 'forskare', namn: 'Forskare', sprite: 'researcher', icon: 'flask' },
  { id: 'musiker', namn: 'Musiker', sprite: 'teacher_02', icon: 'music' },
  { id: 'konstnar', namn: 'Konstnär', sprite: 'teacher_03', icon: 'room_art' },
  { id: 'forfattare', namn: 'Författare', sprite: 'teacher_04', icon: 'book' },
  { id: 'kock', namn: 'Kock', sprite: 'lunch_lady', icon: 'room_cafe' },
  { id: 'veterinar', namn: 'Veterinär', sprite: 'nurse', icon: 'paw' },
  { id: 'larare', namn: 'Lärare', sprite: 'teacher_01', icon: 'teacher' },
  { id: 'rektor', namn: 'Rektor', sprite: 'principal', icon: 'room_principal' },
  { id: 'idrott', namn: 'Idrottsstjärna', sprite: 'teacher_05', icon: 'medal' },
  { id: 'astronom', namn: 'Astronom', sprite: 'professor_01', icon: 'room_observatory' },
  { id: 'spel', namn: 'Spelutvecklare', sprite: 'teacher_06', icon: 'games' },
  { id: 'arkitekt', namn: 'Arkitekt', sprite: 'counselor', icon: 'hammer' },
  { id: 'psykolog', namn: 'Psykolog', sprite: 'psychologist', icon: 'room_psych' },
  { id: 'bank', namn: 'Bankdirektör', sprite: 'principal', icon: 'coin' },
  { id: 'upptackare', namn: 'Upptäcktsresande', sprite: 'janitor', icon: 'island' },
  { id: 'brandman', namn: 'Brandman', sprite: 'janitor', icon: 'fire' },
  { id: 'nobel', namn: 'Nobelpristagare', sprite: 'professor_02', icon: 'trophy' },
  { id: 'film', namn: 'Filmstjärna', sprite: 'teacher_02', icon: 'star' },
];
export const ALUMNI_KR = 10000;
export const alumniAntal = () => YRKEN.filter((y) => meta.alumni?.[y.id]).length;
export const alumniAttHamta = () => alumniAntal() >= YRKEN.length && !meta.alumniKlar;

// namnen på elever som slutade med A → [{ n, yrke }] för de nya på väggen (ett yrke var, slumpat bland de som saknas)
export function nyaAlumner(namn, level, rnd = Math.random) {
  meta.alumni ||= {};
  const ut = [];
  for (const n of namn) {
    const saknas = YRKEN.filter((y) => !meta.alumni[y.id]);
    if (!saknas.length) break;
    const y = saknas[(rnd() * saknas.length) | 0];
    meta.alumni[y.id] = { n, l: level, d: Date.now() };
    ut.push({ n, yrke: y });
  }
  if (ut.length) saveMeta();
  return ut;
}
