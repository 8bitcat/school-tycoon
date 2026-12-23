// Grafiken (Fables pixlar i assets/): manifest-a.json (golv, väggar, möbler) och manifest-b.json (figurer, ikoner,
// menyer). Saknas en bild ritas en enkel reserv, så att spelet alltid går att köra.
const A = { floors: {}, walls: {}, objects: {}, chars: {}, icons: {}, ui: {}, emotes: {}, yard: {}, street: {}, ready: false };
const img = (src) => new Promise((res) => { const i = new Image(); i.onload = () => res(i); i.onerror = () => res(null); i.src = src; });
async function json(src) { try { const r = await fetch(src, { cache: 'no-cache' }); return (r.ok || r.status === 0) ? await r.json() : null; } catch { return null; } }

export async function loadAssets() {
  const [ma, mb, mc, md, me] = await Promise.all([json('assets/manifest-a.json'), json('assets/manifest-b.json'), json('assets/manifest-c.json'), json('assets/manifest-d.json'), json('assets/manifest-e.json')]);
  const jobs = [];
  const take = (group, key, v) => {
    const file = typeof v === 'string' ? v : v.file;
    const meta = typeof v === 'string' ? {} : { ...v };
    const frames = meta.frames || null;
    jobs.push(img('assets/' + file).then((i) => { A[group][key] = { ...meta, img: i }; }));
    if (frames) jobs.push(Promise.all(frames.map((f) => img('assets/' + f))).then((list) => { A[group][key + '#frames'] = list.filter(Boolean); }));
  };
  for (const m of [ma, mb, mc, md, me]) {   // d: Kunskapsön (1.4), e: skoluniformerna (omritningen)
    if (!m) continue;
    for (const g of ['floors', 'walls', 'objects', 'chars', 'icons', 'ui', 'emotes', 'yard', 'street']) for (const [k, v] of Object.entries(m[g] || {})) take(g, k, v);
  }
  await Promise.all(jobs);
  A.ready = true;
  return A;
}
export const assets = A;

// golv: variant a/b/c efter rutans läge (fast mönster)
export function floorImg(name, x, y) {
  const h = ((x * 73856093) ^ (y * 19349663)) >>> 0;
  const vs = ['_a', '_b', '_c'].map((s) => A.floors[name + s]).filter((v) => v && v.img);
  if (!vs.length) return null;
  // a är vanligast
  const r = h % 10;
  return (r < 7 || vs.length === 1 ? vs[0] : r < 9 || vs.length === 2 ? vs[1] : vs[2]).img;
}
export const wallImg = (name) => A.walls[name]?.img || null;
export const objDef = (key) => A.objects[key] || null;
export function objImg(key, t = 0) {
  const fr = A.objects[key + '#frames'];
  if (fr && fr.length) return fr[Math.floor(t * 3) % fr.length];
  return A.objects[key]?.img || null;
}
export const charImg = (name) => A.chars[name]?.img || null;
export const iconImg = (name) => A.icons[name]?.img || null;
export const uiImg = (name) => A.ui[name]?.img || null;
export const uiDef = (name) => A.ui[name] || null;
// emotes (pratbubblornas och huvudenas småikoner) och skolgårdens lekredskap (manifest-c.json, Fable)
export function emoteImg(name, t = 0, fps = 6) {
  const fr = A.emotes[name + '#frames'];
  if (fr && fr.length) return fr[Math.floor(t * fps) % fr.length];
  return A.emotes[name]?.img || null;
}
export const emoteFrames = (name) => A.emotes[name + '#frames'] || (A.emotes[name]?.img ? [A.emotes[name].img] : []);
export const yardImg = (name) => A.yard[name]?.img || null;
// figurernas cellhöjd: barnen 24, tonåringar 28, studenter och professorer 30
export const cellH = (sprite) => (/^(uni|professor)_/.test(sprite || '') ? 30 : /^teen_/.test(sprite || '') ? 28 : /^pet_/.test(sprite || '') ? 16 : 24);
export const streetImg = (name) => A.street[name]?.img || null;   // gatan: bussen, cyklarna, hållplatsen (Fable)
