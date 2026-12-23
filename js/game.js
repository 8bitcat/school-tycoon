// Spelskärmen: skolan, HUD:en (kassa, rykte, klocka, fart), nästa mål på en post-it, knapparna längst ner
// (Bygg, Inred, Personal, Forska, Elever, Mål) och deras rutor. Byggläget: rummet dras på plats med fingret.
import { ROOMS, ROOM_ORDER, DECOR, DECOR_ORDER, YARD, YARD_ORDER, ROLES, ROLE_ORDER, TRAITS, CONDITIONS, RESEARCH, LEVELS, GOAL_TEXT, GRADES, GRADE_COLOR, gradeOf, TERM_DAYS, DAY_START, periodAt, ECON, AMNEN, ERF_STEG, erfBonus, kursPris } from './data.js';
import { T, canPlaceRoom, buildRoom, demolishRoom, placeDecor, roomAt, inMap, idx, removeObj, inBuilding, isRoomWall, isBuildingWall, canPlaceYard, placeYard, findYardSpot, doorSide, turnRoom, moveObj, rotateObj, TOMT_W, TOMT_MAX, tomtPris } from './world.js';
import { drawWorld, drawGhost, drawTileCursor, elevBild } from './render.js';
import { ui, text, tw, para, wrap, fit, button, iconButton, paperPanel, chalkPanel, notePanel, bar, stars, icon, fmt, C, nine, box, isDown, popIn } from './ui.js';
import { t, dec } from './i18n.js';
import { play, miljo } from './sound.js';
import { owns } from './kop.js';
import { priceText, forSale } from './shop.js';
import { objImg, charImg, emoteImg, yardImg, iconImg, cellH } from './assets.js';
import { SETS, SET_ORDER, PETS, PET_ORDER, PET_HOW, WORLDS } from './data.js';
import { meta, saveMeta, isNew, seen, setProgress, setComplete, collect, statueOpen, petOwned, totals, PREST, STEG, prestLage, prestHamta, prestAttHamta } from './meta.js';
import { rektorUppdrag, rektorAttHamta, hamtaRektor } from './uppdrag.js';
import { YRKEN, ALUMNI_KR, alumniAntal, alumniAttHamta, nyaAlumner } from './alumni.js';
import { gcState, gcShow } from './gamecenter.js';
import { eventActive, giftOpen } from './handelse.js';

const ROLE_ICON = { teacher: 'teacher', nurse: 'room_nurse', principal: 'room_principal', counselor: 'room_counsel', psychologist: 'room_psych', researcher: 'flask', janitor: 'trash' };
const hhmm = (m) => `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(Math.floor(m % 60)).padStart(2, '0')}`;

export function makeGame(G) {
  const sim = G.sim, S = sim.S, w = sim.w, L = sim.L;
  const cam = { x: 0, y: 0, z: 1 };
  const st = { panel: null, tab: null, mode: null, ghost: null, decor: null, cursor: null, sel: null, toast: null, report: null, star: null, ticker: [] };
  // lugnt läge: ingen betygsskärm, stjärna eller byggläge öppet (då får skolans notisfråga visas)
  G.gameCalm = () => !st.report && !st.star && !st.mode && !st.idrott;
  const game = { cam, st, sim };
  // miljöljudet följer dagen: lektion, rast (matsal/korridor) eller skolgården; utan godkänd slinga spelas musiken 'dag'
  const grupp = (L.stage || 'lag') === 'lag' ? 'lag' : 'aldre';
  function miljoScen() {
    if (S.phase === 'night') return st.miljo || `${grupp}:gard`;
    const k = periodAt(S.min).kind;
    if (k === 'lesson') return `${grupp}:lektion`;
    if (k === 'lunch') return `${grupp}:rast`;   // lunchen: matsalen och korridoren
    return `${grupp}:gard`;   // rasterna, morgonen och hemgången: skolgården, bussen och cyklarna
  }
  st.miljo = miljoScen(); miljo(st.miljo);

  // ---------- kameran ----------
  function view() { return { w: ui.W / cam.z, h: ui.H / cam.z }; }
  function clampCam() {
    const v = view(), mw = w.W * T, mh = w.H * T;
    cam.x = mw <= v.w ? (mw - v.w) / 2 : Math.max(-20, Math.min(mw - v.w + 20, cam.x));
    // upptill: plats för HUD:en och lappen (59 bildpunkter); nedtill: knappraden ovanför hemlinjen, så att bussen och trottoaren syns hela (apprapporten 17 dec, a22)
    cam.y = mh <= v.h ? (mh - v.h) / 2 : Math.max(-59 / cam.z, Math.min(mh - v.h + 34 + (40 + (ui.safeB || 0)) / cam.z, cam.y));
  }
  function centerOn(tx, ty) { const v = view(); cam.x = tx * T + 8 - v.w / 2; cam.y = ty * T + 8 - v.h / 2; clampCam(); }
  centerOn(w.bx + w.bw / 2 - 0.5, w.by + w.bh / 2 - 1.6);
  game.centerOn = centerOn;
  const toWorld = (ux, uy) => [ux / cam.z + cam.x, uy / cam.z + cam.y];
  const toUi = (wx, wy) => [(wx - cam.x) * cam.z, (wy - cam.y) * cam.z];
  const handleUi = (g) => toUi((g.x + g.w) * T, (g.y + g.h) * T);
  const toTile = (ux, uy) => { const [wx, wy] = toWorld(ux, uy); return [Math.floor(wx / T), Math.floor(wy / T)]; };

  // ---------- meddelanden ----------
  sim.sfx = (n) => { if (!st.panel && !st.report) play(n); };   // små ljud från skolan (snackautomaten)
  sim.hooks.onMsg = (txt, kind, at) => { st.ticker.unshift({ txt, kind, at, life: 7 }); if (st.ticker.length > 3) st.ticker.length = 3; };

  // ---------- nästa steg (introduktionen) och målen ----------
  function nextStep() {
    const has = (type) => [...w.rooms.values()].some((r) => r.type === type);
    const staffed = (role) => S.staff.some((p) => p.role === role && p.room);
    if (!has('class')) return { txt: t('Bygg ett klassrum'), go: () => openPanel('build') };
    if (!staffed('teacher')) return { txt: t('Anställ en lärare'), go: () => openPanel('staff', 'teacher') };
    // ett rum med personal står tomt (apprapporten 17 dec, u9: lappen bad aldrig om lärare nummer två, och eleverna kom inte)
    for (const ro of L.roles) { const lk = lacking(ro); if (lk.length && ROLES[ro].room) return { txt: t('Anställ {0} till {1} {2}', t(ROLES[ro].name), t(ROOMS[ROLES[ro].room].name), lk[0].n), go: () => openPanel('staff', ro) }; }
    if (!has('toilet')) return { txt: t('Bygg toaletter'), go: () => openPanel('build') };
    if (S.level === 0 && S.term === 1 && !S.fritt && !S.stats.rust) {
      const r1 = [...w.rooms.values()].find((r) => r.type === 'class' && sim.rustPris(r) != null);
      if (r1 && S.cash >= sim.rustPris(r1) + 1500) return { txt: t('Rusta upp {0}: {1} kr', t(ROOMS.class.name), fmt(sim.rustPris(r1))), go: () => { st.panel = null; st.mode = null; st.sel = { kind: 'room', id: r1.id }; centerOn(r1.x + r1.w / 2, r1.y + r1.h / 2); } };
    }
    const sick = S.students.find((s) => s.cond && s.cond.diag);
    if ((sick || S.day >= 2) && L.rooms.includes('nurse') && !has('nurse')) return { txt: t('Bygg skolsköterskan'), go: () => openPanel('build') };
    if (has('nurse') && !staffed('nurse')) return { txt: t('Anställ en skolsköterska'), go: () => openPanel('staff', 'nurse') };
    // efter första rasten (apprapporten 17 dec, m12): eleverna har inget att göra på gården
    if (S.rastSedd && !sim.yards().length && S.cash >= 150) return { txt: t('Bygg en lekplats – eleverna leker på rasten'), go: () => openPanel('build', 'yard') };
    if (S.day >= 3 && !has('staff')) return { txt: t('Bygg ett personalrum'), go: () => openPanel('build') };
    if (w.litter.size > 3 && !S.staff.some((p) => p.role === 'janitor')) return { txt: t('Anställ en vaktmästare'), go: () => openPanel('staff', 'janitor') };
    // något behövs för en krämpa
    for (const s of S.students) {
      if (!s.cond || !s.cond.diag) continue;
      const tr = sim.treatRoomFor(s.cond.id);
      if (tr.why === 'room') return { txt: t('Bygg {0}', t(ROOMS[tr.type].name)), go: () => openPanel('build') };
      if (tr.why === 'staff') return { txt: t('Anställ: {0}', t(ROLES[tr.role].name)), go: () => openPanel('staff', tr.role) };
      if (tr.why === 'research' && L.rooms.includes('lab') && ![...w.rooms.values()].some((r) => r.type === 'lab')) return { txt: t('Bygg labbet'), go: () => openPanel('build') };
    }
    const classes = [...w.rooms.values()].filter((r) => r.type === 'class');
    if (classes.length < 2 && S.cash > 4000) return { txt: t('Bygg ett klassrum till'), go: () => openPanel('build') };
    if (skolanFull() && (S.tomt || 0) < TOMT_MAX && S.cash >= tomtPris(S.level, S.tomt || 0)) return { txt: t('Skolan är full – köp grannens tomt'), go: () => openPanel('build') };
    const i = S.stars.findIndex((s) => !s);
    // upprustningen: första gången i första skolan, när kassan är stor och när alla stjärnor är tagna (balansrundan 23 dec)
    const ru = S.fritt ? null : sim.rustNasta(), rp = ru ? sim.rustPris(ru) : 0;
    const visaRum = () => { st.panel = null; st.mode = null; st.sel = { kind: 'room', id: ru.id }; centerOn(ru.x + ru.w / 2, ru.y + ru.h / 2); };
    const klara = i < 0 && !S.fritt, sista = !LEVELS[S.level + 1];
    if (ru && !(klara && !sista) && S.cash >= rp && (S.cash >= rp * 4 + 3000 || klara)) return { txt: t('Rusta upp {0}: {1} kr', t(ROOMS[ru.type].name), fmt(rp)), go: visaRum };
    if (ru && klara && sista) return { txt: t('Spara till {0}: {1} av {2} kr', t(ROOMS[ru.type].name), fmt(Math.max(0, S.cash)), fmt(rp)), go: visaRum };
    if (klara && sista) return { txt: t('Hela skolan har högsta nivån!'), go: () => openPanel('goals') };
    if (i >= 0) { const g = L.goals[i]; return { txt: t(GOAL_TEXT[g.t], fmt(g.n)) + ` (${fmt(Math.min(g.n, sim.goalValue(g)))})`, go: () => openPanel('goals') }; }
    return { txt: t('Alla stjärnor! Prova nästa skola.'), go: () => G.goto('map') };
  }

  // ---------- rutorna ----------
  function openPanel(p, tab = null) { st.panel = p; st.tab = tab; st.toast = null; st.mode = null; st.ghost = null; st.sel = null; ui.resetScroll(p); play('open'); }
  game.openPanel = openPanel;
  game.startBuild = (type) => startBuild(type);
  function closePanel() { st.panel = null; game.flushSeen?.(); }

  // ---------- bygga rum ----------
  function startBuild(type) {
    const def = ROOMS[type];
    const v = view();
    const cx = Math.floor((cam.x + v.w / 2) / T), cy = Math.floor((cam.y + v.h / 2) / T);
    const [sw, sh] = def.start || def.min;
    st.ghost = { type, x: cx - (sw >> 1), y: cy - (sh >> 1), w: sw, h: sh, side: null };
    // ryms inte startstorleken någonstans: börja i minsta storlek
    if (def.start && !findSpot(type, sw, sh, cx, cy)) { st.ghost.w = def.min[0]; st.ghost.h = def.min[1]; }
    // flytta in i byggnaden
    st.ghost.x = Math.max(w.bx, Math.min(w.bx + w.bw - st.ghost.w, st.ghost.x));
    st.ghost.y = Math.max(w.by, Math.min(w.by + w.bh - st.ghost.h, st.ghost.y));
    // hitta en ledig plats nära mitten om det går
    const best = findSpot(type, st.ghost.w, st.ghost.h, cx, cy);
    if (best) { st.ghost.x = best[0]; st.ghost.y = best[1]; }
    st.mode = 'build'; st.panel = null;
    refreshGhost();
  }
  function findSpot(type, gw, gh, cx, cy) {
    let best = null, bd = 1e9;
    for (let y = w.by; y <= w.by + w.bh - gh; y++) for (let x = w.bx; x <= w.bx + w.bw - gw; x++) {
      const d = Math.abs(x + gw / 2 - cx) + Math.abs(y + gh / 2 - cy) + (y === w.by ? -2 : 0);
      if (d >= bd) continue;
      if (canPlaceRoom(w, type, x, y, gw, gh).ok) { bd = d; best = [x, y]; }
    }
    return best;
  }
  function refreshGhost() { const g = st.ghost; if (!g) return; g.chk = g.yard ? canPlaceYard(w, g.yard, g.x, g.y) : canPlaceRoom(w, g.type, g.x, g.y, g.w, g.h, g.side); g.door = g.chk.door; }
  // ---------- bygga på skolgården ----------
  function startYard(key) {
    const d = YARD[key];
    const cx = w.ex + 0.5, cy = w.by + w.bh + 2 + (w.street - w.by - w.bh - 2) / 2;
    centerOn(cx, cy - 1);
    const best = findYardSpot(w, key, cx, cy) || [w.ex - d.w - 2, w.by + w.bh + 3];
    st.ghost = { yard: key, x: best[0], y: best[1], w: d.w, h: d.h };
    st.mode = 'build'; st.panel = null;
    refreshGhost();
  }
  game.startYard = startYard;
  function confirmYard() {
    const g = st.ghost;
    if (!g.chk.ok) { play('fel'); return; }
    if (S.cash < g.chk.cost) { play('fel'); pengarSaknas(g.chk.cost); return; }
    const o = placeYard(w, g.yard, g.x, g.y);
    if (!o) { play('fel'); return; }
    S.cash -= g.chk.cost;
    sim.float(g.x + g.w / 2 - 0.5, g.y, '-' + fmt(g.chk.cost), '#dc4c44', true);
    (sim.bygg ||= []).push({ x: g.x, y: g.y, w: g.w, h: g.h, t0: performance.now(), ute: true });
    play('build');
    try { window.stats8?.h('gard_' + g.yard); } catch { /* ingen statistik */ }
    if (!S.fritt) { meta.yards = (meta.yards || 0) + 1; saveMeta(); }
    sim.afterBuild(); G.persist();
    st.mode = null; st.ghost = null;
    toast(t('{0} är klar! Eleverna leker här på rasterna.', t(YARD[o.yard].name)));
  }
  function confirmBuild() {
    const g = st.ghost;
    if (g.yard) { confirmYard(); return; }
    if (!g.chk.ok) { play('fel'); return; }
    if (S.cash < g.chk.cost) { play('fel'); pengarSaknas(g.chk.cost); return; }
    const r = buildRoom(w, g.type, g.x, g.y, g.w, g.h, g.side);
    if (!r) { play('fel'); return; }
    if (g.type === 'pool' && !S.fritt) { meta.gcx ||= {}; meta.gcx.sim = 1; saveMeta(); }   // Game Center (s106)
    S.cash -= g.chk.cost;
    sim.float(g.x + g.w / 2 - 0.5, g.y + 1, '-' + fmt(g.chk.cost), '#dc4c44', true);
    (sim.bygg ||= []).push({ x: g.x, y: g.y, w: g.w, h: g.h, t0: performance.now() });   // byggställning och damm i 1 s (apprapporten a8)
    play('build');
    try { window.stats8?.h('rum_' + g.type); } catch { /* ingen statistik */ }
    sim.afterBuild();
    // första klassrummet någonsin: en belöning direkt (balansrundan 23 dec)
    if (g.type === 'class' && S.level === 0 && !S.fritt && !meta.forstaKlass && !S.stats.terms.length) {
      meta.forstaKlass = 1; saveMeta(); S.cash += 500; game.forstaKr = 500;
      play('coin'); G.myntTill(ui.W >> 1, ui.H >> 1, 500); G.st8('forsta_klassrum');
      if (!G.guide?.on) toast(t('Kommunen ger {0} kr för ditt första klassrum!', 500), 3.5);
    }
    G.persist();
    st.mode = null; st.ghost = null;
    // naturligt nästa steg: personal till rummet
    const role = ROOMS[r.type].staff;
    if (role && !S.staff.some((p) => p.room === r.id)) setTimeout(() => { if (!st.panel && !st.mode) openPanel('staff', role); }, 1200);   // efter byggställningen
  }

  // vrid rummet i byggläget: dörren till nästa vägg medsols som går
  function turnGhost() {
    const g = st.ghost, cur = g.door ? doorSide(g.door) : (g.side ?? 0);
    for (let k = 1; k <= 4; k++) {
      const side = (cur + k) % 4, chk = canPlaceRoom(w, g.type, g.x, g.y, g.w, g.h, side);
      if (chk.ok && doorSide(chk.door) === side) { g.side = side; refreshGhost(); play('tap'); return; }
    }
    play('fel'); toast(t('Dörren får inte plats på någon annan vägg här'));
  }

  game.turnGhost = () => turnGhost();
  // ---------- flytta och vrida inredning ----------
  function startMove(o) { st.mode = 'move'; st.moveId = o.id; st.panel = null; st.cursor = null; }
  function tryMoveAt(tx, ty) {
    const o = w.objs.get(st.moveId); if (!o) { st.mode = null; return; }
    const d = DECOR[o.deco];
    if (d.room && roomAt(w, tx, ty)?.type !== d.room) { play('fel'); toast(t('Bänkar ställs i ett klassrum')); return; }
    const n = moveObj(w, o, tx, ty);
    if (!n) { play('fel'); st.cursor = { x: tx, y: ty, ok: false, life: 0.6 }; return; }
    play('place'); st.cursor = { x: tx, y: ty, ok: true, life: 0.4 };
    sim.afterBuild(); G.persist();
    st.mode = null; st.sel = { kind: 'obj', id: n.id };
  }
  function turnObj(o) {
    const n = rotateObj(w, o);
    if (!n) { play('fel'); toast(t('Får inte plats om den vrids här')); return; }
    play('place'); sim.afterBuild(); G.persist(); st.sel = { kind: 'obj', id: n.id };
  }

  game.startMove = (o) => startMove(o); game.tryMoveAt = (x, y) => tryMoveAt(x, y); game.turnObj = (o) => turnObj(o);

  // ---------- inreda ----------
  function startDecor(key) { st.decor = key; st.mode = 'decor'; st.panel = null; st.cursor = null; }
  function tryDecorAt(tx, ty) {
    const d = DECOR[st.decor];
    const price = d.iap || d.reward ? 0 : d.price;
    if (d.iap && !owns(d.iap)) { G.openShop(d.iap, 'inred'); return; }
    if (d.reward && !statueOpen(d.reward)) { openPanel('goals', 'saml'); return; }
    if ((d.iap || d.reward) && !d.flera && [...w.objs.values()].some((o) => o.deco === st.decor)) { toast(t('Finns redan')); play('fel'); return; }
    if (S.cash < price) { pengarSaknas(price); play('fel'); return; }
    if (d.room && roomAt(w, tx, ty)?.type !== d.room) { toast(t('Bänkar ställs i ett klassrum')); play('fel'); return; }
    const o = placeDecor(w, st.decor, tx, ty);
    if (!o) { play('fel'); st.cursor = { x: tx, y: ty, ok: false, life: 0.6 }; return; }
    S.cash -= price; play('place');
    if (price) sim.float(tx, ty, '-' + price, '#dc4c44');
    if (d.rep) S.rep = Math.min(100, S.rep + d.rep);
    st.cursor = { x: tx, y: ty, ok: true, life: 0.4 };
    sim.afterBuild(); G.persist();
    if (d.iap || d.reward) st.mode = null;
    // samlingarna: en ny sak i en samling
    if (d.set && !S.fritt && collect(st.decor)) {
      const pr = setProgress(d.set);
      toast(pr.have >= pr.of && !meta.sets[d.set] ? t('{0} är komplett! Hämta belöningen under Mål → Samlingar.', t(SETS[d.set].name)) : t('{0}: {1} av {2}', t(SETS[d.set].name), pr.have, pr.of), 3.4);
      if (pr.have >= pr.of) { play('star'); st.mode = null; }
    }
  }

  // ---------- markera i världen ----------
  function pickAt(ux, uy) {
    const [wx, wy] = toWorld(ux, uy);
    let best = null, bd = 12;
    for (const a of sim.agents.values()) {
      const ax = a.x * T + 8, ay = a.y * T + 4, d = Math.hypot(ax - wx, ay - wy);
      if (d < bd) { bd = d; best = a; }
    }
    if (best) return { kind: 'agent', id: best.id };
    const tx = Math.floor(wx / T), ty = Math.floor(wy / T);
    if (!inMap(w, tx, ty)) return null;
    const oid = w.occ[idx(w, tx, ty)];
    const o = oid && w.objs.get(oid);
    if (o && (o.deco || (o.out && OUT_NAME[o.key]))) return { kind: 'obj', id: o.id };
    const zid = w.zone[idx(w, tx, ty)];
    if (zid && w.objs.get(zid)) return { kind: 'obj', id: zid };
    for (const ob of w.objs.values()) if (ob.wall && ob.deco && ob.y === ty && tx >= ob.x && tx < ob.x + ob.fw) return { kind: 'obj', id: ob.id };
    const r = roomAt(w, tx, ty);
    if (r) return { kind: 'room', id: r.id };
    return null;
  }

  const OUT_NAME = { tree: 'Träd', bush: 'Buske', flowerbed: 'Rabatt', palm: 'Palm', rock: 'Sten', shell_bed: 'Snäckrabatt' };
  // ---------- inmatning ----------
  let drag = null;
  game.pointerDown = (ux, uy) => {
    drag = { sx: ux, sy: uy, cx: cam.x, cy: cam.y, moved: false, what: 'pan' };
    if (st.mode === 'build' && st.ghost) {
      const [wx, wy] = toWorld(ux, uy), g = st.ghost;
      const hx = (g.x + g.w) * T, hy = (g.y + g.h) * T;
      const [hux, huy] = handleUi(g);
      if (!g.yard && Math.abs(ux - hux) < 15 && Math.abs(uy - huy) < 15) drag.what = 'resize';
      else if (wx >= g.x * T && wx < hx && wy >= g.y * T && wy < hy) drag.what = 'move';
      drag.g = { ...g };
    }
  };
  game.pointerMove = (ux, uy) => {
    if (!drag) return;
    const dx = ux - drag.sx, dy = uy - drag.sy;
    if (!drag.moved && Math.abs(dx) + Math.abs(dy) > 4) drag.moved = true;
    if (!drag.moved) return;
    if (drag.what === 'pan') { cam.x = drag.cx - dx / cam.z; cam.y = drag.cy - dy / cam.z; clampCam(); return; }
    const g = st.ghost, def = ROOMS[g.type];
    const tdx = Math.round(dx / cam.z / T), tdy = Math.round(dy / cam.z / T);
    const before = `${g.x},${g.y},${g.w},${g.h}`;
    if (g.yard) {
      g.x = Math.max(1, Math.min(w.W - g.w - 1, drag.g.x + tdx));
      g.y = Math.max(1, Math.min(w.H - g.h - 1, drag.g.y + tdy));
    } else if (drag.what === 'move') {
      g.x = Math.max(w.bx, Math.min(w.bx + w.bw - g.w, drag.g.x + tdx));
      g.y = Math.max(w.by, Math.min(w.by + w.bh - g.h, drag.g.y + tdy));
    } else {
      g.w = Math.max(def.min[0], Math.min(def.max[0], drag.g.w + tdx, w.bx + w.bw - g.x));
      g.h = Math.max(def.min[1], Math.min(def.max[1], drag.g.h + tdy, w.by + w.bh - g.y));
    }
    if (before !== `${g.x},${g.y},${g.w},${g.h}`) { refreshGhost(); play('tap'); }
  };
  game.pointerUp = (ux, uy) => {
    const d = drag; drag = null;
    if (!d || d.moved) return;
    // tryck i världen
    if (st.mode === 'decor') { const [tx, ty] = toTile(ux, uy); tryDecorAt(tx, ty); return; }
    if (st.mode === 'move') { const [tx, ty] = toTile(ux, uy); tryMoveAt(tx, ty); return; }
    if (st.mode === 'build') return;
    const p = pickAt(ux, uy);
    st.sel = p;
    if (p) play('tap');
  };
  game.wheel = (dy) => { const v0 = view(); const cx = cam.x + v0.w / 2, cy = cam.y + v0.h / 2; cam.z = dy < 0 ? Math.min(3, cam.z + 1) : Math.max(1, cam.z - 1); const v = view(); cam.x = cx - v.w / 2; cam.y = cy - v.h / 2; clampCam(); };
  game.pinch = (dir) => game.wheel(dir > 0 ? -1 : 1);
  game.onResize = () => clampCam();

  // ---------- toast ----------
  function toast(txt, life = 2.6, knapp = null) { st.toast = { txt, life, knapp }; }
  // pengarna tar slut (apprapporten 17 dec, p2): hur mycket som fattas och en knapp till skolkassan i butiken
  function pengarSaknas(kostnad) {
    window.balans8?.valutaSlut();
    const fattas = Math.ceil(kostnad - S.cash);
    toast(t('Inte tillräckligt med pengar') + (fattas > 0 ? '\n' + t('Det fattas {0} kr', fmt(fattas)) : ''), 4.5, { label: t('Skolkassan'), fn: () => { st.toast = null; G.openShop('kassa1', 'pengar_slut'); } });
  }
  game.pengarSaknas = pengarSaknas;
  game.toast = toast;
  sim.hooks.onToast = (txt) => toast(txt, 3.2);

  // dagens slut / terminens slut / stjärnor (från sim)
  sim.hooks.onDayEnd = (sum, report) => {
    // dagens summering visar också betygsbonusen som väntar och dagarna kvar (apprapporten 17 dec, m13)
    const kvar = sim.termDays() - S.termDay + 1;
    const vantar = S.students.reduce((a, q) => { const g = sim.forecast(q) || gradeOf(q.know); return a + (ECON.gradeBonus[g] || 0); }, 0);
    const s1 = sum.mat ? t('Dag {0}: +{1} kr skolpeng, -{2} kr löner, -{3} kr skolmat', sum.day, fmt(sum.income), fmt(sum.salaries), fmt(sum.mat)) : t('Dag {0}: +{1} kr skolpeng, -{2} kr löner', sum.day, fmt(sum.income), fmt(sum.salaries));
    toast(report || !S.students.length ? s1 : s1 + '\n' + (!vantar ? t('Betyg om {0} dagar: A ger 400 kr, B 200 kr', Math.max(1, kvar)) : kvar <= 1 ? t('Betyg i morgon: ca {0} kr i bonus', fmt(vantar)) : t('Betyg om {0} dagar: ca {1} kr i bonus', kvar, fmt(vantar))), report ? 3.5 : 4.8);
    play('coin');
    if (report && !S.fritt && report.alumner?.length) { report.nyaAlum = nyaAlumner(report.alumner, S.level); S.rep = Math.min(100, S.rep + report.nyaAlum.length); if (report.nyaAlum.length) G.st8('alumn_' + alumniAntal()); }
    if (report) { st.report = report; st.panel = null; st.mode = null; if (report.elever?.length) { report.cer = true; play('fanfare'); } else play('report'); if (!meta.forstaBetyg) { meta.forstaBetyg = Date.now(); saveMeta(); } if (report.count.A > 0) G.happy('a_betyg'); setTimeout(() => G.V?.nu(), 500); }   // nya betyg till kompisarnas topplista
    if (sum.idrott?.har && !S.fritt) { meta.gcx ||= {}; meta.gcx.dag = 1; if (sum.idrott.har >= 2) meta.gcx.guld = 1; saveMeta(); G.metaCheck?.(); }   // Game Center (s106)
    if (sum.idrott) { st.idrott = sum.idrott; if (!report) { st.panel = null; st.mode = null; } play('fanfare'); }   // idrottsdagens prispall (s9)
    G.dayDone?.({ profit: sum.income - sum.salaries - (sum.mat || 0) });
    G.persist();
    G.metaCheck?.(); G.offerCheck?.(); st.T = null;
  };
  // första morgonbussen med elever (apprapporten 17 dec, m10): kameran åker till hållplatsen och lappen säger «Bussen är här!»
  sim.hooks.onBus = (fas, x, y) => {
    if (S.busVisad === 2) return;
    if (fas === 'in' && !S.busVisad) { S.busVisad = 1; if (!st.panel && !st.mode) { st.sel = null; centerOn(x, y + 1); } }
    else if (fas === 'stop' && S.busVisad === 1) { S.busVisad = 2; toast(t('Bussen är här!'), 2.4); }
  };
  sim.hooks.onStar = (i) => { st.star = { i, life: 0 }; play('star'); G.onStar(i); lyxProv(); G.persist(); };
  // p104 (apprapporten 21 dec): efter skolans tredje stjärna provar en elev Lyxpaketets skoluniform i en dag, en gång per spelare
  function lyxProv() {
    if (S.fritt || meta.lyxProv || owns('lyx') || !forSale('lyx') || S.stars.filter(Boolean).length < 3) return;
    const kand = S.students.filter((p) => !p.absent && !p.cond);
    if (!kand.length) return;
    const p = kand[Math.floor(Math.random() * kand.length)];
    S.lyxProv = { id: p.id, dag: S.day }; meta.lyxProv = 1; saveMeta(); G.st8('lyx_prov');
    st.lyxToast = p.name.split(' ')[0];
  }
  G.lyxProvId = () => (S.lyxProv && S.lyxProv.dag === S.day && !owns('lyx') ? S.lyxProv.id : null);

  // ---------- ritning ----------
  game.draw = (ctx, dt, layers) => {
    sim.update(st.report || st.star || st.borta || st.idrott ? 0 : dt);   // tiden står still medan betygen och stjärnan visas (apprapporten 17 dec, a19)
    const scen = miljoScen(); if (scen !== st.miljo) { st.miljo = scen; miljo(scen); }
    if (!S.rastSedd && S.phase === 'day') { const k = periodAt(S.min).kind; if (k === 'break' && S.students.length) st.iRast = true; else if (st.iRast) S.rastSedd = true; }
    if (st.toast) { st.toast.life -= dt; if (st.toast.life <= 0) st.toast = null; }
    if (st.lyxToast && !st.star && !st.report && !st.panel) { const n = st.lyxToast; st.lyxToast = null; toast(t('{0} provar Lyxpaketets skoluniform i dag', n), 6, { label: t('Lyxpaketet'), fn: () => { st.toast = null; G.openShop('lyx', 'lyx_prov'); } }); }
    for (const m of st.ticker) m.life -= dt;
    st.ticker = st.ticker.filter((m) => m.life > 0);
    if (st.cursor) { st.cursor.life -= dt; if (st.cursor.life <= 0) st.cursor = null; }
    // värld
    layers.world(cam, (wctx) => {
      const selAgent = st.sel?.kind === 'agent' ? st.sel.id : null, selObj = st.sel?.kind === 'obj' ? st.sel.id : null;
      drawWorld(wctx, sim, cam, view(), { selAgent, selObj, showGrades: st.panel === 'students', hudTop: HUD_TOP + 28, hudBottom: ui.H - barY() + 2 });
      if (st.sel?.kind === 'room') { const r = w.rooms.get(st.sel.id); if (r) { wctx.strokeStyle = C.gold; wctx.lineWidth = 1; wctx.strokeRect(r.x * T + 0.5, r.y * T + 0.5, r.w * T - 1, r.h * T - 1); } }
      if (st.mode === 'build' && st.ghost) drawGhost(wctx, st.ghost, st.ghost.chk.ok, sim.t);
      if (st.cursor) drawTileCursor(wctx, st.cursor.x, st.cursor.y, 1, st.cursor.ok, sim.t);
    });
    // HUD
    layers.ui((c) => { drawHud(c); G.guide?.draw(c, game, dt); });
  };

  // mynten flyger till kassan när man trycker Hämta, och kassan räknas upp när de landar (apprapporten 21 dec, a105)
  const flyg = { mynt: [], kvar: 0 };
  G.myntTill = (x, y, kr) => {
    if (!(kr > 0)) return;
    const n = Math.min(12, 5 + Math.floor(kr / 600)), now = performance.now() / 1000;
    for (let i = 0; i < n; i++) flyg.mynt.push({ x0: x + ((i * 7) % 11) - 5, y0: y + ((i * 5) % 7) - 3, t0: now + i * 0.06, dur: 0.6 + (i % 3) * 0.06, kr: kr / n, sist: i === n - 1 });
    flyg.kvar += kr;
  };
  game.drawMynt = (c) => {
    if (!flyg.mynt.length) return;
    const now = performance.now() / 1000, tx = ui.safeL + 3 + 10, ty = 3 + 9;
    flyg.mynt = flyg.mynt.filter((m) => {
      const k = (now - m.t0) / m.dur;
      if (k < 0) return true;
      if (k >= 1) { flyg.kvar = Math.max(0, flyg.kvar - m.kr); if (m.sist) { flyg.kvar = Math.max(0, Math.round(flyg.kvar)); play('coin'); } else if (Math.random() < 0.4) play('tap'); return false; }
      const e = k * k * (3 - 2 * k), cx = (m.x0 + tx) / 2 + 30, cy = Math.min(m.y0, ty) - 30;
      const x = Math.round((1 - e) * (1 - e) * m.x0 + 2 * (1 - e) * e * cx + e * e * tx), y = Math.round((1 - e) * (1 - e) * m.y0 + 2 * (1 - e) * e * cy + e * e * ty);
      const bw = [8, 6, 2, 6][Math.floor((now * 14 + m.x0) % 4)];   // myntet snurrar
      c.fillStyle = '#35222c'; c.fillRect(x - (bw >> 1) - 1, y - 4, bw + 2, 8); c.fillRect(x - (bw >> 1), y - 5, bw, 10);
      c.fillStyle = '#ffe272'; c.fillRect(x - (bw >> 1), y - 4, bw, 8);
      c.fillStyle = '#fffdf6'; if (bw > 2) c.fillRect(x - (bw >> 1), y - 3, 1, 4);
      c.fillStyle = '#c98a2e'; if (bw > 2) c.fillRect(x + (bw >> 1) - 1, y - 2, 1, 5);
      return true;
    });
  };
  function drawHud(c) {
    const W = ui.W, H = ui.H, L0 = ui.safeL + 3, R0 = W - ui.safeR - 3;
    game.rects = {};   // var guidens knappar ligger i den här bildrutan (js/guide.js)
    // ---- översta raden ----
    // kassan: hela rutan är en knapp med «+» som öppnar butiken på kassapåsarna (apprapporten 17 dec, u1)
    const cs = fmt(Math.round(S.cash - flyg.kvar)) + ' kr', cw0 = tw(cs) + 24 + 12;
    chip(c, L0, 3, 'coin', cs, S.cash < 0 ? C.red : C.ink, cw0);
    { const px = L0 + cw0 - 13, pr = isDown(L0, 0, cw0, HUD_TOP) ? 1 : 0; c.fillStyle = C.ink; c.fillRect(px - 1, 5 + pr, 12, 14); c.fillStyle = C.green2; c.fillRect(px, 6 + pr, 10, 12); c.fillStyle = C.white; c.fillRect(px + 4, 8 + pr, 2, 8); c.fillRect(px + 1, 11 + pr, 8, 2); }
    ui.hit(L0, 0, cw0, HUD_TOP, () => G.openShop('kassa1', 'kassa'));
    game.rects.cash = [L0, 0, cw0, HUD_TOP];
    chip(c, L0 + cw0 + 3, 3, 'star', t('Rykte') + ' ' + Math.floor(S.rep));
    const per = periodAt(S.min);
    const perName = { arrive: t('Morgon'), lesson: t('Lektion'), break: t('Rast'), lunch: t('Lunch'), home: t('Hemgång') }[per.kind];
    const calX = L0 + cw0 + 3 + tw(t('Rykte') + ' 100') + 27;
    // höger: meny, butik, paus, fart och ön – med text under, och träffytan 28×28 (≈ 44 pt på iPhone)
    let hx = R0 - 24;
    hudBtn(c, hx, 'gear', t('Meny'), () => G.openPause()); hx -= HUD_STEP;
    hudBtn(c, hx, 'bag', t('Butik'), () => G.openShop(null, G.offerOn?.() ? 'hud_erbjudande' : 'hud'), {}); hx -= HUD_STEP;
    hudBtn(c, hx, sim.paused ? 'play' : 'pause', sim.paused ? t('Spela') : t('Paus'), () => { sim.paused = !sim.paused; }); hx -= HUD_STEP;
    hudBtn(c, hx, 'fast', t('Fart'), () => { sim.speed = sim.speed >= 3 ? 1 : sim.speed + 1; sim.paused = false; }, { badge: sim.speed + 'x' }); hx -= HUD_STEP;
    // händelsen «Kunskapsön öppnar» (1.4): ön-knappen med prick när dagens gåva väntar
    if (eventActive()) { hudBtn(c, hx, 'island', t('Ön'), () => G.menus.show('event'), { dot: giftOpen() || G.missionReady?.() }); if (isNew('event')) nyBadge(c, hx - 8, 0); hx -= HUD_STEP; }
    chip(c, calX, 3, 'calendar', `${t('T{0} D{1}', S.term, Math.min(S.termDay, sim.termDays()))} ${hhmm(S.min)} ${perName}`, C.ink, Math.max(60, Math.min(120, hx + 20 - calX)));
    if (!st.T || sim.t - (st.Tt || 0) > 3) { st.T = totals(G); st.Tt = sim.t; }
    // ---- nästa mål (post-it): en knapp med stor text, 26 px hög (≈ 44 pt) ----
    if (!st.mode) {
      const ns = nextStep();
      const ny = HUD_TOP + 1, nh = 24;
      const nw = Math.min(Math.max(120, Math.floor((R0 - L0) * 0.5)), tw(ns.txt, true) + 24);
      const nd = isDown(L0, ny, nw, nh + 2) ? 1 : 0;
      notePanel(c, L0, ny + nd, nw, nh);
      text(c, fit(ns.txt, nw - 22, true), L0 + 6, ny + 9 + nd, { big: true, color: C.ink });
      // en liten pil till höger visar att lappen går att trycka på
      { const ax = L0 + nw - 11, ay = ny + 8 + nd; c.fillStyle = C.ink; c.fillRect(ax, ay, 2, 9); c.fillRect(ax + 2, ay + 1, 2, 7); c.fillRect(ax + 4, ay + 2, 2, 5); c.fillRect(ax + 6, ay + 3, 1, 3); }
      ui.hit(L0, ny, nw, nh + 2, () => { game.noteTapped = true; ns.go(); });
      game.rects.note = [L0, ny, nw, nh + 2];
      // stjärnorna i den här skolan – träffytan lika hög som lappen
      stars(c, L0 + nw + 4, ny + 6, S.stars.filter(Boolean).length, 3, 12);
      ui.hit(L0 + nw + 2, ny, 44, nh + 2, () => openPanel('goals'));
      // önskemålet: en rosa lapp med hur många dagar som är kvar
      const ws = sim.events?.wishShort?.();
      if (ws) {
        // kort: «Önskan: Hopprep · 2 dagar» med en ikon för vad som önskas; trycket visar hela önskan och öppnar rätt ruta
        const d = sim.events.wishDays(), s = `${ws.txt} · ${d === 1 ? t('sista dagen') : t('{0} dagar', d)}`;
        const ww = Math.min(220, tw(s) + 22), wy = ny + nh + 4;
        c.fillStyle = C.ink; c.fillRect(L0 - 1, wy, ww + 2, 18); c.fillStyle = d === 1 ? '#ffb3a8' : '#f9c8dc'; c.fillRect(L0, wy + 1, ww, 16);
        icon(c, ws.icon, L0 + 1, wy + 1);
        text(c, fit(s, ww - 20), L0 + 17, wy + 7, { color: C.ink });
        ui.hit(L0 - 1, wy - 1, ww + 2, 22, () => { openPanel(S.wish.go, S.wish.kind === 'yard' ? 'yard' : null); toast(sim.events.wishText() + ' (+' + fmt(S.wish.pay) + ' kr)', 3.5); });
      }
    }
    // rum som saknar personal får en röd lapp mitt i rummet («Ingen lärare»)
    if (!st.mode && !st.panel) for (const ro of L.roles) for (const { q } of lacking(ro)) {
      const [ux, uy] = toUi((q.x + q.w / 2) * T, (q.y + q.h - 0.8) * T), s0 = ro === 'teacher' ? t('Ingen lärare') : t('Ingen personal!'), lw = tw(s0) + 8;
      const lx = Math.round(ux - lw / 2), ly = Math.round(uy - 5);
      if (ly < HUD_TOP + 28 || ly > barY() - 12 || lx < 0 || lx + lw > W) continue;
      const blink = Math.floor(performance.now() / 600) % 2;
      c.fillStyle = C.ink; c.fillRect(lx - 1, ly - 1, lw + 2, 12); c.fillStyle = blink ? C.red : '#ae343c'; c.fillRect(lx, ly, lw, 10);
      text(c, s0, lx + 4, ly + 3, { color: '#fffdf6' });
      ui.hit(lx - 1, ly - 1, lw + 2, 12, () => openPanel('staff', ro));
    }
    // ---- knapparna längst ner: 26 px höga (≈ 44 pt), ovanför hemlinjen ----
    if (!st.mode) {
      const items = [['build', 'hammer', t('Bygg')], ['decor', 'plant', t('Inred')], ['staff', 'teacher', t('Personal')], ['research', 'flask', t('Forska')], ['students', 'student', t('Elever')], ['goals', 'trophy', t('Mål')]];
      const bw = Math.min(78, Math.floor((R0 - L0 - 5 * 2) / items.length)), bh = BAR_H, y = barY();
      const total = items.length * bw + (items.length - 1) * 2;
      let x = L0 + Math.floor((R0 - L0 - total) / 2);
      for (const [id, ic, label] of items) {
        const active = st.panel === id;
        const dot = id === 'research' ? needsResearchDot() : id === 'staff' ? needsStaffDot() : id === 'goals' ? (isNew('tab_prest') || prestAttHamta(st.T) > 0 || SET_ORDER.some((k) => setComplete(k) && !meta.sets[k]) || rektorAttHamta(S, rektorLage()) > 0) : false;
        button(c, x, y, bw, bh, '', () => (st.panel === id ? closePanel() : openPanel(id, id === 'staff' ? firstRole() : null)), { color: active ? 'green' : 'yellow' });
        game.rects['bar:' + id] = [x, y, bw, bh];
        // blyertspennan: suddet till vänster (~6 px) och spetsen till höger (~6 px) – ikon och text på en rad mellan dem
        const inner = bw - 14, lw = tw(label), showL = 18 + lw <= inner;
        const cx0 = x + 7 + ((inner - (showL ? 18 + lw : 16)) >> 1), pr = isDown(x, y, bw, bh) ? 1 : 0;
        icon(c, id === 'decor' ? 'heart' : ic, cx0, y + ((bh - 16) >> 1) + pr);
        if (showL) text(c, label, cx0 + 18, y + ((bh - 5) >> 1) + pr, { color: active ? C.white : C.ink, shadow: active ? '#00000055' : null });
        if (dot) { c.fillStyle = C.ink; c.fillRect(x + bw - 7, y - 1, 7, 7); c.fillStyle = C.red; c.fillRect(x + bw - 6, y, 5, 5); }
        else if (id === 'build' && L.rooms.some((k) => ROOMS[k].isNew && isNew('rum_' + k))) nyBadge(c, x + bw - 16, y - 5);
        x += bw + 2;
      }
    }
    // ---- meddelanden ----
    if (!st.panel && !st.report) {
      let y = barY() - 7 - 11 * st.ticker.length;
      for (const m of st.ticker.slice().reverse()) {
        const col = m.kind === 'good' ? C.green : m.kind === 'bad' ? C.red : m.kind === 'warn' ? '#ae343c' : C.ink;
        const s = fit(m.txt, Math.min(260, R0 - L0 - 10));
        const mw = tw(s) + 8;
        const x = R0 - mw;
        c.fillStyle = m.kind === 'warn' ? '#ffe272' : C.paper; c.fillRect(x, y, mw, 10); c.fillStyle = C.ink; c.fillRect(x, y + 10, mw, 1);
        text(c, s, x + 4, y + 3, { color: col });
        if (m.at) ui.hit(x, y, mw, 10, () => centerOn(m.at[0], m.at[1]));
        y += 11;
      }
    }
    if (st.mode === 'build') drawBuildBar(c);
    if (st.mode === 'decor') drawDecorBar(c);
    if (st.mode === 'move') drawMoveBar(c);
    if (st.sel && !st.panel && !st.mode) drawSelCard(c);
    if (st.panel) { if (st.popFor !== st.panel) { st.popFor = st.panel; st.popT = performance.now(); } const pp = popIn(c, st.popT, ui.W / 2, ui.H / 2); drawPanel(c); if (pp) c.restore(); } else st.popFor = null;
    if (st.toast) {
      // under lappen (som är 26 hög sedan 1.6); \n ger en ny rad
      const parts = st.toast.txt.split('\n'), mw = Math.min(W - 60, Math.max(...parts.map((p) => tw(p, true))) + 16);
      const kn = st.toast.knapp, mw2 = kn ? Math.max(mw, 120) : mw;
      const lines = parts.flatMap((p) => wrap(p, mw2 - 12, true)).slice(0, 3), th = 8 + lines.length * 10 + (kn ? 28 : 0), ty = HUD_TOP + 30;
      chalkPanel(c, (W - mw2) >> 1, ty, mw2, th);
      lines.forEach((l, i) => text(c, l, W >> 1, ty + 6 + i * 10, { big: true, align: 'center', color: C.chalk }));
      if (kn) { button(c, (W >> 1) - 55, ty + th - 28, 110, 24, kn.label, kn.fn, { color: 'yellow', icon: 'coin', big: true }); game.rects.kassaKnapp = [(W >> 1) - 55, ty + th - 28, 110, 24]; }
    }
    const modal = st.report || st.star || st.borta || st.idrott || sim.events?.card || null;
    if (modal) { modal.popT ||= performance.now(); }
    const pm = modal ? popIn(c, modal.popT) : false;
    if (st.report) drawReport(c);
    else if (st.star) drawStar(c);
    else if (st.borta) drawBorta(c);
    else if (st.idrott) drawIdrott(c);
    else if (sim.events?.card) drawCard(c);
    if (pm) c.restore();
    if (st.confirm) { st.confirm.popT ||= performance.now(); const pc = popIn(c, st.confirm.popT); drawConfirm(c); if (pc) c.restore(); }
  }
  // Riv och Avskeda frågar först (apprapporten 17 dec, u5)
  function ask(title, body, yes, onYes) { st.confirm = { title, body, yes, onYes }; play('open'); }
  function askFire(p, after) {
    const R = ROLES[p.role], rm = w.rooms.get(p.room);
    const n = rm && rm.type === 'class' ? S.students.filter((q) => q.cls === rm.id).length : 0;
    ask(t('Avskeda {0}?', p.name.split(' ')[0]), n ? t('{0} elever blir utan lärare tills du anställer en ny.', n) : t('{0} slutar i dag.', t(R.name)), t('Ja, avskeda'), () => {
      if (!S.staff.includes(p)) return;
      sim.fire(p); play('riv'); after?.(); G.persist();
    });
  }
  function drawConfirm(c) {
    const q = st.confirm, W = ui.W, H = ui.H;
    ui.block(0, 0, W, H, () => {});
    c.fillStyle = '#1d152099'; c.fillRect(0, 0, W, H);
    const pw = Math.min(W - 40, 230), lines = wrap(q.body, pw - 20), ph = 62 + lines.length * 9;
    const px = (W - pw) >> 1, py = Math.max(10, (H - ph) >> 1);
    paperPanel(c, px, py, pw, ph, null, null);
    text(c, fit(q.title, pw - 16, true), W >> 1, py + 9, { big: true, align: 'center' });
    lines.forEach((l, i) => text(c, l, W >> 1, py + 24 + i * 9, { align: 'center', color: C.ink2 }));
    const by = py + ph - 32, bw = (pw - 30) >> 1;
    button(c, px + 10, by, bw, 26, q.yes, () => { const f = q.onYes; st.confirm = null; f(); }, { color: 'red', sound: false });
    button(c, px + 20 + bw, by, bw, 26, t('Avbryt'), () => { st.confirm = null; }, { color: 'yellow' });
    game.rects.confirmYes = [px + 10, by, bw, 26]; game.rects.confirmNo = [px + 20 + bw, by, bw, 26];
  }
  // HUD-måtten (apprapporten 17 dec): övre raden 28 px hög, knapparna längst ner 26 px och ovanför hemlinjen
  const HUD_TOP = 31, HUD_STEP = 31, BAR_H = 26;
  const barY = () => ui.H - (ui.safeB || 0) - BAR_H - 2;
  // ikonknapp i övre raden med text under – hela rutan (ikon + text) är träffytan
  function hudBtn(c, x, ic, label, f, o = {}) {
    const hx = x - 4, hw = 28, pr = isDown(hx, 0, hw, HUD_TOP) ? 1 : 0;
    nine(c, 'btn_yellow' + (pr ? '_down' : ''), x, 2, 20, 20);
    icon(c, ic, x + 2, 4 + pr);
    if (o.dot) { c.fillStyle = C.ink; c.fillRect(x + 13, 1, 7, 7); c.fillStyle = C.red; c.fillRect(x + 14, 2, 5, 5); }
    if (o.badge) { const bw = tw(o.badge) + 4; c.fillStyle = C.ink; c.fillRect(x + 22 - bw, 15, bw, 8); text(c, o.badge, x + 24 - bw, 17, { color: C.gold }); }
    const lw = tw(label), lx = x + 10 - (lw >> 1);
    c.fillStyle = '#35222ccc'; c.fillRect(lx - 2, 23, lw + 4, 8);
    text(c, label, lx, 24, { color: C.white });
    ui.hit(hx, 0, hw, HUD_TOP, f);
  }
  function chip(c, x, y, ic, s, color = C.ink, w0 = 0) {
    const w1 = w0 || tw(s) + 24;
    nine(c, 'panel_paper', x, y, w1, 18);
    icon(c, ic, x + 2, y + 1);
    text(c, fit(s, w1 - 22), x + 20, y + 7, { color });
  }
  const firstRole = () => L.roles.find((r) => ROLES[r].room === null || [...w.rooms.values()].some((rm) => rm.type === ROLES[r].room && !S.staff.some((p) => p.room === rm.id && p.role === r)) ) || L.roles[0];
  // lärare som har gått en termin och inte valt ämne än (apprapporten 21 dec, m104)
  const kanValjaAmne = () => S.staff.filter((p) => p.role === 'teacher' && !p.amne && (p.erf || 0) >= 1);
  function visaAmneskort() {
    const p = kanValjaAmne()[0]; if (!p) return;
    const a = sim.agents.get('p' + p.id), rm = w.rooms.get(p.room);
    st.sel = { kind: 'agent', id: 'p' + p.id }; play('open');
    if (a) centerOn(a.x, a.y); else if (rm) centerOn(rm.x + rm.w / 2, rm.y + rm.h / 2);
  }
  function needsStaffDot() { return kanValjaAmne().length > 0 || [...w.rooms.values()].some((r) => ROOMS[r.type].staff && !S.staff.some((p) => p.room === r.id)); }
  function needsResearchDot() { return [...w.rooms.values()].some((r) => r.type === 'lab') && !S.research.cur && sim.availableResearch().length > 0; }

  // ---- byggläget: rad längst ner ----
  // byggläget (apprapporten 17 dec, u8): ett stort handtag med pilar i rummets hörn, och en hand som visar dragningen en gång
  function drawHandle(c, g) {
    const [hx, hy] = handleUi(g), x = Math.round(hx) - 10, y = Math.round(hy) - 10, p = drag?.what === 'resize' ? 1 : 0;
    c.fillStyle = C.ink; c.fillRect(x - 1, y - 1, 22, 22);
    c.fillStyle = p ? C.gold : '#fffdf6'; c.fillRect(x, y, 20, 20);
    c.fillStyle = p ? '#dc922e' : C.gold; c.fillRect(x + 1, y + 1, 18, 18);
    // diagonal dubbelpil ↖↘
    c.fillStyle = C.ink;
    for (let i = 0; i < 10; i++) c.fillRect(x + 5 + i, y + 5 + i, 1, 1), c.fillRect(x + 5 + i, y + 6 + i, 1, 1);
    c.fillRect(x + 4, y + 4, 5, 2); c.fillRect(x + 4, y + 4, 2, 5);
    c.fillRect(x + 11, y + 14, 5, 2); c.fillRect(x + 14, y + 11, 2, 5);
  }
  function hand(c, x, y) {   // pekande hand, 12×14, fingertoppen i (x, y)
    const rows = ['...##.......', '..#oo#......', '..#oo#......', '..#oo###....', '..#oo#oo##..', '###oo#oo#o#.', '#o#oooooo#o#', '#oooooooooo#', '.#ooooooooo#', '.#ooooooooo#', '..#oooooooo#', '..#ooooooo#.', '...#######..'];
    rows.forEach((r, j) => { for (let i = 0; i < r.length; i++) if (r[i] !== '.') { c.fillStyle = r[i] === '#' ? C.ink : '#fffdf6'; c.fillRect(x - 3 + i, y + j, 1, 1); } });
  }
  function drawHandHint(c, g) {
    if (g.yard || !isNew('hand_resize')) return;
    const now = performance.now() / 1000; st.handT0 ||= now; const ht = now - st.handT0;
    if (ht > 4.5 || (drag && drag.what === 'resize')) { seen('hand_resize'); return; }
    const k = (ht % 1.5) / 1.5, e = k < 0.2 ? 0 : k > 0.8 ? 1 : (k - 0.2) / 0.6;
    const [hx, hy] = handleUi(g);
    hand(c, Math.round(hx + 2 + e * 22), Math.round(hy + 4 + e * 16));
  }
  function drawBuildBar(c) {
    const g = st.ghost, W = ui.W, H = ui.H, def = ROOMS[g.type];
    if (!g.yard) { drawHandle(c, g); drawHandHint(c, g); }
    const y = barY();
    const ok = g.chk.ok, cost = g.chk.cost || 0;
    const msg = g.yard ? (ok ? `${t(YARD[g.yard].name)}  ${fmt(cost)} kr` : t(g.chk.why)) : ok ? `${t(def.name)} ${g.w}x${g.h - 1}  ${fmt(cost)} kr` : t(g.chk.why);
    const mw = Math.min(W - 160, tw(msg, true) + 16);
    chalkPanel(c, (W - mw) >> 1, HUD_TOP + 2, mw, 18);
    text(c, fit(msg, mw - 10, true), W >> 1, HUD_TOP + 8, { big: true, align: 'center', color: ok ? C.chalk : '#ff9a8a' });
    { const hs = g.yard ? t('Dra lekplatsen dit du vill ha den.') : t('Dra rummet. Dra i hörnet för storlek. Vrid flyttar dörren.'), hw = tw(hs) + 10; c.fillStyle = '#35222ccc'; c.fillRect((W - hw) >> 1, HUD_TOP + 21, hw, 11); text(c, hs, W >> 1, HUD_TOP + 24, { align: 'center', color: C.white }); }
    const bx0 = g.yard ? (W >> 1) - 92 : (W >> 1) - 138;
    button(c, bx0, y, 88, BAR_H, t('Bygg'), confirmBuild, { color: 'green', icon: 'check', disabled: !ok || S.cash < cost, sub: ok && S.cash < cost ? t('Fattas {0} kr', fmt(cost - S.cash)) : null, onDisabled: ok && S.cash < cost ? () => pengarSaknas(cost) : null });
    game.rects.buildok = [bx0, y, 88, BAR_H];
    if (!g.yard) button(c, bx0 + 92, y, 88, BAR_H, t('Vrid'), turnGhost, { color: 'blue', sound: false });
    button(c, bx0 + (g.yard ? 96 : 184), y, 88, BAR_H, t('Avbryt'), () => { st.mode = null; st.ghost = null; }, { color: 'red', icon: 'close' });
  }
  function drawDecorBar(c) {
    const d = DECOR[st.decor], W = ui.W, H = ui.H;
    const msg = `${t(d.name)} ${d.iap ? '' : fmt(d.price) + ' kr'}`;
    const mw = Math.min(W - 160, tw(msg, true) + 16);
    chalkPanel(c, (W - mw) >> 1, HUD_TOP + 2, mw, 18);
    text(c, msg, W >> 1, HUD_TOP + 8, { big: true, align: 'center', color: C.chalk });
    text(c, d.wall ? t('Tryck på en vägg för att hänga upp.') : t('Tryck på golvet där den ska stå.'), W >> 1, HUD_TOP + 24, { align: 'center', color: C.white, shadow: C.ink });
    button(c, (W >> 1) - 44, barY(), 88, BAR_H, t('Klar'), () => { st.mode = null; }, { color: 'green', icon: 'check' });
  }

  function drawMoveBar(c) {
    const o = w.objs.get(st.moveId), W = ui.W, H = ui.H;
    if (!o) { st.mode = null; return; }
    const msg = t('Flytta: {0}', t(DECOR[o.deco].name));
    const mw = Math.min(W - 160, tw(msg, true) + 16);
    chalkPanel(c, (W - mw) >> 1, HUD_TOP + 2, mw, 18);
    text(c, fit(msg, mw - 10, true), W >> 1, HUD_TOP + 8, { big: true, align: 'center', color: C.chalk });
    text(c, DECOR[o.deco].wall ? t('Tryck på en vägg för att hänga upp.') : t('Tryck på golvet där den ska stå.'), W >> 1, HUD_TOP + 24, { align: 'center', color: C.white, shadow: C.ink });
    button(c, (W >> 1) - 44, barY(), 88, BAR_H, t('Avbryt'), () => { st.mode = null; }, { color: 'red', icon: 'close' });
  }

  // ---- rutan för det markerade ----
  function drawSelCard(c) {
    const s = st.sel, W = ui.W;
    const x = W - ui.safeR - 150, y = HUD_TOP + 9, w0 = 146;   // krysset hamnar under Meny-knappens text
    if (s.kind === 'agent') {
      let a = sim.agents.get(s.id);
      // personalens kort går att öppna även när de har gått hem, t.ex. från betyget (m104)
      if (!a && s.id[0] === 'p') { const p = S.staff.find((q) => 'p' + q.id === s.id), rm = p && w.rooms.get(p.room); if (p) a = { kind: 'p', ref: p, x: rm ? rm.x + rm.w / 2 : w.bx + 2, y: rm ? rm.y + rm.h / 2 : w.by + 2 }; }
      if (!a) { st.sel = null; return; }
      if (a.kind === 'd') {
        const P = PETS[a.ref.pet];
        const inner = paperPanel(c, x, y, w0, 58, null, () => { st.sel = null; });
        const im = charImg(P.sprite); if (im) c.drawImage(im, 48, 0, 16, 16, inner.x, inner.y - 3, 16, 16);
        text(c, fit(t(P.name), inner.w - 20), inner.x + 18, inner.y, { big: true });
        para(c, t(P.desc), inner.x, inner.y + 14, inner.w, { color: C.ink2 });
        text(c, t('Klappad {0} gånger i den här skolan', S.stats.petted || 0), inner.x, inner.y + 36, { color: C.green });
      } else if (a.kind === 's') {
        const p = a.ref, r = w.rooms.get(p.cls), teacher = r && S.staff.find((q) => q.room === r.id);
        const mates = (p.friends || []).map((id) => S.students.find((q) => q.id === id)?.name).filter(Boolean);
        const fy = mates.length || p.foe ? 9 : 0;   // en rad för kompisarna
        const prov = G.lyxProvId() === p.id;   // p104: lappen på eleven som provar uniformen
        const h = (p.cond ? 104 : 72) + fy + (prov ? 42 : 0);
        const inner = paperPanel(c, x, y, w0, h, null, () => { st.sel = null; });
        text(c, p.name, inner.x, inner.y, { big: true });
        const fg = sim.forecast(p), g = fg || gradeOf(p.know);
        if (fg) { c.fillStyle = GRADE_COLOR[fg]; c.fillRect(inner.x + inner.w - 14, inner.y - 2, 12, 12); text(c, fg, inner.x + inner.w - 8, inner.y, { big: true, align: 'center', color: '#fff' }); text(c, t('prognos'), inner.x + inner.w - 16, inner.y + 1, { align: 'right', color: C.ink2 }); }
        text(c, teacher ? t('Klass hos {0}', teacher.name.split(' ')[0]) : t('Ingen lärare'), inner.x, inner.y + 11, { color: C.ink2 });
        if (sim.unruly(p)) text(c, t('Bråkig!'), inner.x + inner.w, inner.y + 11, { align: 'right', color: C.red });
        text(c, t('Kunskap'), inner.x, inner.y + 20); bar(c, inner.x + 40, inner.y + 19, inner.w - 42, p.know / 100, GRADE_COLOR[g]);
        text(c, t('Trivsel'), inner.x, inner.y + 29); bar(c, inner.x + 40, inner.y + 28, inner.w - 42, p.happy / 100, p.happy > 60 ? C.green2 : p.happy > 35 ? C.gold : C.red);
        text(c, t('Toa'), inner.x, inner.y + 38); bar(c, inner.x + 40, inner.y + 37, inner.w - 42, Math.min(1, p.toilet), p.toilet > 0.9 ? C.red : C.blue);
        if (fy) {
          const foe = p.foe && S.students.find((q) => q.id === p.foe)?.name;
          const s0 = mates.length ? t('Kompisar: {0}', mates.join(', ')) : t('Osams med {0}', foe || '?');
          text(c, fit(s0, inner.w), inner.x, inner.y + 47, { color: mates.length ? C.green : C.red });
        }
        if (p.cond) {
          const Cd = CONDITIONS[p.cond.id];
          if (p.cond.diag) {
            icon(c, Cd.icon, inner.x, inner.y + 47 + fy);
            text(c, t(Cd.name), inner.x + 15, inner.y + 49 + fy, { color: C.red });
            const tr = sim.treatRoomFor(p.cond.id);
            const where = tr.room ? t('Går till {0}', t(ROOMS[tr.room.type].name)) : tr.why === 'research' ? t('Botemedel saknas – forska!') : tr.why === 'room' ? t('Bygg {0}!', t(ROOMS[tr.type].name)) : t('Anställ: {0}', t(ROLES[tr.role].name));
            para(c, t(Cd.desc), inner.x, inner.y + 59 + fy, inner.w, { color: C.ink2 });
            text(c, fit(where, inner.w), inner.x, inner.y + 75 + fy, { color: tr.room ? C.green : C.red });
          } else text(c, t('Mår inte bra – läraren undersöker'), inner.x, inner.y + 49 + fy, { color: C.ink2 });
        }
        if (prov) {
          const ly = inner.y + inner.h - 40, kop = () => { st.sel = null; G.openShop('lyx', 'lyx_prov'); };
          icon(c, 'star', inner.x - 2, ly);
          para(c, t('Lyxpaketet: uniformer till alla, {0}', priceText('lyx')), inner.x + 15, ly + 1, inner.w - 15, { color: C.ink, lh: 7 });
          button(c, inner.x, inner.y + inner.h - 21, inner.w, 21, t('Lyxpaketet') + ' · ' + priceText('lyx'), kop, { color: 'blue', big: false });
        }
      } else {
        const p = a.ref, R = ROLES[p.role], tr = TRAITS.find((q) => q.id === p.trait);
        // lärarkortet (apprapporten 21 dec, u102): stjärnorna under krysset, ämnena 2×2 med vad de ger, luft före Avskeda
        const valjAmne = p.role === 'teacher' && !p.amne && (p.erf || 0) >= 1;
        const wk = valjAmne ? 196 : w0, xk = valjAmne ? x - (wk - w0) : x;   // bredare när ämnena ska väljas, så att «+lärande och trivsel» får plats
        const inner = paperPanel(c, xk, y, wk, 142 + (valjAmne ? 42 : 0), null, () => { st.sel = null; });
        text(c, fit(p.name, inner.w - 14), inner.x, inner.y, { big: true });
        text(c, t(R.name), inner.x, inner.y + 11, { color: C.ink2 });
        stars(c, inner.x + inner.w - 50, inner.y + 9, p.skill, 5, 10);
        text(c, `${t(tr.name)}: ${t(tr.desc)}`, inner.x, inner.y + 20, { color: C.ink2 });
        text(c, t('Ork'), inner.x, inner.y + 30); bar(c, inner.x + 30, inner.y + 29, inner.w - 32, p.energy, p.energy > 0.35 ? C.green2 : C.red);
        const r = w.rooms.get(p.room);
        text(c, r ? t('Arbetar i: {0}', t(ROOMS[r.type].name)) : (R.room ? t('Saknar rum!') : t('Går runt i skolan')), inner.x, inner.y + 40, { color: r || !R.room ? C.ink : C.red });
        text(c, t('Lön {0} kr/dag', p.salary), inner.x, inner.y + 49);
        // utveckling (apprapporten 17 dec, s7): erfarenhet, ämne och kurs
        const erf = p.erf || 0, eb = Math.round(erfBonus(erf) * 1000) / 10, ebTxt = eb ? '+' + dec(eb) + ' %' : '';
        const erfTxt = erf === 1 ? t('Erfarenhet: 1 termin ({0})', t(ERF_STEG(erf))) : t('Erfarenhet: {0} terminer ({1})', erf, t(ERF_STEG(erf)));
        text(c, fit(erfTxt, inner.w - (ebTxt ? tw(ebTxt) + 4 : 0)), inner.x, inner.y + 59, { color: erf >= 2 ? C.green : C.ink2 });
        if (ebTxt) text(c, ebTxt, inner.x + inner.w, inner.y + 59, { align: 'right', color: C.green });
        let yy = inner.y + 68;
        if (p.role === 'teacher') {
          const am = AMNEN.find((q) => q.id === p.amne);
          if (am) { icon(c, am.icon, inner.x, yy - 2, 8); text(c, fit(t('Ämne: {0} ({1})', t(am.name), t(am.desc)), inner.w - 10), inner.x + 10, yy); }
          else if (erf >= 1) {
            text(c, t('Välj ämne:'), inner.x, yy);
            const bw = Math.floor((inner.w - 2) / 2), bh = 22;
            AMNEN.forEach((q, i) => {
              const bx = inner.x + (i % 2) * bw, by = yy + 8 + (i >> 1) * (bh + 2);
              button(c, bx, by, bw - 2, bh, t(q.name), () => { p.amne = q.id; play('star'); G.persist(); toast(t('{0} undervisar nu i {1}: {2}', p.name.split(' ')[0], t(q.name), t(q.desc)), 3); G.st8('amne_' + q.id); }, { color: 'blue', big: false, sub: fit(t(q.desc), bw - 6) });
              if (!game.rects['amne:' + i]) game.rects['amne:' + i] = [bx, by, bw - 2, bh];
            });
            yy += 2 * (bh + 2) + 2;
          } else text(c, fit(t('Väljer ämne efter första terminen'), inner.w), inner.x, yy, { color: C.ink2 });
        }
        yy += 12;
        if (p.kurs) para(c, t('Går en kurs i personalrummet: +1 stjärna när terminen är slut'), inner.x, yy, inner.w, { color: C.green, lh: 7 });
        else if (p.skill < 5) {
          const pris = kursPris(p.skill, S.level), harRum = [...w.rooms.values()].some((q) => q.type === 'staff');
          button(c, inner.x, yy, inner.w, 16, t('Kurs: {0} kr (+1 stjärna)', fmt(pris)), () => {
            S.cash -= pris; p.kurs = true; play('buy'); G.persist(); G.st8('kurs_' + p.role);
            sim.float(Math.round(a.x), Math.round(a.y) - 1, '-' + fmt(pris), '#dc4c44', true);
            toast(t('{0} går en kurs i personalrummet. Klar när terminen är slut.', p.name.split(' ')[0]), 3);
          }, { color: 'green', big: false, disabled: !harRum || S.cash < pris, onDisabled: () => (harRum ? pengarSaknas(pris) : toast(t('Bygg ett personalrum först: där går personalen sina kurser'), 3)) });
          game.rects.kurs = [inner.x, yy, inner.w, 16];
        } else text(c, t('Högsta nivån: 5 stjärnor'), inner.x, yy + 4, { color: C.green });
        button(c, inner.x, inner.y + inner.h - 17, inner.w, 16, t('Avskeda'), () => askFire(p, () => { st.sel = null; }), { color: 'red' });
      }
    } else if (s.kind === 'room') {
      const r = w.rooms.get(s.id); if (!r) { st.sel = null; return; }
      const def = ROOMS[r.type];
      const inner = paperPanel(c, x, y, w0, (r.type === 'class' ? 134 : r.type === 'cafe' ? 132 : 114) + 34, null, () => { st.sel = null; });
      icon(c, def.icon, inner.x, inner.y - 3);
      text(c, t(def.name), inner.x + 18, inner.y, { big: true });
      let yy = inner.y + 14;
      const staff = S.staff.filter((p) => p.room === r.id);
      if (def.staff) { text(c, staff.length ? staff.map((p) => p.name.split(' ')[0]).join(', ') : t('Ingen personal!'), inner.x, yy, { color: staff.length ? C.ink : C.red }); yy += 9; }
      if (r.type === 'class') {
        const n = S.students.filter((q) => q.cls === r.id).length;
        text(c, t('{0} elever, {1} bänkar', n, sim.deskCount(r)), inner.x, yy); yy += 9;
        // lärtakten som en stapel med vad som höjer den (apprapporten 17 dec, m11)
        const lr = sim.learnRate(r);
        text(c, t('Lärtakt {0} %', Math.round(lr * 100)), inner.x, yy);
        const nu = sim.unrulyIn(r);
        if (nu) text(c, t('{0} bråkiga', nu), inner.x + inner.w, yy, { align: 'right', color: C.red });
        yy += 8; bar(c, inner.x, yy, inner.w, Math.min(1, lr / 1.6), lr >= 1 ? C.green2 : lr >= 0.7 ? C.gold : C.red, 5); yy += 8;
        para(c, t('Höjs av: skicklig lärare, glada elever, inredning'), inner.x, yy, inner.w, { color: C.ink2 }); yy += 18;
        // utflykt (apprapporten 17 dec, s8): en per klass och termin
        const u = sim.utflyktFor(r.id), by = inner.y + inner.h - 53;
        if (u) text(c, fit(u.klar ? t('Utflykt gjord: {0}', t(u.mal)) : u.day === S.day && S.phase === 'day' ? t('På utflykt i dag: {0}', t(u.mal)) : t('Utflykt till {0} nästa skoldag', t(u.mal)), inner.w), inner.x, by + 5, { color: C.green });
        else if (n) {
          const pris = sim.utflyktPris(r.id);
          button(c, inner.x, by, inner.w, 16, t('Utflykt: {0} kr', fmt(pris)), () => {
            const b = sim.bokaUtflykt(r.id); if (!b) return;
            play('buy'); G.persist(); G.st8('utflykt');
            toast(t('Klassen åker till {0} nästa skoldag och kommer tillbaka gladare och klokare.', t(b.mal)), 3.5);
          }, { color: 'green', big: false, icon: 'island', disabled: S.cash < pris, onDisabled: () => pengarSaknas(pris) });
          game.rects.utflykt = [inner.x, by, inner.w, 16];
        }
      }
      if (['nurse', 'principal', 'counsel', 'psych'].includes(r.type)) { text(c, t('I kö: {0}', sim.queueLen(r)), inner.x, yy); yy += 9; }
      if (r.type === 'cafe') {   // skolmaten (s104): veckans meny och knappen för att byta
        text(c, fit(t('Veckans meny: {0}', t(sim.meny().name)), inner.w), inner.x, yy, { color: C.green }); yy += 9;
        button(c, inner.x, inner.y + inner.h - 53, inner.w, 16, t('Byt meny'), () => { st.sel = null; sim.events.visaMeny(); }, { color: 'green', big: false });
        game.rects.meny = [inner.x, inner.y + inner.h - 53, inner.w, 16];
      }
      if (r.type !== 'class') para(c, t(def.desc), inner.x, yy, inner.w, { color: C.ink2 });
      // rusta upp: rummets nivå som fem stjärnor och knappen till nästa nivå (balansrundan 23 dec)
      {
        const rp = sim.rustPris(r), ry = inner.y + inner.h - (r.type === 'class' || r.type === 'cafe' ? 53 : 35) - 24;
        stars(c, inner.x, ry - 11, 1 + (r.niva || 0), 5, 9);
        if (rp == null) text(c, fit(t('Högsta nivån: 5 stjärnor'), inner.w), inner.x, ry + 8, { color: C.green });
        else button(c, inner.x, ry, inner.w, 22, t('Rusta upp: {0} kr', fmt(rp)), () => {
          if (!sim.rusta(r)) return;
          sim.float(r.x + r.w / 2 - 0.5, r.y + 1, '-' + fmt(rp), '#d9493d', true);
          (sim.bygg ||= []).push({ x: r.x, y: r.y, w: r.w, h: r.h, t0: performance.now() });
          play('build'); G.persist(); G.st8('rusta_' + r.niva);
          toast(t('{0} har nu nivå {1} av {2}', t(def.name), 1 + r.niva, 5), 2.6);
          if (!sim.rustNasta()) window.balans8?.ingetAttKopa();
        }, { color: 'green', big: false, sub: { larande: t('+lärande'), behandling: t('Hjälper eleverna snabbare'), forskning: t('Labbet forskar snabbare'), trivsel: t('+trivsel') }[sim.rustSlag(r)], disabled: S.cash < rp, onDisabled: () => pengarSaknas(rp) });
        game.rects.rusta = [inner.x, ry, inner.w, 22];
      }
      button(c, inner.x, inner.y + inner.h - 35, inner.w, 16, t('Vrid (flytta dörren)'), () => {
        if (turnRoom(w, r)) { play('build'); sim.afterBuild(); G.persist(); }
        else { play('fel'); toast(t('Dörren får inte plats på någon annan vägg här')); }
      }, { color: 'blue', sound: false });
      button(c, inner.x, inner.y + inner.h - 17, inner.w, 16, t('Riv (+{0} kr)', fmt(Math.round(r.cost * ECON.refund))), () => {
        const n = r.type === 'class' ? S.students.filter((q) => q.cls === r.id).length : 0;
        ask(t('Riva {0}?', t(def.name)), n ? t('{0} elever blir utan klass och slutar.', n) : t('Du får tillbaka {0} kr.', fmt(Math.round(r.cost * ECON.refund))), t('Ja, riv'), () => {
          if (!w.rooms.get(r.id)) return;
          const back = demolishRoom(w, r); S.cash += back; play('riv'); st.sel = null;
          for (const st0 of S.students) if (st0.cls === r.id) st0.cls = 0;
          S.students = S.students.filter((q) => q.cls !== 0 || false);
          sim.afterBuild(); G.persist();
        });
      }, { color: 'red' });
    } else if (s.kind === 'obj' && w.objs.get(s.id)?.yard) {
      const o = w.objs.get(s.id), d = YARD[o.yard];
      const pl = o.spots.filter((q) => q.taken && sim.agents.get(q.taken)?.goal === 'play').length;
      const inner = paperPanel(c, x, y, w0, 66, null, () => { st.sel = null; });
      text(c, t(d.name), inner.x, inner.y, { big: true });
      text(c, t('{0} av {1} leker här', pl, d.slots.length), inner.x, inner.y + 11, { color: C.green });
      para(c, t(d.desc), inner.x, inner.y + 20, inner.w, { color: C.ink2 });
      button(c, inner.x, inner.y + inner.h - 16, inner.w, 16, t('Riv (+{0} kr)', fmt(Math.round(d.price * 0.5))), () => {
        ask(t('Riva {0}?', t(d.name)), t('Du får tillbaka {0} kr.', fmt(Math.round(d.price * 0.5))), t('Ja, riv'), () => {
          if (!w.objs.get(o.id)) return;
          removeObj(w, o); S.cash += Math.round(d.price * 0.5); play('riv'); st.sel = null; sim.afterBuild(); G.persist();
        });
      }, { color: 'red' });
    } else if (s.kind === 'obj' && OUT_NAME[w.objs.get(s.id)?.key] && !w.objs.get(s.id).deco) {
      const o = w.objs.get(s.id);
      const inner = paperPanel(c, x, y, w0, 50, null, () => { st.sel = null; });
      text(c, t(OUT_NAME[o.key]), inner.x, inner.y, { big: true });
      para(c, t('Ta bort den för att få plats på skolgården.'), inner.x, inner.y + 11, inner.w, { color: C.ink2 });
      button(c, inner.x, inner.y + inner.h - 16, inner.w, 16, t('Ta bort (50 kr)'), () => {
        if (S.cash < 50) { play('fel'); pengarSaknas(50); return; }
        removeObj(w, o); S.cash -= 50; play('riv'); st.sel = null; sim.afterBuild(); G.persist();
      }, { color: 'red', sound: false });
    } else if (s.kind === 'obj') {
      const o = w.objs.get(s.id); if (!o) { st.sel = null; return; }
      const d = DECOR[o.deco];
      const inner = paperPanel(c, x, y, w0, d.vending ? 86 : 76, null, () => { st.sel = null; });
      text(c, t(d.name), inner.x, inner.y, { big: true });
      para(c, t(d.desc), inner.x, inner.y + 11, inner.w, { color: C.ink2 });
      if (d.vending) text(c, t('Har sålt för {0} kr', fmt(o.earned || 0)), inner.x, inner.y + 30, { color: C.green });
      const half = (inner.w - 2) >> 1, by = inner.y + inner.h - 34;
      button(c, inner.x, by, d.rot ? half : inner.w, 16, t('Flytta'), () => startMove(o), { color: 'blue', sound: 'tap' });
      if (d.rot) button(c, inner.x + half + 2, by, inner.w - half - 2, 16, t('Vrid'), () => turnObj(o), { color: 'blue', sound: false });
      button(c, inner.x, inner.y + inner.h - 16, inner.w, 16, d.iap || d.reward ? t('Ta bort') : t('Sälj (+{0} kr)', Math.round(d.price * 0.5)), () => {
        removeObj(w, o); if (!d.iap && !d.reward) S.cash += Math.round(d.price * 0.5); play('riv'); st.sel = null; sim.afterBuild(); G.persist();
      }, { color: 'red', sound: false });
    }
  }

  // ---- de stora rutorna ----
  function drawPanel(c) {
    const W = ui.W, H = ui.H;
    // mellan HUD:ens övre rad (med text under ikonerna) och knappraden längst ner
    const pw = Math.min(W - ui.safeL - ui.safeR - 12, 320), py = HUD_TOP + 5, ph = Math.min(H - 60, barY() - 1 - py);
    const px = ((W - pw) >> 1);
    const titles = { build: t('Bygg'), decor: t('Inred'), staff: t('Personal'), research: t('Forskning'), students: t('Elever och betyg'), goals: L.name ? t(L.name) : t('Mål') };
    const inner = paperPanel(c, px, py, pw, ph, titles[st.panel], closePanel);
    ({ build: panelBuild, decor: panelDecor, staff: panelStaff, research: panelResearch, students: panelStudents, goals: panelGoals })[st.panel](c, inner);
  }
  function list(c, id, r, rowH, n, drawRow) {
    const s = ui.scroll(id, r.x, r.y, r.w, r.h, n * rowH); ui.liveScroll(id);
    ui.clip(c, r.x - 2, r.y, r.w + 4, r.h);
    const first = Math.max(0, Math.floor(s.y / rowH)), last = Math.min(n - 1, Math.ceil((s.y + r.h) / rowH));
    for (let i = first; i <= last; i++) drawRow(i, r.y + i * rowH - s.y);
    ui.unclip(c);
    if (s.max > 0) { const sh = Math.max(10, r.h * r.h / (n * rowH)); c.fillStyle = C.grey; c.fillRect(r.x + r.w + 1, r.y + (r.h - sh) * (s.y / s.max), 2, sh); }
  }
  // «Nytt»-märket (E6): en liten röd lapp med NY
  function nyBadge(c, x, y) { const s0 = t('NY'), bw = tw(s0) + 5; c.fillStyle = C.ink; c.fillRect(x - 1, y - 1, bw + 2, 9); c.fillStyle = C.red; c.fillRect(x, y, bw, 7); text(c, s0, x + 3, y + 1, { color: '#fff' }); }
  game.nyBadge = nyBadge;
  // Bygg (apprapporten 17 dec, u3): flikarna Rum och Skolgården, två kolumner med plats för namnen, en kort rad text
  // per rum och vilken skola ett låst rum öppnas i
  const ROOM_KORT = { class: 'En klass med sin lärare', nurse: 'Botar sjuka elever', toilet: 'Måste finnas. Ger trivsel', staff: 'Personalen vilar här', principal: 'Busfrön och klotter, +rykte', counsel: 'Hjälper ledsna elever', psych: 'Lugnar provnerver', lab: 'Forskar fram nytt', cafe: 'Lunch: mätta elever lär mer', library: 'Hela skolan lär snabbare', music: 'Gladare elever på rasten', art: 'Kreativa elever lär snabbare', observatory: 'Labbet forskar snabbare', gymhall: 'Gladare elever, basket på rasten', pool: 'Simma på rasten, färre krämpor' };
  const YARD_KORT = { hopscotch: 'Hoppa på rutorna', jumprope: 'Hoppa så länge du orkar', king: 'Bollspel med fyra rutor', sandbox: 'Slott och tunnlar', basket: 'Skjut och swish!', swings: 'Alla vill gunga', climber: 'Klättra och åk ner', football: 'Fotboll på rasten' };
  const openSchool = (type) => { const i = LEVELS.findIndex((lv) => lv.rooms.includes(type)); return i < 0 ? null : i + 1; };
  function panelTabs(c, r, tabs, cur, onTab) {
    const tabW = Math.floor((r.w + 8) / tabs.length) - 2, th = 20;
    tabs.forEach(([id, label, ic, dot], i) => {
      const x = r.x - 4 + i * (tabW + 2), on = id === cur;
      nine(c, on ? 'tab_on' : 'tab', x, r.y, tabW, th, (cc, X, Y, Wd, Hd) => box(cc, X, Y, Wd, Hd, on ? C.gold : C.paper2, C.ink));
      const lw = tw(label, true), w0 = (ic ? 18 : 0) + lw, x0 = x + ((tabW - w0) >> 1);
      if (ic) icon(c, ic, x0, r.y + 2);
      text(c, fit(label, tabW - 22, true), x0 + (ic ? 18 : 0), r.y + 7, { big: true, color: C.ink });
      if (dot) { c.fillStyle = C.ink; c.fillRect(x + tabW - 7, r.y - 1, 7, 7); c.fillStyle = C.red; c.fillRect(x + tabW - 6, r.y, 5, 5); }
      ui.hit(x, r.y, tabW, th + 2, () => onTab(id));
      game.rects['tab:' + id] = [x, r.y, tabW, th];
    });
    return { x: r.x, y: r.y + 24, w: r.w, h: r.h - 24 };
  }
  // Utöka tomten (s103): skolan är full när inte ens det minsta klassrummet får plats någonstans
  let fullV = -1, fullSvar = false;
  function skolanFull() {
    if (fullV === w.ver) return fullSvar;
    const [mw, mh] = ROOMS.class.min;
    let ok = false;
    for (let y = w.by; y + mh <= w.by + w.bh && !ok; y++) for (let x = w.bx; x + mw <= w.bx + w.bw && !ok; x++) if (canPlaceRoom(w, 'class', x, y, mw, mh).ok) ok = true;
    fullV = w.ver; fullSvar = !ok;
    return fullSvar;
  }
  game.skolanFull = skolanFull;
  function tomtKort(c, x, y, wd, h) {
    const n = S.tomt || 0, max = n >= TOMT_MAX, pris = tomtPris(S.level, n), full = skolanFull();
    nine(c, 'panel_note', x, y, wd, h, (cc, X, Y, Wd, Hd) => box(cc, X, Y, Wd, Hd, full && !max ? '#fff0b8' : C.note, '#bd7d4a'));
    icon(c, 'hammer', x + 3, y + 3);
    text(c, t('Grannens tomt'), x + 21, y + 5, { big: true });
    if (max) { text(c, t('Tomten är så stor den kan bli'), x + 21, y + 15, { color: C.grey }); return; }
    text(c, t('{0} kr', fmt(pris)), x + 21, y + 15, { color: S.cash >= pris ? C.green : C.red });
    text(c, fit(full ? t('Skolan är full. Köp tomten och bygg vidare åt höger') : t('Skolan blir {0} rutor bredare åt höger', TOMT_W), wd - 70), x + 4, y + 26, { color: full ? C.ink : C.ink2 });
    button(c, x + wd - 62, y + 9, 58, 18, t('Köp'), () => {
      if (S.cash < pris) { G.openShop?.(null, 'tomt'); return; }
      ask(t('Köpa grannens tomt?'), t('Skolan blir {0} rutor bredare åt höger. Det kostar {1} kr.', TOMT_W, fmt(pris)), t('Ja, köp'), () => G.tomtKop(pris));
    }, { color: S.cash >= pris ? 'green' : 'blue', big: false });
    game.rects['build:tomt'] = [x, y, wd, h];
  }
  function panelBuild(c, r0) {
    const yard = st.tab === 'yard';
    const r = panelTabs(c, r0, [['rooms', t('Rum'), 'hammer'], ['yard', t('Skolgården'), 'smile']], yard ? 'yard' : 'rooms', (id) => { st.tab = id; ui.resetScroll('build'); });
    const cols = 2, cw = Math.floor((r.w - (cols - 1) * 4) / cols), ch = 36;
    if (yard) {
      text(c, t('Skolgården – lek på rasterna'), r.x, r.y, { color: C.ink2 });
      const rr = { x: r.x, y: r.y + 9, w: r.w, h: r.h - 9 };
      list(c, 'build', rr, ch + 4, Math.ceil(YARD_ORDER.length / cols), (row, y) => {
        for (let k = 0; k < cols; k++) {
          const i = row * cols + k; if (i >= YARD_ORDER.length) break;
          const key = YARD_ORDER[i], d = YARD[key], x = r.x + k * (cw + 4);
          nine(c, 'panel_note', x, y, cw, ch, (cc, X, Y, Wd, Hd) => box(cc, X, Y, Wd, Hd, '#d8f0c0', '#357f3e'));
          const im = d.sprite ? yardImg(d.sprite) : null;
          if (im) { const sc = 16 / Math.max(im.width, im.height); c.drawImage(im, x + 3, y + 3 + (16 - im.height * sc) / 2, Math.round(im.width * sc), Math.round(im.height * sc)); }
          else { const e = emoteImg(d.icon); if (e) c.drawImage(e, x + 11 - (e.width >> 1), y + 11 - (e.height >> 1)); }
          text(c, fit(t(d.name), cw - 24, true), x + 21, y + 5, { big: true });
          text(c, t('{0} kr', fmt(d.price)), x + 21, y + 15, { color: S.cash >= d.price ? C.green : C.red });
          text(c, fit(t(YARD_KORT[key] || d.desc), cw - 8), x + 4, y + 26, { color: C.ink2 });
          ui.hit(x, y, cw, ch, () => startYard(key));
          game.rects['yard:' + key] = [x, y, cw, ch];
        }
      });
      return;
    }
    const all = ROOM_ORDER, rader = Math.ceil(all.length / cols), forst = skolanFull() && (S.tomt || 0) < TOMT_MAX;
    list(c, 'build', r, ch + 4, rader + 1, (row0, y) => {
      // grannens tomt: överst när skolan är full, annars sist
      if (forst ? row0 === 0 : row0 === rader) { tomtKort(c, r.x, y, r.w, ch); return; }
      const row = forst ? row0 - 1 : row0;
      for (let k = 0; k < cols; k++) {
        const i = row * cols + k; if (i >= all.length) break;
        const type = all[i], def = ROOMS[type], x = r.x + k * (cw + 4);
        const allowed = L.rooms.includes(type);
        const exists = def.unique && [...w.rooms.values()].some((q) => q.type === type);
        nine(c, 'panel_note', x, y, cw, ch, (cc, X, Y, Wd, Hd) => box(cc, X, Y, Wd, Hd, allowed ? C.note : C.paper2, '#bd7d4a'));
        icon(c, def.icon, x + 3, y + 3);
        text(c, fit(t(def.name), cw - 24 - (allowed ? 0 : 16), true), x + 21, y + 5, { big: true, color: allowed ? C.ink : C.grey });
        if (def.isNew && isNew('rum_' + type)) { nyBadge(c, x + cw - 18, y + 2); if (allowed) seenLater('rum_' + type); }
        const minCost = def.base + def.min[0] * def.min[1] * ECON.tilePrice;
        if (allowed) {
          text(c, exists ? t('Finns redan') : t('från {0} kr', fmt(minCost)), x + 21, y + 15, { color: exists ? C.grey : (S.cash >= minCost ? C.green : C.red) });
          text(c, fit(t(ROOM_KORT[type] || def.desc), cw - 8), x + 4, y + 26, { color: C.ink2 });
          if (!exists) { ui.hit(x, y, cw, ch, () => startBuild(type)); game.rects['build:' + type] = [x, y, cw, ch]; }
        } else {
          if (!def.isNew) icon(c, 'lock', x + cw - 18, y + 3);
          const n = openSchool(type);
          text(c, def.isNew ? t('Kunskapsön') : n ? t('Öppnas i skola {0}', n) : t('Senare skola'), x + 21, y + 15, { color: C.ink2 });
          text(c, fit(t(ROOM_KORT[type] || def.desc), cw - 8), x + 4, y + 26, { color: C.grey });
        }
      }
    });
  }
  function panelDecor(c, r) {
    const keys = DECOR_ORDER;
    const rowH = 22;
    list(c, 'decor', r, rowH, keys.length, (i, y) => {
      const k = keys[i], d = DECOR[k];
      const locked = (d.iap && !owns(d.iap)) || (d.reward && !statueOpen(d.reward));
      const im = objImg(d.obj);
      if (im) { const sc = Math.min(1, 20 / im.height); c.drawImage(im, r.x, y + 1 + (20 - im.height * sc), Math.round(im.width * sc), Math.round(im.height * sc)); }
      text(c, fit(t(d.name), r.w - 140), r.x + 36, y + 3, { big: true });
      if (d.set) { const got = !!meta.samlat[k]; text(c, got ? '✓' : '·', r.x + 36 + Math.min(r.w - 140, tw(t(d.name), true)) + 4, y + 3, { big: true, color: got ? C.green : C.grey }); }
      if ((d.set || d.reward || k === 'aquarium' || k === 'pet_bed') && isNew('decor_' + k)) { nyBadge(c, r.x + 18, y); seenLater('decor_' + k); }
      text(c, fit(t(d.desc), r.w - 110), r.x + 36, y + 13, { color: C.ink2 });
      const label = locked ? '' : d.iap || d.reward ? t('Gratis') : fmt(d.price) + ' kr';
      button(c, r.x + r.w - 62, y + 2, 60, 17, label, () => (locked ? (d.reward ? openPanel('goals', 'saml') : G.openShop(d.iap, 'inred_lista')) : startDecor(k)), { color: locked ? 'blue' : 'green', icon: locked ? 'lock' : null, big: false });
    });
  }
  // märken som syns i en öppen ruta räknas som sedda när rutan stängs
  const seenQ = new Set();
  function seenLater(k) { seenQ.add(k); }
  game.flushSeen = () => { for (const k of seenQ) seen(k); seenQ.clear(); };
  // Personal (apprapporten 17 dec, u4): flikar med ikon och namn (vaktmästaren har en kvast), sökande med Anställ först,
  // och en röd rad om vilket rum som saknar personal
  const ROLE_KORT = { teacher: 'Lärare', nurse: 'Sköterska', principal: 'Rektor', counselor: 'Kurator', psychologist: 'Psykolog', researcher: 'Forskare', janitor: 'Vaktm.' };
  function broom(c, x, y) {   // kvasten, 16×16 som ikonerna
    c.fillStyle = '#35222c'; for (let i = 0; i < 9; i++) c.fillRect(x + 12 - i, y + 1 + i, 3, 2);
    c.fillStyle = '#d2925a'; for (let i = 0; i < 9; i++) c.fillRect(x + 13 - i, y + 1 + i, 1, 1); c.fillStyle = '#efb87a'; for (let i = 0; i < 9; i += 3) c.fillRect(x + 13 - i, y + 1 + i, 1, 1);
    c.fillStyle = '#35222c'; c.fillRect(x + 1, y + 9, 7, 6);
    c.fillStyle = '#dc4c44'; c.fillRect(x + 2, y + 9, 5, 1); c.fillStyle = '#ffe272'; c.fillRect(x + 2, y + 10, 5, 4); c.fillStyle = '#dc922e'; c.fillRect(x + 2, y + 13, 5, 1); c.fillRect(x + 4, y + 10, 1, 4);
  }
  function lacking(role) {   // rum av rollens typ utan personal: [{ n, type }]
    const R = ROLES[role]; if (!R.room) return [];
    const rs = [...w.rooms.values()].filter((q) => q.type === R.room);
    return rs.map((q, i) => ({ n: i + 1, q })).filter(({ q }) => !S.staff.some((p) => p.room === q.id && p.role === role));
  }
  game.lacking = lacking;
  function panelStaff(c, r) {
    const roles = L.roles;
    const role = st.tab && roles.includes(st.tab) ? st.tab : roles[0];
    // flikar: ikon och namn, 26 höga
    const tabW = Math.floor((r.w + 8) / roles.length) - 2, th = 26;
    roles.forEach((ro, i) => {
      const x = r.x - 4 + i * (tabW + 2), on = ro === role;
      nine(c, on ? 'tab_on' : 'tab', x, r.y, tabW, th, (cc, X, Y, Wd, Hd) => box(cc, X, Y, Wd, Hd, on ? C.gold : C.paper2, C.ink));
      if (ro === 'janitor') broom(c, x + ((tabW - 16) >> 1), r.y + 1); else icon(c, ROLE_ICON[ro], x + ((tabW - 16) >> 1), r.y + 1);
      text(c, fit(t(ROLE_KORT[ro] || ROLES[ro].name), tabW - 2), x + (tabW >> 1), r.y + 18, { align: 'center', color: C.ink });
      if (lacking(ro).length) { c.fillStyle = C.ink; c.fillRect(x + tabW - 7, r.y - 1, 7, 7); c.fillStyle = C.red; c.fillRect(x + tabW - 6, r.y, 5, 5); }
      ui.hit(x, r.y, tabW, th, () => { st.tab = ro; ui.resetScroll('staff'); });
      game.rects['stafftab:' + ro] = [x, r.y, tabW, th];
    });
    const R = ROLES[role];
    const lk = lacking(role), ly = r.y + th + 4;
    text(c, t(R.plural), r.x, ly, { big: true });
    if (lk.length) text(c, fit(lk.length === 1 ? t('{0} {1} saknar {2} – anställ nedan', t(ROOMS[R.room].name), lk[0].n, t(R.name)) : t('{0} rum saknar {1} – anställ nedan', lk.length, t(R.name)), r.w - tw(t(R.plural), true) - 6), r.x + tw(t(R.plural), true) + 6, ly + 2, { color: C.red });
    else text(c, fit(t(R.desc), r.w - tw(t(R.plural), true) - 6), r.x + tw(t(R.plural), true) + 6, ly + 2, { color: C.ink2 });
    const mine = S.staff.filter((p) => p.role === role);
    const cands = sim.candidates(role);
    if (G.recruitBoost() && cands.length && !cands.some((q) => q.skill === 5)) { cands[cands.length - 1].skill = 5; cands[cands.length - 1].salary = ROLES[role].salary + ROLES[role].per * 4; }
    const rows = [...(cands.length ? [{ head: t('Sökande') }] : []), ...cands.map((q) => ({ cand: q })), ...(mine.length ? [{ head: t('Anställda ({0})', mine.length) }] : []), ...mine.map((p) => ({ staff: p }))];
    const lr = { x: r.x, y: ly + 11, w: r.w, h: r.h - (ly + 11 - r.y) };
    list(c, 'staff', lr, 24, rows.length, (i, y) => {
      const row = rows[i];
      if (row.head) { text(c, row.head, r.x, y + 10, { big: true, color: C.ink2 }); return; }
      const p = row.cand || row.staff, tr = TRAITS.find((q) => q.id === p.trait);
      const im = charImg(p.sprite);
      if (im) c.drawImage(im, 0, 0, 16, 24, r.x, y - 1, 16, 24);
      text(c, p.name, r.x + 18, y + 3, { big: true });
      stars(c, r.x + 18 + tw(p.name, true) + 4, y, p.skill, 5, 9);
      text(c, fit(`${t(tr.name)} – ${t(tr.desc)} · ${p.salary} kr/${t('dag')}`, r.w - 96), r.x + 18, y + 14, { color: C.ink2 });
      if (row.cand) {
        const cost = sim.hireCost(p);
        const blocked = R.unique && S.staff.some((q) => q.role === role);
        button(c, r.x + r.w - 70, y + 1, 68, 22, blocked ? t('Har redan') : t('Anställ'), () => {
          const res = sim.hire(p);
          if (res === 'cash') { play('fel'); pengarSaknas(cost); }
          else if (res === 'ok') { toast(t('{0} är anställd!', p.name.split(' ')[0])); G.persist(); }
        }, { color: 'green', disabled: blocked || S.cash < cost, sub: blocked ? null : S.cash < cost ? t('Fattas {0} kr', fmt(cost - S.cash)) : fmt(cost) + ' kr', big: false, sound: false, onDisabled: !blocked && S.cash < cost ? () => pengarSaknas(cost) : null });
        if (!game.rects['hire:' + role]) game.rects['hire:' + role] = [r.x + r.w - 70, y + 1, 68, 22];
      } else {
        const rm = w.rooms.get(p.room);
        // läraren som kan välja ämne får en knapp i stället för rummets namn (m104)
        if (p.role === 'teacher' && !p.amne && (p.erf || 0) >= 1) button(c, r.x + r.w - 116, y + 1, 70, 22, t('Välj ämne'), () => { closePanel(); st.sel = { kind: 'agent', id: 'p' + p.id }; if (rm) centerOn(rm.x + rm.w / 2, rm.y + rm.h / 2); }, { color: 'blue', big: false });
        else text(c, rm ? t(ROOMS[rm.type].name) : (R.room ? t('Saknar rum!') : ''), r.x + r.w - 116, y + 3, { color: rm || !R.room ? C.ink2 : C.red });
        button(c, r.x + r.w - 44, y + 1, 42, 22, t('Avsked'), () => askFire(p), { color: 'red', big: false });
      }
    });
  }
  function panelResearch(c, r) {
    const hasLab = [...w.rooms.values()].some((q) => q.type === 'lab');
    if (!L.rooms.includes('lab')) { para(c, t('Labbet finns i Norrbergs skola och senare. Här räcker det med att hjälpa eleverna!'), r.x, r.y + 4, r.w, { big: true }); return; }
    if (!hasLab) { para(c, t('Bygg labbet och anställ forskare. Då kan ni forska fram botemedel mot nya krämpor och bättre undervisning.'), r.x, r.y + 4, r.w, { big: true }); button(c, r.x, r.y + 44, 120, 20, t('Bygg labbet'), () => startBuild('lab'), { color: 'green', icon: 'hammer' }); return; }
    const ids = [...sim.availableResearch(), ...S.research.done];
    list(c, 'research', r, 26, ids.length, (i, y) => {
      const id = ids[i], R = RESEARCH[id], done = sim.researchDone(id), cur = S.research.cur === id;
      if (cur) { c.fillStyle = '#fff3a8'; c.fillRect(r.x - 2, y, r.w + 4, 24); }
      icon(c, done ? 'check' : 'flask', r.x, y + 3);
      text(c, t(R.name), r.x + 18, y + 3, { big: true, color: done ? C.grey : C.ink });
      text(c, fit(t(R.desc), r.w - 90), r.x + 18, y + 13, { color: C.ink2 });
      if (cur) { bar(c, r.x + r.w - 70, y + 6, 68, S.research.pts / R.pts, C.green2, 7); text(c, `${Math.floor(S.research.pts)}/${R.pts}`, r.x + r.w - 36, y + 16, { align: 'center', color: C.ink2 }); }
      else if (!done) button(c, r.x + r.w - 70, y + 3, 68, 18, t('Forska'), () => sim.setResearch(id), { color: 'blue', big: false });
    });
  }
  function panelStudents(c, r) {
    const classes = [...w.rooms.values()].filter((q) => q.type === 'class');
    const sick = S.students.filter((s) => s.cond && s.cond.diag);
    const rows = [];
    rows.push({ head: t('Termin {0}, dag {1} av {2}', S.term, Math.min(S.termDay, sim.termDays()), sim.termDays()) });
    rows.push({ head: t('Betygsprognos när terminen slutar') });
    rows.push({ tips: t('Betygen höjs av skickliga lärare, glada och friska elever, bokhyllor och jordglobar, och labbets forskning.') });   // apprapporten 17 dec (m16)
    for (const rm of classes) rows.push({ cls: rm });
    if (sick.length) rows.push({ head: t('Elever som behöver hjälp ({0})', sick.length) });
    for (const s of sick) rows.push({ sick: s });
    if (!classes.length) rows.push({ txt: t('Inga klassrum ännu. Bygg ett och anställ en lärare!') });
    list(c, 'students', r, 26, rows.length, (i, y) => {
      const row = rows[i];
      if (row.head) { text(c, row.head, r.x, y + 10, { big: true, color: C.ink2 }); return; }
      if (row.txt) { para(c, row.txt, r.x, y + 6, r.w); return; }
      if (row.tips) { c.fillStyle = '#fff3a8'; c.fillRect(r.x - 2, y + 1, r.w + 4, 23); icon(c, 'arrow_up', r.x, y + 4); para(c, row.tips, r.x + 18, y + 4, r.w - 20, { color: C.ink }); return; }
      if (row.cls) {
        const rm = row.cls, list0 = S.students.filter((s) => s.cls === rm.id), tch = S.staff.find((p) => p.room === rm.id);
        text(c, tch ? t('Klass hos {0}', tch.name) : t('Klassrum utan lärare'), r.x, y + 2, { big: true, color: tch ? C.ink : C.red });
        text(c, t('{0} elever', list0.length), r.x, y + 13, { color: C.ink2 });
        // betygsfördelning som staplar
        let x = r.x + 52;
        for (const g of GRADES) {
          const n = list0.filter((s) => sim.forecast(s) === g).length;
          c.fillStyle = GRADE_COLOR[g]; c.fillRect(x, y + 12, 12, 9); text(c, g, x + 3, y + 14, { color: '#fff' });
          text(c, String(n), x + 14, y + 14, { color: C.ink });
          x += 26;
        }
        ui.hit(r.x, y, r.w, 24, () => { closePanel(); st.sel = { kind: 'room', id: rm.id }; centerOn(rm.x + rm.w / 2, rm.y + rm.h / 2); });
        return;
      }
      const s = row.sick, Cd = CONDITIONS[s.cond.id], tr = sim.treatRoomFor(s.cond.id);
      icon(c, Cd.icon, r.x, y + 3);
      text(c, `${s.name}: ${t(Cd.name)}`, r.x + 16, y + 3, { big: true });
      const where = tr.room ? t('Går till {0}', t(ROOMS[tr.room.type].name)) : tr.why === 'research' ? t('Botemedel saknas – forska!') : tr.why === 'room' ? t('Bygg {0}!', t(ROOMS[tr.type].name)) : t('Anställ: {0}', t(ROLES[tr.role].name));
      text(c, where, r.x + 16, y + 14, { color: tr.room ? C.green : C.red });
      const a = sim.agents.get('s' + s.id);
      if (a) ui.hit(r.x, y, r.w, 24, () => { closePanel(); st.sel = { kind: 'agent', id: a.id }; centerOn(a.x, a.y); });
    });
  }
  function panelGoals(c, r0) {
    // flikar: Mål · Prestationer · Samlingar (1.4)
    // apprapporten 21 dec (u101): ikonen ovanför hela namnet, röd prick i stället för «NY»,
    // Samlingar och Alumner visas först när de har något
    const harSaml = Object.keys(meta.samlat || {}).length > 0 || Object.keys(meta.pets || {}).length > 0;
    const harAlumni = alumniAntal() > 0 || S.stats.terms.length > 0;
    const tabs = [[null, t('Mål'), 'trophy'], ['rektor', t('Uppdrag'), 'calendar'], ['prest', t('Prestationer'), 'medal'], ['saml', t('Samlingar'), 'album'], ['alumni', t('Alumner'), 'student']]
      .filter(([id]) => (id !== 'saml' || harSaml || st.tab === 'saml') && (id !== 'alumni' || harAlumni || st.tab === 'alumni'));
    const TH = 26, tabW = Math.floor((r0.w + 8) / tabs.length) - 2;
    if (!st.T || sim.t - st.Tt > 2) { st.T = totals(G); st.Tt = sim.t; }
    tabs.forEach(([id, label, ic], i) => {
      const x = r0.x - 4 + i * (tabW + 2), on = (st.tab || null) === id;
      nine(c, on ? 'tab_on' : 'tab', x, r0.y, tabW, TH, (cc, X, Y, Wd, Hd) => box(cc, X, Y, Wd, Hd, on ? C.gold : C.paper2, C.ink));
      icon(c, ic, x + (tabW >> 1) - 8, r0.y + 1);
      text(c, fit(label, tabW - 4), x + (tabW >> 1), r0.y + 17, { color: C.ink, align: 'center' });
      const dot = (id && isNew('tab_' + id)) || (id === 'prest' ? prestAttHamta(st.T) > 0 : id === 'saml' ? SET_ORDER.some((k) => setComplete(k) && !meta.sets[k]) : id === 'rektor' ? rektorAttHamta(S, rektorLage()) > 0 : id === 'alumni' ? alumniAttHamta() : false);
      if (dot) { c.fillStyle = C.ink; c.fillRect(x + tabW - 8, r0.y - 1, 8, 8); c.fillStyle = C.red; c.fillRect(x + tabW - 7, r0.y, 6, 6); }
      ui.hit(x, r0.y, tabW, TH, () => { st.tab = id; ui.resetScroll('goals'); if (id) seen('tab_' + id); });
    });
    const r = { x: r0.x, y: r0.y + TH + 4, w: r0.w, h: r0.h - TH - 4 };
    if (st.tab === 'prest') { panelPrest(c, r); return; }
    if (st.tab === 'rektor') { panelRektor(c, r); return; }
    if (st.tab === 'saml') { panelSaml(c, r); return; }
    if (st.tab === 'alumni') { panelAlumni(c, r); return; }
    if (S.fritt) { icon(c, 'hammer', r.x, r.y + 2); para(c, t('Fritt bygge: här finns inga mål. Bygg, inred och prova allt du vill – din vanliga skola påverkas inte.'), r.x + 20, r.y + 4, r.w - 20, { big: true, color: C.ink2 }); return; }
    para(c, t(L.intro), r.x, r.y + 2, r.w, { color: C.ink2 });
    let y = r.y + 26;
    L.goals.forEach((g, i) => {
      const v = sim.goalValue(g), done = S.stars[i];
      icon(c, done ? 'star' : 'star_empty', r.x, y);
      text(c, t(GOAL_TEXT[g.t], fmt(g.n)), r.x + 20, y + 2, { big: true, color: done ? C.green : C.ink });
      bar(c, r.x + 20, y + 11, Math.min(160, r.w - 80), Math.min(1, v / g.n), done ? C.green2 : C.gold, 6);
      text(c, `${fmt(Math.min(v, g.n))} / ${fmt(g.n)}`, r.x + 24 + Math.min(160, r.w - 80), y + 11, { color: C.ink2 });
      y += 24;
    });
    text(c, fit(LEVELS[S.level + 1] ? t('En stjärna låser upp nästa skola.') : t('Upprustning: {0} av {1} steg', [...w.rooms.values()].reduce((s, q) => s + (q.niva || 0), 0), w.rooms.size * 4), r.w - 118), r.x + 116, r.y + r.h - 16, { color: C.ink2 });   // bredvid knappen, inte under den (omritningen)
    const prog = S.stats.terms.length ? S.stats.terms[S.stats.terms.length - 1] : null;
    if (prog) text(c, t('Förra terminen: {0} A, {1} B, {2} C', prog.count.A, prog.count.B, prog.count.C), r.x + 116, r.y + r.h - 7, { color: C.ink2 });
    button(c, r.x, r.y + r.h - 20, 110, 20, t('Alla skolor'), () => G.goto('map'), { color: 'blue', icon: 'trophy' });
  }
  // ---- rektorns dagliga uppdrag (apprapporten 17 dec, s1): tre om dagen, nya varje morgon ----
  function rektorLage() {
    const rum = [...w.rooms.values()];
    return {
      deco: [...w.objs.values()].filter((o) => o.deco).length, rooms: rum.length, staff: S.staff.length,
      vending: [...w.objs.values()].some((o) => o.deco === 'vending'), pets: [...sim.agents.values()].some((a) => a.kind === 'd'),
      culture: rum.some((q) => q.type === 'music' || q.type === 'art'), lab: rum.some((q) => q.type === 'lab'),
    };
  }
  game.rektorLage = rektorLage;
  function panelRektor(c, r) {
    const lista = rektorUppdrag(S, rektorLage());
    para(c, t('Rektorn: «Här är dagens tre uppdrag. Nya uppdrag varje morgon!»'), r.x, r.y + 1, r.w, { color: C.ink2 });
    let y = r.y + 22;
    lista.forEach((x, i) => {
      if (x.klar && !x.tagen) { c.fillStyle = '#fff3a8'; c.fillRect(r.x - 2, y - 1, r.w + 4, 26); }
      icon(c, x.u.icon, r.x, y + 3);
      text(c, fit(t(x.u.txt, fmt(x.n)), r.w - 100), r.x + 18, y + 2, { big: true, color: x.tagen ? C.green : C.ink });
      bar(c, r.x + 18, y + 14, Math.min(140, r.w - 110), x.n ? x.have / x.n : 1, x.klar ? C.green2 : C.gold, 5);
      text(c, `${fmt(x.have)}/${fmt(x.n)}`, r.x + 22 + Math.min(140, r.w - 110), y + 14, { color: C.ink2 });
      if (x.klar && !x.tagen) {
        button(c, r.x + r.w - 82, y + 2, 80, 20, t('Hämta {0} kr', fmt(x.kr)), () => {
          const kr = hamtaRektor(i, S); if (!kr) return;
          S.cash += kr; play('coin'); G.persist(); G.happy('uppdrag'); G.myntTill(r.x + r.w - 42, y + 12, kr);
          setTimeout(() => G.menus.show('reward', { title: t('Rektorns uppdrag'), lines: [t(x.u.txt, fmt(x.n)), t('+{0} kr', fmt(kr))], icon: 'calendar' }), 900);
          try { window.stats8?.h('rektor_' + x.u.id); if (lista.filter((q) => q.tagen).length === 2) window.stats8?.h('rektor_alla'); } catch { /* ingen statistik */ }
        }, { color: 'green', big: false, sound: false });
        if (!game.rects['rektor:' + i]) game.rects['rektor:' + i] = [r.x + r.w - 82, y + 2, 80, 20];
      } else text(c, x.tagen ? t('Klar!') : '+' + fmt(x.kr) + ' kr', r.x + r.w - 4, y + 8, { align: 'right', color: x.tagen ? C.green : C.ink2 });
      y += 28;
    });
    text(c, lista.every((x) => x.tagen) ? t('Alla klara! Nya uppdrag i morgon.') : t('Uppdragen räknas i skolan du spelar.'), r.x, y + 4, { color: C.ink2 });
  }
  function medalj(c, x, y, k, tagen) {
    const ytt = ['#703f2a', '#7d776e', '#a8781a'][k], fyll = ['#c98a4b', '#d8d2c6', '#ffe272'][k], ljus = ['#e8b07a', '#fffdf6', '#fff0a8'][k];
    if (tagen) { c.fillStyle = ['#dc4c44', '#4470cc', '#357f3e'][k]; c.fillRect(x + 1, y, 2, 4); c.fillRect(x + 5, y, 2, 4); }
    c.fillStyle = tagen ? ytt : '#b9aca2'; c.fillRect(x + 1, y + 4, 6, 6); c.fillRect(x, y + 5, 8, 4);
    c.fillStyle = tagen ? fyll : '#ece4d4'; c.fillRect(x + 1, y + 5, 6, 4); c.fillRect(x + 2, y + 4, 4, 6);
    if (tagen) { c.fillStyle = ljus; c.fillRect(x + 2, y + 5, 2, 2); }
  }
  // ---- prestationerna (E5): 12 grupper × brons/silver/guld, belöning i kr ----
  function panelPrest(c, r) {
    const T = st.T, gc = gcState().available;
    const lr = { x: r.x, y: r.y, w: r.w, h: r.h - (gc ? 22 : 0) };
    list(c, 'goals', lr, 26, PREST.length, (i, y) => {
      const p = PREST[i], l = prestLage(p, T);
      icon(c, p.icon, r.x, y + 3);
      text(c, t(p.name), r.x + 18, y + 2, { big: true, color: l.natt === 3 ? C.green : C.ink });
      // medaljer i stället för grå rutor (apprapporten 21 dec, u101): band och rund medalj, nedtonad tills den är tagen
      for (let k = 0; k < 3; k++) medalj(c, r.x + 18 + tw(t(p.name), true) + 5 + k * 10, y, k, k < l.natt);
      const goal = l.nasta ?? p.steg[2], show = p.fmt ? p.fmt(goal) : fmt(goal);
      text(c, fit(t(p.txt, show), r.w - 100), r.x + 18, y + 13, { color: C.ink2 });
      bar(c, r.x + 18, y + 21, Math.min(120, r.w - 110), Math.min(1, l.v / goal), l.natt === 3 ? C.green2 : C.gold, 3);
      if (l.natt > l.hamtat) {
        button(c, r.x + r.w - 76, y + 3, 74, 19, t('Hämta {0} kr', fmt([400, 1500, 5000][l.hamtat])), () => {
          const kr = prestHamta(p.id, T); if (!kr) return;
          S.cash += kr; play('coin'); G.persist(); G.happy('prestation'); G.myntTill(r.x + r.w - 39, y + 12, kr);
          const lh = l.hamtat;
          setTimeout(() => G.menus.show('reward', { title: t('Prestation: {0}', t(p.name)), lines: [t(STEG[lh] === 'brons' ? 'Brons' : STEG[lh] === 'silver' ? 'Silver' : 'Guld'), t('+{0} kr', fmt(kr))], icon: 'medal' }), 900);
          try { window.stats8?.h('prestation_' + p.id + '_' + (l.hamtat + 1)); } catch { /* ingen statistik */ }
        }, { color: 'green', big: false, sound: false });
      } else text(c, l.natt === 3 ? t('Klar!') : `${fmt(Math.min(l.v, goal))}/${p.fmt ? p.fmt(goal) : fmt(goal)}`, r.x + r.w - 4, y + 9, { align: 'right', color: l.natt === 3 ? C.green : C.ink2 });
    });
    if (gc) button(c, r.x, r.y + r.h - 20, 130, 20, t('Game Center'), () => gcShow('dashboard'), { color: 'blue', icon: 'trophy' });
  }
  // ---- samlingarna och skoldjuren (E3) ----
  // alumniväggen: 20 porträtt i guldram på en träpanel, tryck på ett för namn och yrke
  function panelAlumni(c, r) {
    const n = alumniAntal(), kol = 10, fw = Math.min(32, Math.floor((r.w - 8) / kol) - 2), fh = 36;
    text(c, t('Alumniväggen'), r.x, r.y + 2, { big: true, color: C.ink });
    text(c, `${n}/${YRKEN.length}`, r.x + 6 + tw(t('Alumniväggen'), true), r.y + 2, { big: true, color: C.ink2 });
    text(c, fit(t('Elever som slutar med A kommer tillbaka som vuxna med ett yrke.'), r.w), r.x, r.y + 14, { color: C.ink2 });
    const wx = r.x, wy = r.y + 24, ww = kol * (fw + 2) + 6, wh = 2 * (fh + 3) + 6;
    c.fillStyle = '#35222c'; c.fillRect(wx - 1, wy - 1, ww + 2, wh + 2);
    c.fillStyle = '#965a36'; c.fillRect(wx, wy, ww, wh);
    c.fillStyle = '#a06a3e'; for (let y = wy + 2; y < wy + wh; y += 6) c.fillRect(wx, y, ww, 2);
    YRKEN.forEach((y, i) => {
      const x = wx + 4 + (i % kol) * (fw + 2), yy = wy + 4 + Math.floor(i / kol) * (fh + 3), a = meta.alumni?.[y.id];
      c.fillStyle = a ? '#fac242' : '#5a3a24'; c.fillRect(x, yy, fw, fh);
      c.fillStyle = a ? '#b8902a' : '#4a2e1c'; c.fillRect(x + 1, yy + fh - 2, fw - 2, 1);
      c.fillStyle = a ? '#cfe6f0' : '#3a2416'; c.fillRect(x + 2, yy + 2, fw - 4, fh - 4);
      if (a) {
        const im = charImg(y.sprite); if (im) { const CH = cellH(y.sprite); c.drawImage(im, 0, 0, 16, CH, x + ((fw - 16) >> 1), yy + fh - 3 - CH, 16, CH); }
        icon(c, y.icon, x + fw - 10, yy + 2, 8);
      } else text(c, '?', x + (fw >> 1), yy + (fh >> 1) - 3, { big: true, align: 'center', color: '#8a6a4a' });
      ui.hit(x, yy, fw, fh, () => toast(a ? t('{0} blev {1} ({2})', a.n, t(y.namn), t(LEVELS[a.l]?.name || '')) : t('Ett yrke till att samla: ge fler elever A!'), 3));
    });
    // belöningen på rubrikraden (panelen har ingen plats under väggen)
    const by = r.y - 2;
    if (meta.alumniKlar) text(c, t('Belöning hämtad: {0} kr', fmt(ALUMNI_KR)), r.x + r.w, by + 4, { color: C.green, align: 'right' });
    else if (alumniAttHamta()) button(c, r.x + r.w - 130, by, 130, 15, t('Hämta: {0} kr', fmt(ALUMNI_KR)), () => {
      meta.alumniKlar = true; saveMeta(); S.cash += ALUMNI_KR; S.rep = Math.min(100, S.rep + 3); play('star'); G.persist(); G.happy?.('alumni'); G.myntTill(r.x + r.w - 65, by + 7, ALUMNI_KR);
      setTimeout(() => G.menus.show('reward', { title: t('Alumniväggen är komplett!'), lines: [t('+{0} kr', fmt(ALUMNI_KR))], icon: 'student' }), 900);
      G.st8('alumni_klar');
    }, { color: 'green', big: false, sound: false });
    else text(c, t('Alla {0}: {1} kr', YRKEN.length, fmt(ALUMNI_KR)), r.x + r.w, by + 4, { color: C.ink2, align: 'right' });
  }

  function panelSaml(c, r) {
    const rowH = 44;
    list(c, 'goals', r, rowH, SET_ORDER.length, (i, y) => {
      const id = SET_ORDER[i], S0 = SETS[id], pr = setProgress(id), done = pr.have >= pr.of, claimed = !!meta.sets[id];
      if (done && !claimed) { c.fillStyle = '#fff3a8'; c.fillRect(r.x - 2, y, r.w + 4, rowH - 2); }
      icon(c, S0.icon, r.x, y + 1);
      text(c, t(S0.name), r.x + 18, y + 3, { big: true, color: claimed ? C.green : C.ink });
      text(c, `${pr.have}/${pr.of}`, r.x + 22 + tw(t(S0.name), true), y + 3, { big: true, color: C.ink2 });
      // sakerna (eller djuren) i rad, med bock eller lås
      const list0 = S0.pets || S0.items;
      list0.forEach((k, j) => {
        const x = r.x + 2 + j * 24, have = S0.pets ? petOwned(k) : !!meta.samlat[k];
        c.fillStyle = have ? '#d8f0c0' : C.paper2; c.fillRect(x, y + 15, 22, 22);
        if (S0.pets) { const im = charImg(PETS[k].sprite); if (im) { if (!have) c.globalAlpha = 0.35; c.drawImage(im, 0, 0, 16, 16, x + 3, y + 18, 16, 16); c.globalAlpha = 1; } }
        else { const im = objImg(DECOR[k].obj); if (im) { const sc = Math.min(1, 20 / im.height, 20 / im.width); if (!have) c.globalAlpha = 0.35; c.drawImage(im, x + 1 + (20 - im.width * sc) / 2, y + 16 + (20 - im.height * sc), im.width * sc, im.height * sc); c.globalAlpha = 1; } }
        if (have) text(c, '✓', x + 16, y + 16, { color: C.green });
        ui.hit(x, y + 15, 22, 22, () => toast(S0.pets ? `${t(PETS[k].name)}: ${petOwned(k) ? t(PETS[k].desc) : t(PET_HOW[PETS[k].how.t], PETS[k].how.n)}` : `${t(DECOR[k].name)} – ${have ? t('samlad') : t('köp i Inred och ställ ut')}`));
      });
      const reward = t('{0} kr + {1}', fmt(S0.kr), t(DECOR[S0.statue].name));
      const rx = r.x + 2 + list0.length * 24 + 4;
      if (claimed) text(c, fit(t('Belöning hämtad: {0}', t(DECOR[S0.statue].name)), r.x + r.w - rx), rx, y + 22, { color: C.green });
      else if (done) button(c, rx, y + 17, Math.min(150, r.x + r.w - rx), 20, t('Hämta: {0}', reward), () => {
        meta.sets[id] = true; saveMeta(); S.cash += S0.kr; S.rep = Math.min(100, S.rep + 2); play('star'); G.persist(); G.happy('samling'); G.myntTill(rx + 40, y + 27, S0.kr);
        setTimeout(() => G.menus.show('reward', { title: t('{0} är komplett!', t(S0.name)), lines: [t('+{0} kr', fmt(S0.kr)), t('{0} finns nu gratis i Inred', t(DECOR[S0.statue].name))], icon: 'album' }), 900);
        try { window.stats8?.h('samling_' + id); } catch { /* ingen statistik */ }
        G.metaCheck?.(); st.T = null;
      }, { color: 'green', big: false, sound: false });
      else para(c, t('Belöning: {0}', reward), rx, y + 18, r.x + r.w - rx, { color: C.ink2 });
    });
  }

  // ---- händelsekortet (ett val mitt i terminen) ----
  function drawCard(c) {
    const e = sim.events.card, W = ui.W, H = ui.H;
    ui.block();
    c.fillStyle = 'rgba(38,22,30,0.55)'; c.fillRect(0, 0, W, H);
    const pw = Math.min(W - 40, 290), txt = t(e.text, ...e.v.map((x) => t(String(x))));
    const lines = wrap(txt, pw - 24, true), bh = 24;
    const ph = 44 + lines.length * 10 + e.opts.length * (bh + 4);
    const px = (W - pw) >> 1, py = Math.max(14, (H - ph) >> 1);
    const r = paperPanel(c, px, py, pw, ph, t(e.title), null);
    lines.forEach((l, i) => text(c, l, r.x, r.y + 4 + i * 10, { big: true }));
    let y = r.y + 10 + lines.length * 10;
    e.opts.forEach((o, i) => {
      button(c, r.x, y, r.w, bh, t(o.label), () => { play('tap'); sim.events.choose(i); G.persist(); }, { color: i === 0 ? 'green' : 'yellow', sub: o.sub ? t(o.sub) : null, sound: false });
      y += bh + 4;
    });
  }

  // ---- betygsrapporten (terminens slut) ----
  // ett konkret förslag på vad som höjer betygen, utifrån hur skolan ser ut just nu
  function forslagBetyg() {
    const sak = lacking('teacher');
    if (sak.length) return t('Förslag: anställ en lärare till {0} {1}', t(ROOMS[ROLES.teacher.room].name), sak[0].n);
    const lar = S.staff.filter((p) => p.role === 'teacher');
    if (lar.length && lar.reduce((s, p) => s + p.skill, 0) / lar.length < 2.5) return t('Förslag: byt till en lärare med fler stjärnor');
    if ((S.lastDay?.avgHappy ?? 70) < 60) return t('Förslag: glada elever lär sig mer – bygg en lekplats');
    const deko = [...w.objs.values()].filter((o) => o.deco === 'bookshelf_tall' || o.deco === 'globe').length;
    if (deko < [...w.rooms.values()].filter((q) => q.type === 'class').length * 2) return t('Förslag: ställ bokhyllor och jordglober i klassrummen');
    return t('Förslag: bygg ett klassrum till – fler elever ger fler A');
  }
  // studentmössan, centrerad på x med brättet på y; snurr 0 = platt, 1 och 3 = lutad, 2 = på kant
  function ritaMossa(c, x, y, snurr) {
    const ink = '#35222c', svart = '#3a3048', guld = '#fac242';
    if (snurr === 2) { c.fillStyle = ink; c.fillRect(x - 2, y - 4, 4, 9); c.fillStyle = svart; c.fillRect(x - 1, y - 3, 2, 7); c.fillStyle = guld; c.fillRect(x + 2, y, 1, 4); return; }
    if (snurr === 1 || snurr === 3) {
      const d = snurr === 1 ? 1 : -1;
      c.fillStyle = ink; for (let k = -3; k <= 3; k++) c.fillRect(x + k * 2 - 1, y + k * d - 1, 3, 3);
      c.fillStyle = svart; for (let k = -3; k <= 3; k++) c.fillRect(x + k * 2, y + k * d, 2, 1);
      c.fillStyle = guld; c.fillRect(x + 6, y + 3 * d + 1, 1, 3); return;
    }
    c.fillStyle = ink; c.fillRect(x - 7, y - 1, 14, 4); c.fillRect(x - 4, y + 2, 8, 3);
    c.fillStyle = svart; c.fillRect(x - 6, y, 12, 2); c.fillRect(x - 3, y + 2, 6, 2);
    c.fillStyle = guld; c.fillRect(x + 4, y + 1, 1, 4);
  }
  // terminsavslutningen: eleverna samlas på gården, A-eleverna går upp på scenen och får diplom,
  // på universitetet kastas studentmössorna. Ett tryck hoppar fram till betyget.
  function drawCeremoni(c, rep) {
    const W = ui.W, H = ui.H, now = performance.now() / 1000;
    rep.c0 ||= now; const el = now - rep.c0;
    const aList = rep.elever.filter((e) => e.A).slice(0, 6), uni = L.stage === 'uni';
    const tDipl = 0.9, steg = 0.55, tSlut = tDipl + aList.length * steg + (uni ? 2.4 : 0.8);
    const klar = () => { rep.cer = false; rep.t0 = null; play('report'); };
    ui.block();
    c.fillStyle = 'rgba(38,22,30,0.6)'; c.fillRect(0, 0, W, H);
    const pw = Math.min(W - 30, 320), ph = Math.min(H - 34, 160), px = (W - pw) >> 1, py = Math.max(22, (H - ph) >> 1);
    const r = paperPanel(c, px, py, pw, ph, t('Terminsavslutning'), null);
    // gården: himmel, träd, gräs och en scen med flagga
    const gx = r.x, gy = r.y, gw = r.w, gh = r.h - 36;   // u103: plats för texten på egen rad och knappen under
    const band = [['#7ebcf0', 0, 8], ['#9ccff4', 8, 8], ['#bfe4f8', 16, 8], ['#def2fa', 24, 8]];
    for (const [f, y0, h0] of band) { c.fillStyle = f; c.fillRect(gx, gy + y0, gw, h0); }
    for (const [mx, my] of [[gx + 50, gy + 5], [gx + gw - 78, gy + 9]]) { c.fillStyle = '#ffffff'; c.fillRect(mx + 3, my, 9, 2); c.fillRect(mx, my + 2, 18, 3); c.fillStyle = '#d6ecf8'; c.fillRect(mx + 1, my + 5, 16, 1); }
    c.fillStyle = '#6cb450'; for (let x = gx; x < gx + gw; x += 2) { const h0 = 4 + Math.round(2 * Math.sin(x * 0.09) + 1.5 * Math.sin(x * 0.23)); c.fillRect(x, gy + 32 - h0, Math.min(2, gx + gw - x), h0); }
    for (let yy = 32, i = 0; yy < gh; yy += 9, i++) { c.fillStyle = i % 2 ? '#64b84a' : '#6cc04e'; c.fillRect(gx, gy + yy, gw, Math.min(9, gh - yy)); }
    for (let i = 0; i < 40; i++) { const x = gx + 3 + (i * 61) % (gw - 8), y = gy + 36 + (i * 37) % Math.max(1, gh - 40); c.fillStyle = i % 6 ? '#469848' : i % 12 ? '#ffe272' : '#fcb8c4'; c.fillRect(x, y, i % 6 ? 2 : 1, 1); }
    // riktiga träd och buskar ur spelet på var sida
    const trad = objImg('tree'), buske = objImg('bush');
    c.save(); c.beginPath(); c.rect(gx, gy, gw, gh); c.clip();
    for (const [im, x, yb] of [[trad, gx - 2, gy + 45], [trad, gx + gw - 30, gy + 45], [buske, gx + 26, gy + 50], [buske, gx + gw - 44, gy + 50]]) if (im) { c.fillStyle = 'rgba(58,34,48,0.2)'; c.fillRect(x + 4, yb - 2, im.width - 6, 3); c.drawImage(im, x, yb - im.height); }
    c.restore();
    const sw = Math.min(gw - 96, 26 + aList.length * 18 + 30), sx = gx + ((gw - sw) >> 1), sy = gy + 50;
    c.fillStyle = 'rgba(58,34,48,0.22)'; c.fillRect(sx + 1, sy + 13, sw + 2, 2);
    c.fillStyle = '#583224'; c.fillRect(sx - 1, sy - 5, sw + 2, 18);
    c.fillStyle = '#efb87a'; c.fillRect(sx, sy - 4, sw, 5); c.fillStyle = '#ffdca4'; c.fillRect(sx, sy - 4, sw, 1); c.fillStyle = '#d2925a'; for (let x = sx + 11; x < sx + sw; x += 12) c.fillRect(x, sy - 3, 1, 4);
    c.fillStyle = '#ae343c'; c.fillRect(sx, sy + 1, sw, 11); c.fillStyle = '#dc4c44'; for (let x = sx; x < sx + sw; x += 6) c.fillRect(x, sy + 1, Math.min(3, sx + sw - x), 10); c.fillStyle = '#7c2638'; c.fillRect(sx, sy + 1, sw, 1); c.fillStyle = '#f2b03c'; c.fillRect(sx, sy + 11, sw, 1);
    // flaggstång och en skylt med terminens nummer ovanför scenen (förut hamnade texten bakom eleverna)
    c.fillStyle = '#4f3a40'; c.fillRect(sx + 4, sy - 34, 3, 32); c.fillStyle = '#fbf3e4'; c.fillRect(sx + 5, sy - 34, 1, 31); c.fillStyle = '#f2b03c'; c.fillRect(sx + 4, sy - 36, 3, 2);
    const fv = Math.floor(now * 4) % 2; for (let k = 0; k < 12; k++) { const d = Math.floor(k / 4) % 2 === fv ? 0 : 1; c.fillStyle = k < 3 ? '#6c9ce8' : '#4470cc'; c.fillRect(sx + 7 + k, sy - 33 + d, 1, 8); c.fillStyle = '#fac242'; if (k > 3 && k < 9) c.fillRect(sx + 7 + k, sy - 31 + d, 1, 4); }
    { const s = t('Termin {0}', rep.term), bw = tw(s) + 10, bx = gx + ((gw - bw) >> 1); c.fillStyle = '#4f3a40'; c.fillRect(bx, gy - 1, bw, 11); c.fillStyle = '#d2925a'; c.fillRect(bx + 1, gy, bw - 2, 9); c.fillStyle = '#ffdca4'; c.fillRect(bx + 1, gy, bw - 2, 1); c.fillStyle = '#fffdf6'; c.fillRect(bx + 2, gy + 2, bw - 4, 6); text(c, s, gx + (gw >> 1), gy + 3, { align: 'center', color: C.ink }); }
    // publiken: alla elever i två led framför scenen, de som inte är på scenen
    const pa = rep.elever.filter((e) => !aList.includes(e) || el < tDipl + aList.indexOf(e) * steg);
    const per = Math.max(1, Math.ceil(pa.length / 2)), dx = Math.min(16, Math.floor((gw - 20) / per));
    const huvuden = [];   // var mössorna sitter, så att de kan kastas från just de huvudena (a102)
    const rita = (e, x, yb, hop, mossa) => {
      const im = elevBild(e.sprite), CH = cellH(e.sprite);
      c.fillStyle = 'rgba(58,34,48,0.24)'; c.fillRect(x + 3, yb - 2, 12, 2); c.fillRect(x + 5, yb, 8, 1);
      if (im) c.drawImage(im, 0, 0, 16, CH, x, yb - CH - hop, 16, CH);
      const my = yb - CH - hop + (CH - 24) + 2;
      if (uni) huvuden.push([x + 8, my + 1, yb]);
      if (mossa) ritaMossa(c, x + 8, my + 1, 0);
    };
    const kast = uni && el > tDipl + aList.length * steg;
    pa.forEach((e, i) => {
      const rad = i < per ? 0 : 1, k = i % per, n = rad ? pa.length - per : per;
      const x = gx + ((gw - n * dx) >> 1) + k * dx + (rad ? dx >> 1 : 0) - 2, yb = Math.min(gy + gh - 4, sy + 52) - (rad ? 0 : 14);
      const hop = kast ? Math.max(0, Math.round(Math.sin((el * 6 + i) % Math.PI) * 3)) : Math.floor((now * 2 + i * 0.37) % 2);
      rita(e, x, yb, hop, uni && !kast);
    });
    // A-eleverna går upp en i taget och får diplomet
    aList.forEach((e, i) => {
      const t1 = tDipl + i * steg; if (el < t1) return;
      const k = Math.min(1, (el - t1) / 0.3), x = sx + 22 + i * 18, yb = sy + 1 - Math.round(Math.sin(k * Math.PI) * 6);
      rita(e, x, yb, 0, uni && !kast);
      if (k >= 1) {
        if (!(rep.dl ||= {})[i]) { rep.dl[i] = true; play('star'); }
        const CH = cellH(e.sprite), dy = yb - CH - 8 - Math.floor(now * 3 % 2);
        c.fillStyle = '#35222c'; c.fillRect(x + 3, dy - 1, 10, 6); c.fillStyle = '#fffdf6'; c.fillRect(x + 4, dy, 8, 4); c.fillStyle = '#dc4c44'; c.fillRect(x + 7, dy, 2, 4);
      }
    });
    // studentmössorna i luften
    // mössorna lyfter från varje elevs huvud, snurrar högt över scenen och landar på gräset (apprapporten 21 dec, a102)
    if (kast) {
      const tk = el - (tDipl + aList.length * steg), g = 240;
      // mössorna landar i gräset till vänster och höger om publiken, inte på eleverna
      const halv = Math.max(sw / 2, per * dx / 2) + 10, mitt = gx + gw / 2;
      huvuden.forEach(([hx, hy], i) => {
        const vanster = i % 2 === 0, zon = Math.max(8, mitt - halv - gx - 26);
        const rx = ((i * 53 + 17) % 97) / 97, ry = ((i * 71 + 5) % 89) / 89;
        const xl = (vanster ? gx + 24 : mitt + halv) + Math.round(rx * zon), mark = gy + 38 + Math.round(ry * Math.max(4, gh - 44));
        const topp = gy + 3 + (i * 7) % 12, t0 = (i % 5) * 0.05, tt = Math.max(0, tk - t0);
        const tu = Math.sqrt(2 * Math.max(4, hy - topp) / g), tn = Math.sqrt(2 * Math.max(2, mark - topp) / g), k = Math.min(1, tt / (tu + tn));
        let y = mark, snurr = 0;
        if (tt < tu) y = hy - (g * tu) * tt + g * tt * tt / 2;
        else if (tt < tu + tn) y = topp + g * (tt - tu) * (tt - tu) / 2;
        if (k < 1) snurr = Math.floor(tk * 12 + i) % 4;
        ritaMossa(c, Math.round(hx + (xl - hx) * k), Math.round(y), snurr);
      });
      if (!rep.kastLjud) { rep.kastLjud = true; play('fanfare'); }
    }
    // konfetti när alla diplom är utdelade
    if (el > tDipl + aList.length * steg - 0.2) {
      const kol = ['#dc4c44', '#fac242', '#58a2e4', '#5bb04a', '#fffdf6'];
      for (let i = 0; i < 26; i++) { const fx = gx + ((i * 37 + Math.floor(now * 9) * (i % 3)) % gw), fy = gy + ((i * 23 + el * (30 + i % 4 * 9)) % gh); c.fillStyle = kol[i % 5]; c.fillRect(fx, fy, 2, 2); }
    }
    // texten på en egen rad, sedan namnen på A-eleverna (eller att ett tryck hoppar fram) bredvid knappen (apprapporten 21 dec, u103)
    const txt = aList.length ? t('{0} elever fick diplom för A!', rep.count.A) : t('Alla elever samlas på gården för att avsluta terminen.');
    text(c, fit(txt, r.w), r.x, gy + gh + 3, { big: true, color: C.ink });
    const visa = aList.slice(0, 4), fler = rep.count.A - visa.length;
    const namn = visa.length ? t('Diplom: {0}', visa.map((e) => e.name.split(' ')[0]).join(', ') + (fler > 0 ? ' ' + t('och {0} till', fler) : '')) : '';
    if (el > tSlut) {
      if (namn) text(c, fit(namn, r.w - 106), r.x, r.y + r.h - 13, { color: C.ink2 });
      button(c, r.x + r.w - 100, r.y + r.h - 22, 100, 22, t('Se betyget'), klar, { color: 'green', icon: 'check' });
    } else {
      text(c, t('Tryck för att hoppa fram'), r.x + r.w, r.y + r.h - 13, { align: 'right', color: C.ink2 });
      ui.hit(0, 0, W, H, klar);
    }
    game.rects.cerKnapp = [r.x + r.w - 100, r.y + r.h - 22, 100, 22];
  }

  function drawReport(c) {
    const rep = st.report, W = ui.W, H = ui.H;
    if (rep.cer) { drawCeremoni(c, rep); return; }
    ui.block();
    c.fillStyle = 'rgba(38,22,30,0.6)'; c.fillRect(0, 0, W, H);
    const pw = Math.min(W - 30, 300), ph = H - 34, px = (W - pw) >> 1, py = 22;
    const r = paperPanel(c, px, py, pw, ph, t('Betyg termin {0}', rep.term), null);
    // staplar
    const max = Math.max(1, ...GRADES.map((g) => rep.count[g]));
    const bw = Math.floor((r.w - 10) / 6) - 4, baseY = r.y + 70;
    // staplarna fylls en i taget (A först), med ett litet ljud när varje stapel är full
    const now = performance.now() / 1000; rep.t0 ||= now; const el = now - rep.t0;
    GRADES.forEach((g, i) => {
      const k = Math.max(0, Math.min(1, (el - i * 0.3) / 0.35)), e = 1 - (1 - k) * (1 - k);
      if (k >= 1 && !(rep.ljud ||= {})[g] && rep.count[g]) { rep.ljud[g] = true; play('tap'); }
      const n = Math.round(rep.count[g] * e), h = Math.round(56 * rep.count[g] / max * e), x = r.x + 4 + i * (bw + 4);
      c.fillStyle = C.ink; c.fillRect(x - 1, baseY - h - 1, bw + 2, h + 2); c.fillStyle = GRADE_COLOR[g]; c.fillRect(x, baseY - h, bw, h);
      if (k > 0) text(c, String(n), x + (bw >> 1), baseY - h - 9, { big: true, align: 'center' });
      icon(c, 'grade_' + g, x + ((bw - 16) >> 1), baseY + 2);
    });
    let y = baseY + 22;
    text(c, t('Betygsbonus från kommunen: +{0} kr', fmt(rep.bonus)), r.x, y, { big: true, color: C.green }); y += 12;
    const best = rep.perClass.slice().sort((a, b) => b.grades.A - a.grades.A)[0];
    if (best && best.teacher) { text(c, t('Bästa klassen: {0} ({1} A)', best.teacher, best.grades.A), r.x, y, { color: C.ink2 }); y += 9; }
    if (best && best.top) { text(c, t('Terminens stjärnelev: {0}', best.top), r.x, y, { color: C.ink2 }); y += 9; }
    text(c, t('Rekord: {0} A på en termin', S.stats.aBest), r.x, y, { color: C.ink2 }); y += 11;
    if (rep.kurser?.length) { const k = rep.kurser[0]; text(c, fit(rep.kurser.length > 1 ? t('Kurser klara: {0} och {1} till', k.n, rep.kurser.length - 1) : t('Kurs klar: {0} har nu {1} stjärnor', k.n, k.s), r.w), r.x, y, { color: C.green }); y += 10; }
    if (rep.nyaAlum?.length) { const a = rep.nyaAlum[0]; text(c, fit(t('{0} slutade med A och blev {1}! Alumniväggen {2}/20', a.n, t(a.yrke.namn), alumniAntal()), r.w), r.x, y, { color: C.green }); y += 10; }
    // lärarna som kan välja ämne, med en knapp som öppnar kortet (apprapporten 21 dec, m104)
    const valj = kanValjaAmne();
    if (valj.length && y < r.y + r.h - 50) {
      const namn = valj.map((p) => p.name.split(' ')[0]), lista = namn.length > 2 ? namn.slice(0, 2).join(', ') + ' ' + t('och {0} till', namn.length - 2) : namn.join(' ' + t('och') + ' ');
      c.fillStyle = '#dcecfb'; c.fillRect(r.x - 2, y - 2, r.w + 4, 14);
      text(c, fit(t('{0} kan välja ämne', lista), r.w - 80), r.x, y + 2, { color: C.blue });
      button(c, r.x + r.w - 70, y - 2, 70, 14, t('Välj ämne'), () => { st.report = null; G.offerCheck?.(); visaAmneskort(); }, { color: 'blue', big: false });
      y += 15;
    }
    // nästa steg (apprapporten 17 dec, p4): vad som fattas till nästa stjärna och ett förslag
    const gi = S.fritt ? -1 : L.goals.findIndex((g, i) => !S.stars[i]), mal = gi >= 0 ? L.goals[gi] : null;
    // rutan blir smalare och står bredvid «Ny termin» när raden med ämnena tar plats (m104)
    const kortRad = y + 24 > r.y + r.h - 24, mw = kortRad ? r.w - 106 : r.w;
    if (mal && y + 24 <= r.y + r.h && !(kortRad && S.cash < 1500)) {
      if (kortRad) y = r.y + r.h - 24;
      c.fillStyle = '#fff3a8'; c.fillRect(r.x - 2, y - 2, mw + 4, 26);
      icon(c, 'star', r.x, y + 4);
      const rad1 = mal.t === 'aTerm' ? t('Nästa stjärna: {0} A på en termin – du fick {1}', mal.n, rep.count.A) : t('Nästa stjärna:') + ' ' + t(GOAL_TEXT[mal.t], fmt(mal.n)) + ' (' + fmt(sim.goalValue(mal)) + ')';
      text(c, fit(rad1, mw - 22), r.x + 18, y + 2, { big: !kortRad, color: C.ink });
      text(c, fit(forslagBetyg(), mw - 22), r.x + 18, y + 15, { color: C.ink2 });
    }
    const kort = S.cash < 1500;   // kassan räcker inte till ett klassrum
    if (kort) button(c, r.x, r.y + r.h - 22, 110, 22, t('Skolkassan'), () => { st.report = null; G.openShop('kassa1', 'betyg'); }, { color: 'yellow', icon: 'coin' });
    button(c, r.x + r.w - 100, r.y + r.h - 22, 100, 22, t('Ny termin'), () => { st.report = null; G.offerCheck?.(); }, { color: 'green', icon: 'check' });
  }
  // medan du var borta (apprapporten 17 dec, p7): skolan har tjänat pengar, upp till 8 timmar
  function drawBorta(c) {
    const b = st.borta, W = ui.W, H = ui.H;
    ui.block();
    c.fillStyle = 'rgba(38,22,30,0.55)'; c.fillRect(0, 0, W, H);
    const pw = 220, ph = 92, px = (W - pw) >> 1, py = (H - ph) >> 1;
    chalkPanel(c, px, py, pw, ph);
    text(c, t('Medan du var borta'), W >> 1, py + 9, { big: true, align: 'center', color: C.chalk });
    icon(c, 'coin', (W >> 1) - 8 - (tw('+' + fmt(b.kr) + ' kr', true) >> 1) - 10, py + 25);
    text(c, '+' + fmt(b.kr) + ' kr', (W >> 1) + 6, py + 29, { big: true, align: 'center', color: C.gold });
    text(c, t('Skolan har tjänat pengar i {0} h', b.h), W >> 1, py + 46, { align: 'center', color: C.chalk });
    button(c, (W >> 1) - 50, py + ph - 30, 100, 24, t('Hämta'), () => { S.cash += b.kr; st.borta = null; play('coin'); G.persist(); G.myntTill(W >> 1, py + ph - 18, b.kr); try { window.stats8?.h('borta_hamtad'); } catch { /* ingen statistik */ } }, { color: 'green', icon: 'coin' });
  }
  // idrottsdagens prispall (s9): guld, silver och brons, belöningen om skolan har gympasal eller simhall
  function drawIdrott(c) {
    const d = st.idrott, W = ui.W, H = ui.H, now = performance.now() / 1000;
    d.t0 ||= now; const el = now - d.t0;
    ui.block();
    c.fillStyle = 'rgba(38,22,30,0.55)'; c.fillRect(0, 0, W, H);
    const pw = 240, ph = 150, px = (W - pw) >> 1, py = (H - ph) >> 1;
    chalkPanel(c, px, py, pw, ph);
    text(c, t('Idrottsdag!'), W >> 1, py + 9, { big: true, align: 'center', color: C.gold });
    const cx = W >> 1, base = py + 92, kol = ['#ffe272', '#ebdfcd', '#efb87a'], hojd = [22, 14, 8], dx = [0, -34, 34];
    d.pall.forEach((p, i) => {
      if (el < 0.4 + (2 - i) * 0.5) return;
      const x = cx + dx[i] - 15, top = base - hojd[i];
      c.fillStyle = '#35222c'; c.fillRect(x - 1, top - 1, 32, hojd[i] + 2);
      c.fillStyle = ['#f2b03c', '#b9aca2', '#d2925a'][i]; c.fillRect(x, top, 30, hojd[i]); c.fillStyle = ['#ffe070', '#ebdfcd', '#ffdca4'][i]; c.fillRect(x, top, 30, 2); c.fillRect(x, top, 1, hojd[i]); c.fillStyle = 'rgba(58,34,48,0.25)'; c.fillRect(x + 28, top + 2, 2, hojd[i] - 2);
      text(c, String(i + 1), x + 15, top + 3, { big: true, align: 'center', color: C.ink });
      const im = elevBild(p.sprite), CH = cellH(p.sprite);
      if (im) c.drawImage(im, 0, 0, 16, CH, x + 7, top - CH, 16, CH);
      const my = top - CH + (CH - 24) + 14;   // medaljen på bröstet
      c.fillStyle = '#dc4c44'; c.fillRect(x + 14, my - 3, 2, 3); c.fillStyle = '#35222c'; c.fillRect(x + 12, my, 6, 6); c.fillStyle = kol[i]; c.fillRect(x + 13, my + 1, 4, 4);
      text(c, fit(p.name, 60), x + 15, base + 4, { align: 'center', color: C.chalk });
    });
    const rad = d.har ? t('Medaljer till eleverna, +{0} kr och +{1} rykte', fmt(d.kr), d.rep) : t('Bygg Gympasalen eller Simhallen så ger idrottsdagen pengar och rykte!');
    para(c, rad, px + 10, py + ph - 44, pw - 20, { color: d.har ? C.gold : C.chalk, lh: 7 });
    if (el > 1.6) button(c, (W >> 1) - 50, py + ph - 26, 100, 22, t('Toppen!'), () => { st.idrott = null; play('coin'); G.persist(); }, { color: 'green', icon: 'medal' });
    game.rects.idrottKnapp = [(W >> 1) - 50, py + ph - 26, 100, 22];
  }
  function drawStar(c) {
    const s = st.star, W = ui.W, H = ui.H;
    s.life += 1 / 60;
    ui.block(0, 0, W, H, () => { st.star = null; });
    c.fillStyle = 'rgba(38,22,30,0.55)'; c.fillRect(0, 0, W, H);
    // p105 (apprapporten 21 dec): skolans tredje stjärna och en ö är låst → köpet av ön på en egen rad
    const ny = S.stars.filter(Boolean).length === 3 && !S.fritt ? WORLDS.find((Wd) => Wd.iap && !G.levelOpen?.(Wd.levels[0]) && !owns(Wd.iap) && forSale(Wd.iap)) : null;
    const pw = 230, ph = ny ? 128 : 102, px = (W - pw) >> 1, py = (H - ph) >> 1, by = py + 72;
    chalkPanel(c, px, py, pw, ph);
    if (ny) {
      if (!s.oVisad) { s.oVisad = 1; G.st8('o_erbjudande:' + ny.iap); }
      button(c, (W >> 1) - 108, by + 26, 216, 24, t('Öppna {0} nu · {1}', t(ny.name), priceText(ny.iap)), () => { st.star = null; G.persist(); G.openShop(ny.iap, 'stjarna3'); }, { color: 'blue', icon: ny.icon });
    }
    text(c, t('Ny stjärna!'), W >> 1, py + 10, { big: true, align: 'center', color: C.gold });
    stars(c, (W >> 1) - 25, py + 24, S.stars.filter(Boolean).length, 3, 16);
    text(c, t(GOAL_TEXT[L.goals[s.i].t], fmt(L.goals[s.i].n)), W >> 1, py + 46, { align: 'center', color: C.chalk });
    const next = LEVELS[S.level + 1];
    if (next && S.stars.filter(Boolean).length === 1) text(c, t('{0} är upplåst!', t(next.name)), W >> 1, py + 58, { align: 'center', color: C.chalk });
    // konfetti
    for (let i = 0; i < 30; i++) { const a = i * 2.4 + s.life * 2, rr = 20 + (s.life * 60 + i * 7) % 80; c.fillStyle = ['#ffe272', '#dc4c44', '#58a2e4', '#6cc04e', '#f08eaa'][i % 5]; c.fillRect(Math.round((W >> 1) + Math.cos(a) * rr * 1.6), Math.round(py + 40 + Math.sin(a) * rr * 0.7 + s.life * 10), 2, 2); }
    // apprapporten 17 dec (m17): nästa skola är upplåst – en knapp dit direkt
    if (next && G.levelOpen?.(S.level + 1)) {
      button(c, (W >> 1) - 108, by, 100, 24, t('Stanna kvar'), () => { st.star = null; }, { color: 'yellow' });
      button(c, (W >> 1) - 4, by, 112, 24, t('Till {0}', ({ ekbacka: 'Ekbacka', strandvik: 'Strandvik', norrberg: 'Norrberg', stadspark: 'Stadsparken', kronhojden: 'Kronhöjden', fargklick: 'Färgklick', polstjarnan: 'Polstjärnan' })[next.id] || t(next.name)), () => { st.star = null; G.persist(); G.playLevel(S.level + 1); }, { color: 'green', icon: 'play' });
    } else button(c, (W >> 1) - 50, by, 100, 24, t('Härligt!'), () => { st.star = null; }, { color: 'green' });
  }

  return game;
}
