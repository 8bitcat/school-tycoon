// School Tycoon – start. En canvas i enhetens egna pixlar. Gränssnittet ritas i UI-pixlar med en HELTALSSKALA
// (aldrig bråkskala, aldrig suddigt) så att UI-höjden blir ca 225–250 pixlar och bredden minst ~470 (iPad: annars blir knappraden för trång); skolan ritas med samma skala × zoom.
// Scenerna: start → skolkartan → spelet. Ovanpå ligger rutorna i menus.js.
import { ui, text as uiText, tw, fmt } from './ui.js';
import { loadAssets } from './assets.js';
import { unlockAudio, play } from './sound.js';
import { t, LANG } from './i18n.js';
import { LEVELS } from './data.js';
import { newSave, makeSim, bortaKr } from './sim.js';
import { makeGame } from './game.js';
import { makeMenus, makeStart, makeMap } from './menus.js';
import { VERSION, STATS_APP } from './config.js';
import { startaAppuppdatering } from './appupdate.js';
import { happyMoment } from './rate.js';
import { bindSave, claimPendingCash, owns, PRODUCTS } from './kop.js';
import { startShop, forSale, setKopFran } from './shop.js';
import { startNotify } from './notify.js';
import { buildRoom, placeDecor, rensaForTomt, TOMT_MAX, TOMT_W } from './world.js';
import { startMoln, molnSpara, molnHamtad } from './moln.js';
import { makeVanner } from './vanner.js';
import { SERVER } from './notify.js';
import { makeTavla } from './tavla.js';
import { meta, saveMeta, petList, totals, checkPets, gcSync } from './meta.js';
import { PETS, WORLDS } from './data.js';
import { startEvent } from './handelse.js';
import { gcLogin } from './gamecenter.js';
import { makeGuide } from './guide.js';

startaAppuppdatering();   // tidigt: Capgo vill ha notifyAppReady inom 15 s

const canvas = document.getElementById('game');
const ctx = canvas.getContext('2d', { alpha: false });
let S = 4, dpr = 1;
const probe = document.createElement('div');
probe.style.cssText = 'position:fixed;left:0;top:0;width:0;height:0;visibility:hidden;padding-left:env(safe-area-inset-left);padding-right:env(safe-area-inset-right);padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)';
document.body.appendChild(probe);
function resize() {
  dpr = window.devicePixelRatio || 1;
  const cw = Math.round(window.innerWidth * dpr), ch = Math.round(window.innerHeight * dpr);
  canvas.width = cw; canvas.height = ch;
  canvas.style.width = window.innerWidth + 'px'; canvas.style.height = window.innerHeight + 'px';
  S = Math.max(1, Math.floor(Math.min(ch / 225, cw / 470)));
  ui.S = S; ui.W = Math.floor(cw / S); ui.H = Math.floor(ch / S);
  const m = safeInset(), b = safeBottom();
  lastSafe = m + ':' + b;
  ui.safeL = ui.safeR = Math.ceil(m * dpr / S);
  ui.safeB = Math.ceil(b * dpr / S);
  G.scene?.onResize?.();
}
// Kameraön/notchen i liggande läge (TestFlight 13 dec: «Menyn ligger under den svarta rutan»). Marginalen läggs på
// BÅDA sidor, eftersom ön hamnar till vänster eller höger beroende på hur telefonen vänds. WKWebView ger ibland
// env(safe-area-inset-*) = 0 de första bildrutorna – därför mäts den om varje halvsekund, och i appen på en smal
// iPhone (bredd/höjd > 1,9) antas minst 50 pt om värdet ändå är 0.
let lastSafe = -1;
function safeInset() {
  const cs = getComputedStyle(probe);
  let m = Math.max(parseFloat(cs.paddingLeft) || 0, parseFloat(cs.paddingRight) || 0);
  const native = !!window.Capacitor?.isNativePlatform?.();
  if (!m && native && window.innerWidth / window.innerHeight > 1.9) m = 50;
  return m;
}
// hemlinjen längst ner (apprapporten 17 dec: knappraden låg i hemlinjens zon) – 21 pt i liggande läge på iPhone med Face ID
function safeBottom() {
  let b = parseFloat(getComputedStyle(probe).paddingBottom) || 0;
  if (!b && window.Capacitor?.isNativePlatform?.() && window.innerWidth / window.innerHeight > 1.9) b = 21;
  return b;
}
setInterval(() => { if (safeInset() + ':' + safeBottom() !== lastSafe) resize(); }, 500);

// ---------- sparningar ----------
const PROG = 'schooltycoon.prog';
const saveKey = (i) => 'schooltycoon.save.' + LEVELS[i].id;
// fritt bygge (apprapporten 17 dec, s3): en egen sparfil per skola, utan mål och stjärnor
const frittKey = (i) => 'schooltycoon.save.fritt.' + LEVELS[i].id;
export const FRITT_KASSA = 1000000;
const readJSON = (k, d) => { try { return JSON.parse(localStorage.getItem(k) || 'null') ?? d; } catch { return d; } };
const writeJSON = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* full eller privat */ } };
const prog = readJSON(PROG, { stars: {}, last: null, days: [] });

const G = {
  scene: null, sim: null, game: null, menus: null, sceneName: null, prevScene: null,
  st8(h) { try { window.stats8?.h(h); } catch { /* ingen statistik */ } },
  lastLevel: () => prog.last,
  levelStars: (i) => prog.stars[LEVELS[i].id] || [false, false, false],
  // Kunskapsön (världen 'on') öppnas också med köpet Kunskapsön
  levelOpen: (i) => i === 0 || G.levelStars(i - 1).some(Boolean) || (LEVELS[i].world && WORLDS.find((x) => x.id === LEVELS[i].world)?.iap && owns(WORLDS.find((x) => x.id === LEVELS[i].world).iap)),
  readSave: (i) => readJSON(saveKey(i), null),
  hasSave: (i) => !!localStorage.getItem(saveKey(i)),
  hasFritt: (i) => !!localStorage.getItem(frittKey(i)),
  frittOpen: () => LEVELS.some((L, i) => G.levelStars(i).some(Boolean)),
  // köpt kassa under fritt bygge läggs undan och hamnar i den vanliga skolan (claimPendingCash i playLevel)
  activeSave: () => G.sim?.S?.fritt ? null : G.sim?.S || (prog.last !== null ? readJSON(saveKey(prog.last), null) : null),
  persist() {
    if (!G.sim) return;
    const s = G.sim.serialize();
    s.sparad = Date.now();
    if (s.fritt) { writeJSON(frittKey(s.level), s); return; }   // fritt bygge rör inte stjärnorna eller senaste skolan
    writeJSON(saveKey(s.level), s);
    prog.stars[LEVELS[s.level].id] = s.stars.slice();
    prog.last = s.level;
    writeJSON(PROG, prog);
    molnSpara();   // iCloud (s107)
  },
  // Utöka tomten (s103): betala, städa där tillbyggnaden hamnar, spara och ladda skolan igen med den större byggnaden
  tomtKop(pris) {
    const S0 = G.sim?.S;
    if (!S0 || S0.cash < pris || (S0.tomt || 0) >= TOMT_MAX) return false;
    const s = G.sim.serialize();
    s.cash -= pris; s.tomt = (s.tomt || 0) + 1;
    const tillbaka = rensaForTomt(s.world, LEVELS[s.level], s.tomt);
    s.cash += tillbaka;
    s.sparad = Date.now();
    writeJSON(s.fritt ? frittKey(s.level) : saveKey(s.level), s);
    G.st8('tomt_kop');
    G.sim = null;
    G.playLevel(s.level, false, !!s.fritt);
    const w = G.sim.w;
    G.game.centerOn(w.bx + w.bw - (TOMT_W >> 1), w.by + (w.bh >> 1));
    G.game.toast(t('Grannens tomt är din! Skolan är {0} rutor bredare.', TOMT_W) + (tillbaka ? ' ' + t('{0} kr tillbaka för lekplatsen som stod där.', fmt(tillbaka)) : ''), 5);
    play('fanfare');
    return true;
  },
  // spelaren vill spela: senaste skolan, annars den första
  play() { G.playLevel(prog.last ?? 0); },
  playLevel(i, fresh = false, fritt = false) {
    if (!G.levelOpen(i)) return;
    if (G.sim) G.persist();
    const g0 = fresh && !fritt ? readJSON(saveKey(i), null) : null;
    let s = fresh ? null : readJSON(fritt ? frittKey(i) : saveKey(i), null);
    const sparad = s?.sparad || 0;
    if (fritt && (!s || s.v !== 1)) { s = newSave(i); s.fritt = true; s.cash = FRITT_KASSA; s.introShown = true; G.st8('fritt_start'); }
    if (!s || s.v !== 1) { s = newSave(i); if (g0?.v === 1 && g0.malv !== 2) delete s.malv; claimPendingCash(s); if (i === 0 && !prog.started) { prog.started = true; G.st8('spel_start'); } }
    else if (!s.fritt) claimPendingCash(s);
    if (s.min === undefined) s.min = 0;
    G.sim = makeSim(s, { sound: play, researchBoost: () => (owns('research') ? 1.5 : 1), pets: () => petList() });
    G.sim.T = t;
    G.sim.resume();
    G.sim.assignStaff();
    if (!s.fritt) { prog.last = i; writeJSON(PROG, prog); }
    G.persist();
    G.goto('game');
    if (s.fritt) { G.game.toast(t('Fritt bygge: inga mål, {0} kr i kassan. Bygg drömskolan!', fmt(FRITT_KASSA)), 5); return; }
    // guiden första gången (js/guide.js); annars skolans egen introduktion som en skylt
    const tom = ![...G.sim.w.rooms.values()].some((r) => r.type === 'class');
    if (i === 0 && tom && !G.guide.seen()) { s.introShown = true; G.guide.start(); }
    else if (!s.introShown) { s.introShown = true; G.game.toast(t(LEVELS[i].intro), 6); }
    G.bortaKoll(sparad);
    setTimeout(() => G.ligaKoll(), 2500);   // veckoligans pokal, om man vann förra veckan
  },
  goto(name) {
    G.menus?.hide();
    if (name !== G.sceneName) G.prevScene = G.sceneName;
    G.sceneName = name;
    if (name !== 'game' && G.sim) { G.persist(); }
    if (name === 'game') { G.game = makeGame(G); G.scene = G.game; }
    else if (name === 'map') G.scene = makeMap(G);
    else G.scene = makeStart(G);
    window.__st.scene = name;
  },
  openPause() { G.menus.show('pause'); if (G.sim) G.sim.paused = true; },
  openShop(k = null, fran = 'spel') { setKopFran(fran); G.shopFran = fran; G.st8('butik_fran:' + fran); G.menus.show('shop', k); },
  toast(s) { if (G.game && G.sceneName === 'game') G.game.toast(s); else G.flash = { s, life: 2.5 }; },
  happy(why) { if (G.sim) happyMoment(why, prog.days.length); },
  onStar(i) {
    G.st8(i === 0 ? 'forsta_vinst' : 'stjarna');
    window.balans8?.niva(LEVELS.reduce((n, L, k) => n + (k === G.sim.S.level ? G.sim.S.stars : G.levelStars(k)).filter(Boolean).length, 0));
    G.notisEfterStjarna?.();
    setTimeout(() => { G.metaCheck(); G.offerCheck(); }, 400);
    if (i === 0 && LEVELS[G.sim.S.level + 1]) play('fanfare');
    G.happy('stjarna');
  },
  recruitBoost: () => owns('recruit'),
  // startskärmens levande skola
  makeDemo() {
    const s = newSave(0);
    s.cash = 1e6;
    const sim = makeSim(s, {});
    sim.T = t;
    const w = sim.w, bx = w.bx, by = w.by;
    buildRoom(w, 'class', bx + 1, by, 7, 6);
    buildRoom(w, 'class', bx + 14, by, 7, 6);
    buildRoom(w, 'nurse', bx + 9, by, 4, 5);
    buildRoom(w, 'toilet', bx + 1, by + 9, 4, 4);
    buildRoom(w, 'staff', bx + 17, by + 9, 4, 4);
    for (const [k, x, y] of [['plant', bx + 7, by + 7], ['vending', bx + 13, by + 7], ['bench', bx + 9, by + 8], ['locker_red', bx + 6, by + 10], ['locker_blue', bx + 7, by + 10], ['plant', bx + 15, by + 11], ['water_fountain', bx + 14, by + 7]]) placeDecor(w, k, x, y);
    const add = (role, n = 1) => { for (let i = 0; i < n; i++) { const c = sim.candidates(role)[0]; c.skill = 4; sim.hire(c); } };
    add('teacher', 2); add('nurse'); add('janitor');
    s.min = 9 * 60 + 50;
    sim.resume();
    sim.giveCondition(s.students[2], 'sniffles'); s.students[2].cond.diag = true;
    sim.speed = 1;
    const cam = { x: 0, y: 0, z: 1 };
    const fit = () => { const vw = ui.W / cam.z, vh = ui.H / cam.z; cam.x = Math.round((bx + w.bw / 2) * 16 - vw / 2 - Math.min(80, ui.W * 0.2)); cam.y = Math.round((by + w.bh / 2) * 16 - vh / 2); };
    fit();
    return { sim, cam, fit };
  },
};
window.__st = { G, scene: null, prog };

// ---------- Kunskapsön (1.4): samlingar, skoldjur, prestationer och Game Center efter varje skoldag ----------
G.metaCheck = () => {
  try {
    if (G.sim && !G.sim.S.fritt) meta.cashMax = Math.max(meta.cashMax || 0, Math.floor(G.sim.S.cash));
    const T = totals(G);
    const nya = checkPets(G, T);
    for (const id of nya) { G.toast(t('Nytt skoldjur: {0}!', t(PETS[id].name))); G.sim?.spawnPets(); G.st8('djur_' + id); }
    saveMeta();
    gcSync(T, G);
    return T;
  } catch (e) { console.warn('meta', e); return null; }
};
// Välkomstpaketet (G2): rutan visas en gång. Paketet finns alltid i butiken, så det räknas inte ner; offerOn lägger det överst i Förslag i tre dagar. Sedan apprapporten 17 dec (p6) efter första terminsbetyget (när rutan stängs),
// eller efter första stjärnan för den som redan har en. Köpet finns först när 1.1 är godkänd (forSale).
// medan du var borta (apprapporten 17 dec, p7): två skoldagars överskott per 8 timmar borta (bortaKr i sim.js), högst 8 timmar, minst 15 minuter
G.bortaKoll = (sedan) => {
  const S = G.sim?.S, g = G.game;
  if (!sedan || !S || S.fritt || !g || G.sceneName !== 'game' || g.st.borta) return;
  const h = Math.min(8, (Date.now() - sedan) / 3600e3);
  if (h < 0.25) return;
  const kr = bortaKr(S, h);
  if (kr < 20) return;
  g.st.borta = { kr, h: Math.max(1, Math.round(h)) };
  G.st8('borta_visad');
};
G.offerOn = () => !!meta.offer && Date.now() - meta.offer < 72 * 3600e3 && !owns('valkommen');
G.offerCheck = () => {
  if (meta.offer || owns('valkommen') || owns('allt') || !forSale('valkommen')) return;
  const stars = LEVELS.reduce((n, L, i) => n + G.levelStars(i).filter(Boolean).length, 0);
  if (stars < 1 && !meta.forstaBetyg) return;
  if (G.game?.st?.report || G.game?.st?.star) return;   // först när betygsrutan och stjärnan är stängda
  meta.offer = Date.now(); saveMeta();
  G.st8('erbjudande_visat');
  setTimeout(() => { if (!G.menus.open) G.menus.show('offer'); }, 1200);
};

// ---------- tävla med kompisar (1.3): vänkoder, vännernas skolor och topplistan (js/tavla.js, server/src/skolor.js) ----------
// Den bästa terminen i någon av skolorna: snittbetyget (A = 20, B = 17,5, C = 15, D = 12,5, E = 10, F = 0) × 10.
// Terminer med minst 10 elever går före (världslistan kräver 10), annars den bästa av de mindre.
const POANG = { A: 200, B: 175, C: 150, D: 125, E: 100, F: 0 };
// sedan = bara terminer klara efter den tiden (veckoligan); fritt bygge räknas aldrig
G.basta = (sedan = 0) => {
  let best = null;
  LEVELS.forEach((L, i) => {
    const s = G.sim?.S?.level === i && !G.sim.S.fritt ? G.sim.S : readJSON(saveKey(i), null);
    for (const term of s?.stats?.terms || []) {
      if (sedan && !(term.tid >= sedan)) continue;
      const n = Object.values(term.count || {}).reduce((a, b) => a + b, 0);
      if (!n) continue;
      const b = Math.round(Object.entries(term.count).reduce((a, [g, k]) => a + (POANG[g] || 0) * k, 0) / n);
      const kand = { s: i, b, e: n, t: term.term }, stor = n >= 10, bstor = best && best.e >= 10;
      if (!best || (stor && !bstor) || (stor === bstor && (b > best.b || (b === best.b && n > best.e)))) best = kand;
    }
  });
  return best;
};
G.V = makeVanner({ server: SERVER, key: 'schooltycoon.van', lang: () => LANG });
// veckoligan (apprapporten 17 dec, s5): bästa terminen den här ISO-veckan (UTC), nollas måndag; servern: server/src/skolor.js
G.veckaStart = (ms = Date.now()) => { const d = new Date(ms); d.setUTCHours(0, 0, 0, 0); d.setUTCDate(d.getUTCDate() - ((d.getUTCDay() + 6) % 7)); return d.getTime(); };
G.veckaId = (ms = Date.now()) => {
  const d = new Date(G.veckaStart(ms) + 3 * 864e5), ar = d.getUTCFullYear(), jan4 = new Date(Date.UTC(ar, 0, 4));
  return ar + '-W' + String(1 + Math.round(((d - jan4) / 864e5 - 3 + ((jan4.getUTCDay() + 6) % 7)) / 7)).padStart(2, '0');
};
G.veckaBasta = () => { const s = G.basta(G.veckaStart()); return s ? { ...s, w: G.veckaId() } : null; };
G.V.extra = () => { const s = G.basta(), v = G.veckaBasta(); return { ...(s ? { skola: s } : {}), ...(v ? { vecka: v } : {}) }; };
// förra veckans vinnare får en pokal och 2 000 kr (en gång per vecka, när man är i sin vanliga skola)
G.ligaKoll = () => {
  const f = G.V.rad?.liga?.forra, S = G.sim?.S;
  if (!f || !S || S.fritt || G.sceneName !== 'game' || !G.game || (meta.liga ||= {})[f.w]) return;
  meta.liga[f.w] = f.plats; saveMeta();
  if (f.av < 2) return;
  if (f.plats === 1) {
    meta.pokaler = (meta.pokaler || 0) + 1; saveMeta();
    S.cash += 2000; G.persist(); play('fanfare'); G.st8('liga_vinst');
    G.game.toast(t('Du vann veckoligan! En pokal och 2 000 kr'), 6);
  } else G.game.toast(t('Veckoligan: förra veckan kom du på plats {0} av {1}', f.plats, f.av), 5);
};
G.V.on(() => G.ligaKoll());
G.V.narvaro(() => null);
G.tavla = makeTavla(G);
// textfältet för vänkoden: ett osynligt <input> som tar fram tangentbordet (canvas har inget eget)
G.editText = (init, max, onChange, onDone) => {
  let el = document.getElementById('st-input');
  if (!el) {
    el = document.createElement('input');
    el.id = 'st-input'; el.autocomplete = 'off'; el.spellcheck = false; el.setAttribute('autocapitalize', 'characters'); el.setAttribute('autocorrect', 'off');
    el.style.cssText = 'position:fixed;left:0;top:0;width:1px;height:1px;opacity:0;font-size:16px;border:0;padding:0';
    document.body.appendChild(el);
  }
  el.maxLength = max; el.value = init;
  el.oninput = () => onChange(el.value);
  el.onblur = () => onDone?.();
  el.onkeydown = (e) => { e.stopPropagation(); if (e.key === 'Enter') el.blur(); };
  el.focus();
};
G.editDone = () => { document.getElementById('st-input')?.blur(); };
G.menus = makeMenus(G);
G.guide = makeGuide(G);
// «Visa guiden» i Inställningar: i spelet direkt, annars i senaste skolan
G.showGuide = () => { G.menus.hide(); if (G.sceneName !== 'game') G.play(); if (G.sceneName === 'game') G.guide.start(); };
bindSave(() => G.activeSave(), () => G.persist());
resize();
window.addEventListener('resize', resize);
window.addEventListener('orientationchange', () => setTimeout(resize, 200));

// ---------- rita ----------
let last = performance.now();
const layers = {
  world(cam, f) {
    ctx.save();
    const z = S * cam.z;
    ctx.setTransform(z, 0, 0, z, -Math.round(cam.x * z), -Math.round(cam.y * z));
    ctx.imageSmoothingEnabled = false;
    cam.x = Math.round(cam.x * z) / z; cam.y = Math.round(cam.y * z) / z;
    f(ctx);
    ctx.restore();
  },
  ui(f) { ctx.save(); ctx.setTransform(S, 0, 0, S, 0, 0); ctx.imageSmoothingEnabled = false; ui.ctx = ctx; f(ctx); ctx.restore(); },
};
function frame(now) {
  const dt = Math.min(0.1, (now - last) / 1000); last = now;
  if (G.sceneName === 'game' && !G.menus?.open) window.balans8?.tick(dt);
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = '#26161e'; ctx.fillRect(0, 0, canvas.width, canvas.height);
  ui.begin(); ui.markScrolls();
  if (G.menus.open && G.sim) G.sim.paused = true;
  G.scene?.draw(ctx, dt, layers);
  layers.ui((c) => {
    G.menus.draw(c);
    if (G.sceneName === 'game') G.game?.drawMynt?.(c);   // mynten som flyger till kassan ritas överst (a105)
    if (G.flash) {
      G.flash.life -= dt;
      if (G.flash.life <= 0) G.flash = null;
      else { const w0 = tw(G.flash.s) + 16; c.fillStyle = '#35222c'; c.fillRect((ui.W - w0) >> 1, ui.H - 30, w0, 13); uiText(c, G.flash.s, ui.W >> 1, ui.H - 26, { align: 'center', color: '#ffe272' }); }
    }
  });
  // efter första dagen med vinst: skolans egen fråga om påminnelser (sedan Apples ruta om spelaren säger ja)
  if (G.notisAsk && !G.menus.open && G.sceneName === 'game' && G.gameCalm?.()) { G.notisAsk = false; G.menus.show('notis'); }
  if (!G.menus.open && G.sim && G.wasMenu) { G.sim.paused = false; }
  G.wasMenu = !!G.menus.open;
  requestAnimationFrame(frame);
}

// ---------- inmatning ----------
const pts = new Map();
let pinch0 = 0, pinched = false;
const toUi = (e) => [Math.floor(e.clientX * dpr / S), Math.floor(e.clientY * dpr / S)];
canvas.addEventListener('pointerdown', (e) => {
  unlockAudio();
  canvas.setPointerCapture?.(e.pointerId);
  const [x, y] = toUi(e);
  pts.set(e.pointerId, { x, y, sx: x, sy: y });
  if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch0 = Math.hypot(a.x - b.x, a.y - b.y); pinched = false; return; }
  const r = ui.pointerDown(x, y);
  pts.get(e.pointerId).ui = !!r;
  pts.get(e.pointerId).scroll = ui.scrollAt(x, y);
  if (pts.get(e.pointerId).scroll) pts.get(e.pointerId).sy0 = pts.get(e.pointerId).scroll.y;
  if (!r && !G.menus.open) G.scene?.pointerDown?.(x, y);
});
canvas.addEventListener('pointermove', (e) => {
  const p = pts.get(e.pointerId); if (!p) return;
  const [x, y] = toUi(e); p.x = x; p.y = y;
  if (pts.size === 2) {
    const [a, b] = [...pts.values()]; const d = Math.hypot(a.x - b.x, a.y - b.y);
    if (!pinched && pinch0 && Math.abs(d - pinch0) > 25) { G.scene?.pinch?.(d - pinch0); pinched = true; }
    return;
  }
  if (p.scroll) { if (Math.abs(y - p.sy) > 3) p.scrolled = true; p.scroll.y = Math.max(0, Math.min(p.scroll.max, p.sy0 - (y - p.sy))); return; }
  if (!p.ui && !G.menus.open) G.scene?.pointerMove?.(x, y);
});
function up(e) {
  const p = pts.get(e.pointerId); if (!p) return;
  pts.delete(e.pointerId);
  if (pinched) { if (!pts.size) pinched = false; return; }
  const [x, y] = toUi(e);
  const moved = Math.abs(x - p.sx) + Math.abs(y - p.sy) > 5;
  if (p.scroll && p.scrolled) return;
  if (p.ui) { if (!moved || p.scroll) ui.tap(p.sx, p.sy); ui.pointerDown(-1, -1); return; }
  if (!G.menus.open) G.scene?.pointerUp?.(x, y);
  ui.pointerDown(-1, -1);
}
canvas.addEventListener('pointerup', up);
canvas.addEventListener('pointercancel', (e) => { pts.delete(e.pointerId); ui.pointerDown(-1, -1); });
canvas.addEventListener('wheel', (e) => { e.preventDefault(); const [x, y] = toUi(e); const s = ui.scrollAt(x, y); if (s) { s.y = Math.max(0, Math.min(s.max, s.y + e.deltaY * 0.3)); return; } G.scene?.wheel?.(e.deltaY); }, { passive: false });
window.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') { if (G.menus.open) G.menus.hide(); else if (G.sceneName === 'game') G.openPause(); }
  if (e.key === ' ' && G.sim && e.target?.tagName !== 'INPUT') G.sim.paused = !G.sim.paused;
});

// ---------- appen kommer fram / går undan ----------
document.addEventListener('visibilitychange', () => { if (document.hidden) { G.persist(); molnSpara(true); G.doldSedan = Date.now(); } else if (G.doldSedan) { const d = G.doldSedan; G.doldSedan = 0; G.bortaKoll(d); } });
window.addEventListener('pagehide', () => G.persist());
// speldagar (betygsfrågan kräver några)
{
  const d = new Date(), k = `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`;
  if (!prog.days.includes(k)) { prog.days.push(k); if (prog.days.length > 90) prog.days.shift(); writeJSON(PROG, prog); }
}

// ---------- start ----------
try { window.stats8?.start(STATS_APP, { version: VERSION, befintlig: false }); } catch { /* ingen statistik */ }
startNotify(G);
meta.sessions = (meta.sessions || 0) + 1; saveMeta();
startEvent();
gcLogin().then(() => G.metaCheck()).catch(() => {});
// molnsparningen (s107): hämta skolan från iCloud om den är nyare och kommer från en annan enhet
startMoln((c) => new Promise((res) => {
  const nar = new Date(c.t).toLocaleString(LANG, { dateStyle: 'medium', timeStyle: 'short' });
  try { res(window.confirm(t('Det finns en sparad skola i iCloud från {0}. Vill du hämta den? Skolan på den här enheten ersätts.', nar))); } catch { res(false); }
})).catch(() => {});
if (molnHamtad()) G.flash = { s: t('Din skola hämtades från iCloud'), life: 4 };
// k = köp som blev klart utanför butiken (godkänt senare eller framhävt köp från App Store): tacka och ge det direkt
startShop((k) => {
  G.persist();
  if (!k) return;
  G.sim?.spawnPets?.(); G.metaCheck?.();
  const p = PRODUCTS[k];
  if (p && G.menus.open !== 'shop') G.menus.show('reward', { title: t('Tack för köpet!'), lines: [t(p.name), t(p.desc)], icon: p.icon });
});
loadAssets().then(() => {
  G.goto('start');
  requestAnimationFrame((n) => { last = n; frame(n); });
});
// testerna
window.__st.newGame = (i = 0) => G.playLevel(i, true);
window.__st.css = (ux, uy) => [(ux + 0.5) * S / dpr, (uy + 0.5) * S / dpr];   // UI-pixel → skärmpunkt (guide-prov)
