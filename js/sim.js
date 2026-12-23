// Simuleringen: klockan, eleverna, personalen, krämporna, forskningen, ekonomin, terminer och mål.
// Allt som sparas ligger i S (sparfilen). Figurernas positioner (agents) räknas fram igen vid start.
import {
  DAY_START, DAY_END, MIN_PER_SEC, TERM_DAYS, periodAt, ECON, ROOMS, ROLES, TRAITS, AMNEN, erfBonus, UTFLYKT_MAL, utflyktPris, FIRST, LAST, STUDENT_SPRITES, applyStage,
  CONDITIONS, RESEARCH, RESEARCH_ORDER, LEVELS, gradeOf, GRADES, DECOR, YARD, VISIT, PETS, MENYER, goalsFor, rustPris,
} from './data.js';
import { makeLife } from './life.js';
import { makeEvents } from './events.js';
import { makeStreet } from './street.js';
import { vinterHar, banRuta } from './vinter.js';
import {
  makeWorld, serializeWorld, idx, inBuilding, inMap, findPath, roomsOf, randomCorridor, walkableBase, canStep, roomAt,
} from './world.js';

const WALK = 0.62;          // rutor per spelminut
const RUSH = 2.2;           // på rasten skyndar sig eleverna (annars hinner de inte ut innan klockan ringer)
const rnd = Math.random;
const pick = (a) => a[Math.floor(rnd() * a.length)];
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

export function newSave(levelIx) {
  const L = LEVELS[levelIx];
  return {
    v: 1, level: levelIx, cash: L.cash, rep: L.rep, day: 1, term: 1, termDay: 1, min: DAY_START, phase: 'day',
    world: null, staff: [], students: [], nextId: 1,
    research: { done: [], cur: null, pts: 0 },
    stats: { aBest: 0, cured: 0, studentsMax: 0, terms: [], happyDays: 0, firstClass: false, firstTeacher: false },
    malv: 2, stars: [false, false, false], tut: 0, cands: null, candDay: 0, seen: {},
  };
}

// medan appen är stängd: två skoldagars överskott per 8 timmar (högst 8), med terminens betygsbonus utslagen per dag.
// Alltid minst lika mycket som förut (en halv dags skolpeng minus löner).
export function bortaKr(S, h) {
  const dag = S.lastDay; if (!dag) return 0;
  const bonus = S.stats?.terms?.length ? S.stats.terms[S.stats.terms.length - 1].bonus || 0 : 0;
  return Math.round(Math.max(0, dag.income - dag.salaries + bonus / TERM_DAYS) * 2 * Math.min(8, h) / 8 / 10) * 10;
}

export function makeSim(S, hooks = {}) {
  const L = { ...LEVELS[S.level], goals: goalsFor(S, S.level) };
  const stage = applyStage(L);   // lågstadium, högstadium, gymnasium eller universitet
  const w = makeWorld(L, S.world, S.tomt || 0);   // S.tomt: köpta grannetomter (s103)
  const sim = { S, L, stage, w, agents: new Map(), msgs: [], floats: [], hooks, speed: 1, paused: false, night: 0, t: 0 };
  sim.T = (s, ...v) => s.replace(/\{(\d)\}/g, (_, i) => String(v[+i] ?? ''));   // main.js byter till i18n
  const say = (text, kind = 'info', at = null) => { sim.msgs.unshift({ text, kind, at, t: performance.now() }); if (sim.msgs.length > 30) sim.msgs.pop(); hooks.onMsg?.(text, kind, at); };
  sim.say = say;
  // äldre sparfiler: elever och lärare får stadiets figurer (samma figur varje gång, efter id)
  for (const st of S.students) if (!stage.students.includes(st.sprite)) st.sprite = stage.students[st.id % stage.students.length];
  const tsp = ROLES.teacher.sprites;
  for (const p of S.staff) if (p.role === 'teacher' && !tsp.includes(p.sprite)) p.sprite = tsp[p.id % tsp.length];
  if (S.cands?.teacher?.some((c) => !tsp.includes(c.sprite))) delete S.cands.teacher;
  const float = (x, y, text, color, big = false) => sim.floats.push({ x, y, text, color, life: big ? 2 : 1.6, big });
  // snackautomaten (apprapporten 17 dec, a24): ett tydligt «+10 kr» ovanför automaten, och flera köp i rad slås ihop till en summa
  function vendFloat(vo, a) {
    const inc = ECON.vendingIncome, f = vo?.flt;
    if (f && f.life > 0.5 && sim.floats.includes(f)) { f.sum += inc; f.text = '+' + f.sum + ' kr'; f.life = 1.6; f.y = f.y0; return; }
    const x = vo ? vo.x + (vo.fw || 1) / 2 - 0.5 : a.x, y = vo ? vo.y - 1.2 : a.y - 1;
    const n = { x, y, y0: y, text: '+' + inc + ' kr', sum: inc, color: '#ffd95c', life: 1.6, big: true };
    sim.floats.push(n); if (vo) vo.flt = n;
  }
  sim.float = float;
  const sound = (n) => hooks.sound?.(n);
  const st8 = (h) => { try { window.stats8?.h(h); } catch { /* ingen statistik */ } };

  // ---------- hjälp ----------
  const nid = () => S.nextId++;
  const staffById = (id) => S.staff.find((s) => s.id === id);
  const studentById = (id) => S.students.find((s) => s.id === id);
  const researchDone = (id) => S.research.done.includes(id);
  const resVal = (kind) => S.research.done.reduce((a, id) => a + (RESEARCH[id].kind === kind ? RESEARCH[id].val : 0), 0);
  const trait = (p) => TRAITS.find((t) => t.id === p.trait) || TRAITS[0];
  const fx = (p, k) => (trait(p).fx[k] || 0) + (AMNEN.find((a) => a.id === p.amne)?.fx[k] || 0) + (k === 'learn' || k === 'speed' || k === 'research' ? erfBonus(p.erf) : 0);
  sim.researchDone = researchDone;

  // ---------- personal ----------
  function makeCandidate(role) {
    const skill = clamp(Math.round(1 + rnd() * 2.2 + (S.rep / 100) * 2 * rnd()), 1, 5);
    const R = ROLES[role];
    const t = pick(TRAITS);
    const sal = Math.round((R.salary + R.per * (skill - 1)) * (t.id === 'sovig' ? 0.85 : 1) / 5) * 5;
    return { id: 0, role, name: `${pick(FIRST)} ${pick(LAST)}`, skill, trait: t.id, salary: sal, sprite: pick(R.sprites) };
  }
  sim.candidates = (role) => {
    if (!S.cands || S.candDay !== S.day) { S.cands = {}; S.candDay = S.day; }
    if (!S.cands[role]) S.cands[role] = [makeCandidate(role), makeCandidate(role), makeCandidate(role)].sort((a, b) => a.skill - b.skill);
    return S.cands[role];
  };
  sim.hireCost = (c) => c.salary * 2;
  sim.hire = (c) => {
    const cost = sim.hireCost(c);
    if (S.cash < cost) return 'cash';
    if (ROLES[c.role].unique && S.staff.some((s) => s.role === c.role)) return 'unique';
    S.cash -= cost;
    const p = { ...c, id: nid(), energy: 1, room: 0, hired: S.day };
    S.staff.push(p);
    S.cands[c.role] = S.cands[c.role].filter((x) => x !== c);
    assignStaff();
    spawnStaff(p, true);
    if (p.role === 'teacher' && !S.stats.firstTeacher) { S.stats.firstTeacher = true; st8('larare_anstalld'); }
    sound('hire');
    return 'ok';
  };
  sim.fire = (p) => {
    S.staff = S.staff.filter((s) => s !== p);
    const a = sim.agents.get('p' + p.id); if (a) releaseSpot(a);
    sim.agents.delete('p' + p.id);
    assignStaff();
  };
  // personalen fördelas på rummen: en lärare per klassrum, en specialist per behandlingsrum, forskarna på labbens platser
  function assignStaff() {
    const valid = new Set(w.rooms.keys());
    for (const p of S.staff) if (p.room && !valid.has(p.room)) p.room = 0;
    for (const p of S.staff) {
      const R = ROLES[p.role];
      if (!R.room || p.room) continue;
      const rooms = roomsOf(w, R.room);
      if (p.role === 'researcher') {
        const lab = rooms.find((r) => S.staff.filter((s) => s.room === r.id).length < researchSpots(r).length);
        if (lab) p.room = lab.id;
      } else {
        const free = rooms.find((r) => !S.staff.some((s) => s.room === r.id));
        if (free) p.room = free.id;
      }
    }
    // klasser utan lärare får vänta; nya klasser skrivs in
    for (const r of roomsOf(w, 'class')) {
      const t = S.staff.find((s) => s.room === r.id);
      if (t && !S.stats.firstClass) { S.stats.firstClass = true; st8('intro_klar'); }
      if (t) enroll(r, S.min < 13 * 60 && S.phase === 'day');
    }
  }
  sim.assignStaff = assignStaff;
  const researchSpots = (r) => r.items.map((id) => w.objs.get(id)).filter(Boolean).flatMap((o) => o.spots.filter((s) => s.use === 'research'));
  const deskSpots = (r) => r.items.map((id) => w.objs.get(id)).filter((o) => o && (o.key === 'desk_student' || o.key === 'lecture_row')).flatMap((o) => (o.key === 'lecture_row' ? o.spots : [o.spots[0]]));
  sim.deskCount = (r) => deskSpots(r).length;

  // ---------- elever ----------
  function fillRate() { return clamp(0.6 + S.rep / 220, 0.6, 1); }
  function makeStudent(cls) {
    return {
      id: nid(), name: pick(FIRST), sprite: pick(stage.students), cls, know: 0, k0: 0, p0: sim.termProgress(), apt: 0.8 + rnd() * 0.45, happy: 62,
      cond: null, absent: 0, toilet: rnd() * 0.3, joined: S.day,
    };
  }
  // fyller klassrummet r till målet (andel av bänkarna). now: kommer in direkt (mitt på dagen)
  function enroll(r, now = false) {
    const desks = deskSpots(r).length;
    const target = Math.max(Math.min(desks, 3), Math.floor(desks * fillRate()));
    const have = S.students.filter((s) => s.cls === r.id).length;
    for (let i = have; i < target; i++) {
      const st = makeStudent(r.id);
      S.students.push(st);
      if (now) spawnStudent(st, true);
    }
  }
  sim.enroll = enroll;

  // ---------- figurerna ----------
  // agent: { id, kind: 's'|'p', ref, x, y (rutor, flyttal), path, goal, spot, face, pose, wait, task }
  function mkAgent(key, kind, ref, x, y) {
    const a = { id: key, kind, ref, x, y, path: null, goal: null, spot: null, face: 'down', pose: 'stand', wait: 0, task: null, step: 0, think: 0 };
    sim.agents.set(key, a);
    return a;
  }
  // man kommer längs trottoaren från vänster eller höger (eller med bussen, se street.js)
  const spawnPoint = () => sim.street ? sim.street.edge() : [w.ex, w.H - 1];
  function spawnStudent(st, walking) {
    if (sim.agents.has('s' + st.id)) return;
    const [x, y] = walking ? (sim.street ? sim.street.spawn(st) : spawnPoint()) : [w.ex, w.ey];
    const a = mkAgent('s' + st.id, 's', st, x, y);
    if (walking) sim.street?.startOf(a);
  }
  // en elev som kliver av bussen
  sim.spawnAt = (st, x, y) => (sim.agents.has('s' + st.id) ? null : mkAgent('s' + st.id, 's', st, x, y));
  sim.spawnStaffAt = (p, x, y) => (sim.agents.has('p' + p.id) ? null : mkAgent('p' + p.id, 'p', p, x, y));   // läraren kliver av utflyktsbussen (a103)
  function spawnStaff(p, walking) {
    if (sim.agents.has('p' + p.id)) return;
    const [x, y] = walking ? spawnPoint() : [w.ex, w.ey];
    mkAgent('p' + p.id, 'p', p, x, y);
  }
  function releaseSpot(a) { if (a.spot) { if (a.spot.taken === a.id) a.spot.taken = 0; a.spot = null; } }
  function goTo(a, tx, ty, goal) {
    const p = findPath(w, Math.round(a.x), Math.round(a.y), (x, y) => x === tx && y === ty);
    if (!p) return false;
    a.path = p; a.goal = goal; a.pose = 'stand';
    return true;
  }
  // gå till en ledig plats (spot) av slaget use i rummen rooms; reserverar den
  function goSpot(a, spots, goal) {
    const free = spots.filter((s) => !s.taken || s.taken === a.id);
    if (!free.length) return false;
    // närmast först (grovt)
    free.sort((p, q) => (Math.abs(p.x - a.x) + Math.abs(p.y - a.y)) - (Math.abs(q.x - a.x) + Math.abs(q.y - a.y)));
    for (const s of free.slice(0, 4)) {
      releaseSpot(a);
      if (goTo(a, s.x, s.y, goal)) { s.taken = a.id; a.spot = s; return true; }
    }
    return false;
  }
  const spotsIn = (rooms, use) => rooms.flatMap((r) => r.items.map((id) => w.objs.get(id)).filter(Boolean).flatMap((o) => o.spots.filter((s) => s.use === use)));
  const allSpots = (use) => [...w.objs.values()].flatMap((o) => o.spots.filter((s) => s.use === use));
  const yards = () => [...w.objs.values()].filter((o) => o.yard);
  sim.yards = yards;
  // välj en lek: slumpad lekplats med lediga platser (inte bara den närmaste), helst en där leken redan är igång
  function goPlay(a) {
    const mates = new Set(a.ref.friends || []);
    const zs = yards().map((o) => ({ free: o.spots.filter((s) => s.use === 'play' && !s.taken), on: o.spots.some((s) => s.taken), mate: o.spots.some((s) => s.taken && mates.has(sim.agents.get(s.taken)?.ref.id)) })).filter((z) => z.free.length);
    if (!zs.length) return false;
    // kompisarna leker ihop: en lek där en kompis redan är med väger mycket mer
    const pool = zs.flatMap((z) => (z.mate ? [z, z, z, z, z] : z.on ? [z, z] : [z]));
    for (let k = 0; k < 3; k++) { const z = pool[Math.floor(rnd() * pool.length)]; if (goSpot(a, z.free, 'play')) return true; }
    return false;
  }
  // bråkig: missnöjd eller har en busig krämpa – syns i klassrummet och på rasten, och stör lektionen lite
  const BUSY = new Set(['prank', 'doodle', 'giggle', 'sugar', 'feud']);
  sim.unruly = (st) => st.happy < 38 || (!!st.cond && BUSY.has(st.cond.id));
  const outside = (x, y) => !inBuilding(w, Math.round(x), Math.round(y));
  sim.outside = outside;
  // en ledig ruta ute på skolgården nära ingången (rastlek utan lekredskap)
  function yardTile() {
    for (let k = 0; k < 30; k++) {
      const x = w.ex + Math.round((rnd() - 0.5) * Math.min(w.bw, 16)), y = w.by + w.bh + Math.floor(rnd() * 5);
      if (!inMap(w, x, y) || inBuilding(w, x, y)) continue;
      const i = idx(w, x, y);
      if (!w.occ[i] && walkableBase(w, x, y) && Math.abs(x - w.ex) > 0) return [x, y];
    }
    return null;
  }
  // rastvaktens plats: bredvid en lekplats
  function dutyTile() {
    for (const o of yards()) {
      for (const [x, y] of [[o.x - 1, o.y + o.fh - 1], [o.x + o.fw, o.y + o.fh - 1], [o.x + (o.fw >> 1), o.y + o.fh], [o.x + (o.fw >> 1), o.y - 1]]) {
        if (inMap(w, x, y) && !inBuilding(w, x, y) && !w.occ[idx(w, x, y)] && walkableBase(w, x, y)) return [x, y];
      }
    }
    return yardTile();
  }
  function wander(a, near = null) {
    let t;
    if (near) {
      for (let k = 0; k < 10; k++) {
        const x = near[0] + Math.round((rnd() - 0.5) * 4), y = near[1] + Math.round((rnd() - 0.5) * 3);
        if (inBuilding(w, x, y) && !w.room[idx(w, x, y)] && !w.occ[idx(w, x, y)] && walkableBase(w, x, y)) { t = [x, y]; break; }
      }
    }
    t ||= randomCorridor(w);
    releaseSpot(a);
    goTo(a, t[0], t[1], 'wander');
  }
  function leave(a) {
    releaseSpot(a);
    if (a.kind === 's' && sim.street?.goHome(a)) return;   // till bussen eller cykeln
    const [x, y] = spawnPoint();
    if (!goTo(a, x, y, 'home')) { sim.agents.delete(a.id); }
  }

  // ---------- en elevs beslut ----------
  function treatRoomFor(cond) {
    const C = CONDITIONS[cond];
    if (C.research && !researchDone(C.research)) return { why: 'research' };
    const type = Object.keys(ROOMS).find((k) => ROOMS[k].staff === C.role);
    const rooms = roomsOf(w, type);
    if (!rooms.length) return { why: 'room', type };
    const staffed = rooms.filter((r) => S.staff.some((s) => s.room === r.id && s.role === C.role));
    if (!staffed.length) return { why: 'staff', type, role: C.role };
    // kortast kö
    staffed.sort((p, q) => queueLen(p) - queueLen(q));
    return { room: staffed[0] };
  }
  sim.treatRoomFor = treatRoomFor;
  const queueLen = (r) => [...sim.agents.values()].filter((a) => a.task && a.task.room === r.id).length;
  sim.queueLen = queueLen;

  function decideStudent(a, per) {
    const st = a.ref;
    // krämpa → behandling (om det går)
    if (st.cond && st.cond.diag && per.kind !== 'home') {
      const t = treatRoomFor(st.cond.id);
      if (t.room) {
        if (!a.task || a.task.room !== t.room.id) { a.task = { room: t.room.id, state: 'queue' }; }
        const r = t.room;
        const pat = spotsIn([r], 'patient').concat(spotsIn([r], 'patient2'));
        const staff = S.staff.find((s) => s.room === r.id);
        const sa = staff && sim.agents.get('p' + staff.id);
        const staffReady = sa && sa.spot && sa.spot.use === 'treat' && !sa.path;
        if (a.task.state === 'queue' && staffReady && pat.some((s) => !s.taken) && firstInQueue(a, r)) {
          if (goSpot(a, pat, 'patient')) { a.task.state = 'going'; return; }
        }
        if (a.task.state === 'queue') { const d = r.door; if (!a.path && (Math.abs(a.x - d.ox) + Math.abs(a.y - d.oy) > 3 || a.goal !== 'queue')) { releaseSpot(a); wander(a, [d.ox, d.oy]); a.goal = 'queue'; } return; }
        return;
      }
      a.task = null;
    } else a.task = null;
    if (per.kind === 'home') {
      if (a.goal !== 'home') {
        // på väg hem: förbi skåpet och hämta jackan
        if (!a.lkHome && a.goal !== 'locker') { a.lkHome = true; if (rnd() < 0.45 && goSpot(a, allSpots('locker'), 'locker')) return; }
        leave(a);
      }
      return;
    }
    a.run = false;
    // rasten tar slut snart: tillbaka till bänken i god tid (springande om man är ute)
    const need = backIn(a, st);
    const ending = (per.kind === 'break' || per.kind === 'lunch') && per.to - S.min < need + 4;
    if (ending && st.cls) {
      const r = w.rooms.get(st.cls);
      const desks = r ? deskSpots(r) : [];
      const mine = desks.find((s) => s.taken === a.id) || desks.find((s) => !s.taken);
      if (mine && a.spot === mine && !a.path && Math.round(a.x) === mine.x && Math.round(a.y) === mine.y) { a.goal = 'desk'; return; }
      if (mine) { releaseSpot(a); if (goTo(a, mine.x, mine.y, 'desk')) { mine.taken = a.id; a.spot = mine; a.run = outside(a.x, a.y) ? 2 : per.to - S.min < need - 3; } return; }
    }
    if (st.toilet > 0.75 && (per.kind !== 'lesson' || st.toilet > 1)) {
      const sp = spotsIn(roomsOf(w, 'toilet'), 'toilet');
      if (sp.length && goSpot(a, sp, 'toilet')) return;
    }
    // morgonen: den som kommer tidigt leker en stund på skolgården innan klockan ringer
    if (per.kind === 'arrive' && per.to - S.min > need + 6 && outside(a.x, a.y) && !a.played) {
      a.played = true;
      const play = allSpots('play').filter((s) => !s.taken);
      if (play.length && rnd() < 0.6 && goPlay(a)) { a.run = true; return; }
    }
    // morgonen: in och lägga väskan i skåpet innan lektionen
    if (per.kind === 'arrive' && !a.lockered && per.to - S.min > need + 12) {
      a.lockered = true;
      if (rnd() < 0.7 && goSpot(a, allSpots('locker'), 'locker')) return;
    }
    if (per.kind === 'lesson' || per.kind === 'arrive') {
      const r = w.rooms.get(st.cls);
      if (!r) { wander(a); return; }
      // egen bänk: den som eleven hade, annars en ledig
      const desks = deskSpots(r);
      const mine = desks.find((s) => s.taken === a.id) || desks.find((s) => !s.taken);
      if (mine) { if (a.spot !== mine || a.path) { releaseSpot(a); if (goTo(a, mine.x, mine.y, 'desk')) { mine.taken = a.id; a.spot = mine; a.run = per.kind === 'lesson' || outside(a.x, a.y); } } return; }
      wander(a, [r.door.ox, r.door.oy]);
      return;
    }
    if (per.kind === 'lunch') {
      const cafes = roomsOf(w, 'cafe');
      if (cafes.length && !st.ate) {
        if (goSpot(a, spotsIn(cafes, 'food'), 'food')) return;
      }
      if (cafes.length && !st.full && goSpot(a, spotsIn(cafes, 'eat'), 'eat')) return;
    }
    // rast: ut och leka (lekplatserna först), annars snacks, vatten, bänk, bibliotek eller bara gå runt
    // ut bara om man hinner fram och tillbaka (inifrån: till ingången och några rutor ut, två gånger, plus lite lek)
    const trip = outside(a.x, a.y) ? need : 2 * (1 + (Math.abs(a.x - w.ex) + Math.abs(a.y - w.ey)) / (1.49 * RUSH) + 2) + 3;
    // kompisar söker upp varandra på rasten
    if (st.friends?.length && rnd() < 0.3) {
      const f = st.friends.map((id) => sim.agents.get('s' + id)).find((b) => b && !b.path && ['wander', 'out', 'bench'].includes(b.goal));
      if (f && (outside(f.x, f.y) === outside(a.x, a.y) || per.to - S.min > 20)) {
        const nx = Math.round(f.x) + (rnd() < 0.5 ? 1 : -1), ny = Math.round(f.y);
        if (inMap(w, nx, ny) && walkableBase(w, nx, ny) && !w.occ[idx(w, nx, ny)]) { releaseSpot(a); if (goTo(a, nx, ny, f.goal === 'out' ? 'out' : 'wander')) { a.run = outside(f.x, f.y) ? 2 : false; return; } }
      }
    }
    // snackautomaten lockar före leken (annars hinner ingen köpa när det finns en skolgård)
    if (!a.bought && rnd() < 0.35 && goSpot(a, allSpots('vend'), 'vend')) { a.bought = true; return; }
    // Kunskapsön: Musiksalen, Bildsalen och Observatoriet lockar på rasterna (en gång per rast)
    if (!a.visited && rnd() < 0.4 && goVisit(a, per.to - S.min)) { a.visited = true; return; }
    if (per.to - S.min > trip + 2) {
      // Vintersportveckan (js/vinter.js): skridskor på isbanan
      if (vinterHar(sim) && rnd() < 0.35) { const t = banRuta(w, rnd); if (t) { releaseSpot(a); if (goTo(a, t[0], t[1], 'out')) { a.run = 2; return; } } }
      const play = allSpots('play').filter((s) => !s.taken);
      if (play.length && rnd() < 0.7 && goPlay(a)) { a.run = 2; return; }
      if (rnd() < 0.3) { const t = yardTile(); if (t) { releaseSpot(a); if (goTo(a, t[0], t[1], 'out')) { a.run = 2; return; } } }
    }
    const k = rnd();
    if (k < 0.1 && goSpot(a, allSpots('vend'), 'vend')) return;
    if (k < 0.18 && goSpot(a, allSpots('locker'), 'locker')) return;
    if (k < 0.24 && goSpot(a, allSpots('admire'), 'admire')) return;
    if (k < 0.25 && goSpot(a, allSpots('drink'), 'drink')) return;
    if (k < 0.45 && goSpot(a, spotsIn(roomsOf(w, 'library'), 'read'), 'read')) return;
    if (k < 0.6 && goSpot(a, allSpots('sitbench'), 'bench')) return;
    wander(a);
  }
  // ett av besöksrummen (VISIT i data.js), slumpvis bland dem som har lediga platser
  // bara platser som eleven hinner till, stannar minst tre minuter vid och hinner tillbaka från (apprapporten 21 dec, a104)
  function goVisit(a, kvar = Infinity) {
    const hinner = (q) => kvar > 2 + (Math.abs(a.x - q.x) + Math.abs(a.y - q.y)) / (0.9 * RUSH) + 3 + backIn(q, a.ref) + 4;
    const opts = Object.entries(VISIT).map(([type, v]) => ({ v, sp: spotsIn(roomsOf(w, type), v.use).filter((q) => !q.taken && hinner(q)) })).filter((o) => o.sp.length);
    if (!opts.length) return false;
    const sp = S.idrDag === S.term && S.termDay === IDROTTSDAG ? opts.filter((o) => o.v.use === 'sport' || o.v.use === 'swim') : [];   // idrottsdagen
    const o = pick(sp.length ? sp : opts);
    return goSpot(a, o.sp, o.v.use);
  }
  const IDROTTSDAG = 5;   // termindagen för Idrottsöns idrottsdag (s9)
  const VISIT_USE = Object.fromEntries(Object.values(VISIT).map((v) => [v.use, v]));
  function firstInQueue(a, r) {
    const q = [...sim.agents.values()].filter((b) => b.task && b.task.room === r.id && b.task.state === 'queue').sort((p, q2) => (p.ref.cond?.since || 0) - (q2.ref.cond?.since || 0) || p.ref.id - q2.ref.id);
    return q[0] === a;
  }

  // ---------- personalens beslut ----------
  function decideStaff(a, per) {
    const p = a.ref;
    if (per.kind === 'home') { if (a.goal !== 'home') leave(a); return; }
    const tired = p.energy < 0.35;
    const breakTime = per.kind === 'break' || per.kind === 'lunch';
    const staffRooms = roomsOf(w, 'staff');
    if (breakTime && p.role === 'teacher' && isDuty(p) && yards().length && !tired && per.to - S.min > 10) { /* rastvakt i dag */ } else
    if ((breakTime || tired) && staffRooms.length && (p.energy < 0.85 || breakTime) && !(p.role !== 'teacher' && !tired && p.energy > 0.6)) {
      if (a.goal === 'rest' && a.spot) return;
      if (goSpot(a, spotsIn(staffRooms, 'rest'), 'rest')) return;
    }
    if (p.role === 'janitor') {
      // närmaste skräp
      let best = null, bd = 1e9;
      for (const [k] of w.litter) { const x = k % w.W, y = (k / w.W) | 0, d = Math.abs(x - a.x) + Math.abs(y - a.y); if (d < bd && !claimedLitter.has(k)) { bd = d; best = k; } }
      if (best !== null) {
        claimedLitter.set(best, a.id);
        releaseSpot(a);
        if (goTo(a, best % w.W, (best / w.W) | 0, 'clean')) { a.litter = best; return; }
        claimedLitter.delete(best);
      }
      if (!a.path) wander(a);
      return;
    }
    const r = w.rooms.get(p.room);
    if (!r) { if (!a.path) wander(a); return; }
    if (p.role === 'teacher') {
      if (breakTime && per.to - S.min > 10 && isDuty(p) && yards().length) {
        if (a.goal === 'duty') return;
        const tt = dutyTile();
        if (tt) { releaseSpot(a); if (goTo(a, tt[0], tt[1], 'duty')) return; }
      }
      if (breakTime && per.to - S.min > 10) { if (!a.path && a.goal !== 'rest') wander(a, [r.door.ox, r.door.oy]); return; }
      const sp = spotsIn([r], 'teach');
      if (a.spot && a.spot.use === 'teach' && sp.includes(a.spot)) return;
      if (goSpot(a, sp, 'teach')) { a.run = outside(a.x, a.y) ? 2 : true; return; }   // skyndar sig som eleverna
      return;
    }
    if (p.role === 'researcher') {
      const sp = spotsIn([r], 'research');
      if (a.spot && a.spot.use === 'research' && sp.includes(a.spot)) return;
      if (goSpot(a, sp, 'research')) return;
      return;
    }
    const sp = spotsIn([r], 'treat');
    if (a.spot && a.spot.use === 'treat' && sp.includes(a.spot)) return;
    goSpot(a, sp, 'treat');
  }
  const claimedLitter = new Map();
  // spelminuter som behövs för att hinna till bänken (springande, med lite marginal)
  function backIn(a, st) {
    const r = st && w.rooms.get(st.cls);
    if (!r) return 6;
    if (!outside(a.x, a.y)) return 3 + (Math.abs(a.x - r.door.ox) + Math.abs(a.y - r.door.oy)) / (0.9 * (sim.rast ? RUSH : 1));
    // ute: först till ingången, sedan in till klassrummet (springer, a.run = 2, och skyndar sig på rasten)
    const ut = Math.abs(a.x - w.ex) + Math.abs(a.y - w.ey), inne = Math.abs(w.ex - r.door.ox) + Math.abs(w.ey - r.door.oy);
    return 3 + ut / (2 * RUSH) + inne / (1.4 * RUSH);
  }
  // dagens rastvakt: lärarna turas om (en per dag)
  function isDuty(p) {
    const tch = S.staff.filter((q) => q.role === 'teacher' && q.room).sort((x, y) => x.id - y.id);
    return tch.length > 0 && tch[S.day % tch.length] === p;
  }
  sim.isDuty = isDuty;

  // ---------- rörelse ----------
  function moveAgent(a, dm) {
    if (!a.path || !a.path.length) return true;
    let budget = a.bike ? WALK * dm * 3.2 : WALK * dm * (a.kind === 'p' ? 1 + fx(a.ref, 'speed') * 0.5 : 1) * (a.run === 2 ? 2.4 : a.run ? 1.5 : 1) * (outside(a.x, a.y) ? 1.4 : 1) * (a.kind === 's' && (sim.rast || a.run === 2) ? RUSH : 1) * (Math.round(a.y) === w.street ? 2.2 : 1) * (a.kind === 'd' ? a.speed : 1);
    while (budget > 0 && a.path.length) {
      const [tx, ty] = a.path[0];
      // vägen kan ha blivit blockerad (nytt rum): räkna om
      if (a.step === 0) {
        const cx = Math.round(a.x), cy = Math.round(a.y);
        if ((tx !== cx || ty !== cy) && (!walkableBase(w, tx, ty) || !canStep(w, cx, cy, tx, ty))) { a.path = null; a.goal = null; releaseSpot(a); return true; }
      }
      const dx = tx - a.x, dy = ty - a.y, d = Math.abs(dx) + Math.abs(dy);
      if (Math.abs(dx) > Math.abs(dy)) a.face = dx > 0 ? 'right' : 'left'; else if (dy !== 0) a.face = dy > 0 ? 'down' : 'up';
      if (d <= budget) { a.x = tx; a.y = ty; budget -= d; a.path.shift(); a.step = 0; } else { a.x += Math.sign(dx) * Math.min(Math.abs(dx), budget); a.y += Math.sign(dy) * Math.min(Math.abs(dy), budget); budget = 0; a.step = 1; }
      a.walk = (a.walk || 0) + dm;
    }
    if (!a.path.length) { a.path = null; arrive(a); return true; }
    return false;
  }
  function arrive(a) {
    if (a.goal === 'home') { sim.agents.delete(a.id); if (a.kind === 'p' && a.litter != null) claimedLitter.delete(a.litter); return; }
    if (sim.street?.arrive(a)) return;   // busshållplatsen och cykelstället
    if (a.spot) { a.pose = a.spot.pose; a.face = a.spot.face; }
    if (a.goal === 'clean' && a.litter != null) { a.wait = 6; a.cleaning = a.litter; }
    if (a.goal === 'vend') { const vo = [...w.objs.values()].find((o) => o.spots.includes(a.spot)); if (vo) vo.earned = (vo.earned || 0) + ECON.vendingIncome; S.cash += ECON.vendingIncome; S.stats.vend = (S.stats.vend || 0) + ECON.vendingIncome; vendFloat(vo, a); a.wait = 2; a.ref.happy = clamp(a.ref.happy + 3, 0, 100); if (rnd() < 0.45) dropLitter(a.x, a.y + 1); }
    if (a.goal === 'locker') { a.wait = 1.5; a.ref.happy = clamp(a.ref.happy + 1.5, 0, 100); }
    if (a.goal === 'admire') { a.wait = 3; a.ref.happy = clamp(a.ref.happy + 1, 0, 100); }
    if (a.goal === 'drink') { a.wait = 5; a.ref.happy = clamp(a.ref.happy + 2, 0, 100); }
    if (a.goal === 'toilet') { a.wait = 10; }
    if (a.goal === 'food') { a.wait = 6; }
    if (a.goal === 'eat') { a.wait = 25; }
    if (a.goal === 'read') { a.wait = 20; }
    if (a.goal === 'bench') { a.wait = 15; }
    if (VISIT_USE[a.goal]) { const v = VISIT_USE[a.goal]; a.wait = v.wait; if (a.ref.happy != null) a.ref.happy = clamp(a.ref.happy + v.happy, 0, 100); if (a.goal === 'sport' || a.goal === 'swim') S.stats.sport = (S.stats.sport || 0) + 1; else if (a.goal !== 'stargaze') S.stats.culture = (S.stats.culture || 0) + 1; else S.stats.stars = (S.stats.stars || 0) + 1; }
    if (a.kind === 'd') { a.wait = 5 + rnd() * 14; if (!a.spot) a.pose = rnd() < 0.6 ? 'sit' : 'stand'; petted(a); }
    if (a.goal === 'wander' || a.goal === 'queue') { a.wait = 4 + rnd() * 10; }
    if (a.goal === 'play' || a.goal === 'out' || a.goal === 'duty') { const per = periodAt(S.min); a.wait = Math.max(3, per.to - S.min - (a.kind === 's' ? backIn(a, a.ref) : 10)); if (a.goal === 'out') a.wait = Math.min(a.wait, 6 + rnd() * 8); }
    a.run = false;
    sim.life?.arrive(a);
    if (a.goal === 'patient' && a.task) { a.task.state = 'treat'; a.task.left = a.task.total = CONDITIONS[a.ref.cond.id].time; }
  }
  function dropLitter(x, y) {
    x = Math.round(x); y = Math.round(y);
    // en papperskorg i närheten tar det mesta
    for (const o of w.objs.values()) if (o.key === 'trash_bin' && Math.abs(o.x - x) + Math.abs(o.y - y) <= 4 && rnd() < 0.8) return;
    const tries = [[x, y], [x + 1, y], [x - 1, y], [x, y + 1]];
    for (const [tx, ty] of tries) {
      if (inBuilding(w, tx, ty) && !w.room[idx(w, tx, ty)] && !w.occ[idx(w, tx, ty)] && walkableBase(w, tx, ty)) { const k = idx(w, tx, ty); w.litter.set(k, Math.min(1, (w.litter.get(k) || 0) + 0.5)); return; }
    }
  }

  // ---------- ett steg ----------
  let lastPeriod = null;
  sim.update = (dtReal) => {
    sim.t += dtReal;
    for (const f of sim.floats) { f.life -= dtReal; f.y -= dtReal * 0.6; }
    sim.floats = sim.floats.filter((f) => f.life > 0);
    if (sim.paused) return;
    if (S.phase === 'night') { sim.night += dtReal; if (sim.night > 1.4) startDay(); return; }
    // rasterna går i halv takt (samma spelminuter, men man hinner se leken på skolgården)
    const per0 = periodAt(S.min);
    sim.rast = per0.kind === 'break' || per0.kind === 'lunch' || per0.kind === 'arrive' || (per0.kind === 'home' && S.min < DAY_END + 50);   // morgonen och hemgången också: man hinner se bussen och cyklarna
    let dm = dtReal * MIN_PER_SEC * sim.speed * (sim.rast ? 0.5 : 1);
    dm = Math.min(dm, 3);
    S.min += dm;
    const per = periodAt(S.min);
    if (lastPeriod !== per.kind + per.from) {
      const was = lastPeriod; lastPeriod = per.kind + per.from;
      if (was !== null && (per.kind === 'lesson' || per.kind === 'break' || per.kind === 'lunch' || per.kind === 'home')) { sound('bell'); sim.life?.bell(per); for (const ag of sim.agents.values()) { ag.bought = false; ag.visited = false; } }
      // nytt pass: alla tänker om direkt (även de som är på väg någonstans)
      const keep = new Set(['home', 'patient', 'toilet', 'clean']);
      for (const a of sim.agents.values()) {
        a.think = 0;
        if (keep.has(a.goal) || (a.task && a.task.state === 'treat')) continue;
        if (a.goal !== 'desk' && a.goal !== 'teach' && a.goal !== 'treat' && a.goal !== 'research') { a.wait = 0; if (a.path) { a.path = null; a.goal = null; } }
        else if (per.kind !== 'lesson' && per.kind !== 'arrive' && a.goal !== 'treat' && a.goal !== 'research') { a.wait = 0; a.path = null; a.goal = null; }
        a.x = Math.round(a.x); a.y = Math.round(a.y);
      }
    }
    // morgon: in kommer de
    if (per.kind !== 'home') {
      // morgonen: eleverna droppar in under en kvart (sist kvar kommer direkt, så att ingen blir sen)
      const rate = S.min < DAY_START + 8 ? 0.35 : 1;
      for (const st of S.students) if (!st.absent && !sim.agents.has('s' + st.id) && rnd() < dm * rate && !st.left && !sim.street?.hold(st)) spawnStudent(st, true);
      // personalen kommer före eleverna (apprapporten 17 dec, a21: läraren var vid katedern 08:48 för en lektion 08:10)
      for (const p of S.staff) if (!sim.agents.has('p' + p.id) && rnd() < dm * (S.min < DAY_START + 10 ? 2.5 : 0.6) && !p.left) spawnStaff(p, true);
    }
    tickAgents(dm, per);
    sim.life.update(dtReal, per);
    sim.street?.update(dtReal * sim.speed, dm);
    sim.events?.tick(dtReal);
    tickLearning(dm, per);
    tickResearch(dm);
    if (per.kind === 'home' && (S.min > DAY_END + 50 || ![...sim.agents.values()].length)) endDay();
  };

  function tickAgents(dm, per) {
    for (const a of [...sim.agents.values()]) {
      if (a.kind === 'd') { /* skoldjur: inga behov */ } else if (a.kind === 's') {
        const st = a.ref;
        st.toilet += dm * 0.0016;
        if (a.goal === 'toilet' && !a.path) st.toilet = Math.max(0, st.toilet - dm * 0.05);
        if (st.toilet > 1.2 && !roomsOf(w, 'toilet').length) st.happy = clamp(st.happy - dm * 0.05, 0, 100);
        if (a.goal === 'play' && !a.path) st.happy = clamp(st.happy + dm * 0.05, 0, 100);
      } else {
        const p = a.ref;
        const working = a.spot && ['teach', 'treat', 'research'].includes(a.spot.use) && !a.path;
        if (a.goal === 'rest' && !a.path) p.energy = clamp(p.energy + dm * 0.006, 0, 1);
        else if (working || a.goal === 'clean') p.energy = clamp(p.energy - dm * 0.0011 * (1 - fx(p, 'energy')), 0, 1);
      }
      // på rasten håller eleverna koll på klockan (även mitt i leken), så att de hinner in när det ringer
      if (a.kind === 's' && sim.rast && !a.path && a.goal && !['desk', 'eat', 'food', 'patient', 'toilet'].includes(a.goal) && per.to - S.min < backIn(a, a.ref) + 4 && (a.think > 0 || a.wait > 0)) {
        if (a.wait > 0) { a.wait = 0; releaseSpotIfTransient(a); a.goal = null; }
        a.think = 0;
      }
      if (a.wait > 0) {
        a.wait -= dm;
        if (a.cleaning != null && a.wait <= 0) { w.litter.delete(a.cleaning); claimedLitter.delete(a.cleaning); a.cleaning = null; a.litter = null; a.goal = null; }
        if (a.wait <= 0 && a.goal !== 'patient') { releaseSpotIfTransient(a); a.goal = null; }
        continue;
      }
      if (a.path) { moveAgent(a, dm); continue; }
      // behandling pågår
      if (a.kind === 's' && a.task && a.task.state === 'treat') { tickTreatment(a, dm); continue; }
      a.think -= dm;
      if (a.think > 0 && a.goal) continue;
      a.think = 8 + rnd() * 6;
      if (a.kind === 's') decideStudent(a, per); else if (a.kind === 'd') decidePet(a, per); else decideStaff(a, per);
    }
  }
  function releaseSpotIfTransient(a) { if (a.spot && !['desk', 'teach', 'treat', 'research'].includes(a.goal)) releaseSpot(a); if (a.goal === 'food' && a.ref) a.ref.ate = true; if (a.goal === 'eat' && a.ref) a.ref.full = true; }

  function tickTreatment(a, dm) {
    const st = a.ref, r = w.rooms.get(a.task.room);
    const staff = r && S.staff.find((s) => s.room === r.id);
    const sa = staff && sim.agents.get('p' + staff.id);
    if (!r || !staff || !sa || sa.path || !st.cond) { a.task.state = 'queue'; releaseSpot(a); return; }
    a.task.left -= dm * (1 + (r.niva || 0) * 0.1) * (0.7 + staff.skill * 0.12) * (1 + fx(staff, 'speed')) * (staff.energy < 0.3 ? 0.7 : 1);
    if (a.task.left > 0) return;
    const chance = clamp(0.55 + staff.skill * 0.08 + resVal('cure_all') + fx(staff, 'cure'), 0.3, 0.97);
    if (rnd() < chance) {
      const C = CONDITIONS[st.cond.id];
      st.cond = null; st.happy = clamp(st.happy + 14, 0, 100);
      S.stats.cured++; S.rep = clamp(S.rep + 0.25, 0, 100);
      float(a.x, a.y - 1.2, '♥', '#f29bb5');
      sim.life?.cured(a, sa);
      say(sim.T('{0} är botad från {1}!', st.name, sim.T(C.name)), 'good', [a.x, a.y]);
      sound('cure');
      if (S.stats.cured === 1) st8('forsta_bot');
    } else {
      float(a.x, a.y - 1.2, '?', '#d9493d');
      a.moln = 2.2;   // ett litet regnmoln över eleven (apprapporten 17 dec, a25)
      say(sim.T('Behandlingen av {0} misslyckades – försöker igen.', st.name), 'bad', [a.x, a.y]);
    }
    a.task = null; releaseSpot(a); a.goal = null; a.think = 0;
  }

  // ---------- lärande ----------
  sim.learnRate = (r) => {
    const t = S.staff.find((s) => s.room === r.id && s.role === 'teacher');
    if (!t) return 0;
    let m = 0.72 + t.skill * 0.11 + fx(t, 'learn');
    const items = r.items.map((id) => w.objs.get(id)).filter(Boolean);
    const deco = items.filter((o) => o.deco).reduce((s, o) => s + (DECOR[o.deco].learn || 0) + (DECOR[o.deco].decor || 0) * 0.008, 0);
    m += Math.min(0.15, deco) + resVal('learn');
    m += (r.niva || 0) * 0.03;   // upprustat klassrum
    if (roomsOf(w, 'library').length) m += 0.05;
    if (roomsOf(w, 'art').length) m += 0.04;   // Bildsalen: kreativa elever
    if (roomsOf(w, 'cafe').length) m += sim.meny().learn;   // skolmaten: fisk
    m += sim.events?.radLar?.() || 0;   // elevrådet (s105)
    const n = S.students.filter((s) => s.cls === r.id).length;
    m *= n <= 8 ? 1.06 : n <= 14 ? 1 : n <= 20 ? 0.93 : n <= 28 ? 0.86 : 0.8;   // stora klasser lär sig långsammare
    if (t.energy < 0.3) m *= 0.75;
    m *= 1 - sim.disruption(r);
    m *= sim.events?.learnMul(r) ?? 1;   // sjuk lärare utan vikarie
    return m;
  };
  // bråkiga elever i klassen stör: 3 % per elev, högst 15 %
  // skolmaten (s104): veckans meny, husmanskost tills spelaren väljer
  sim.meny = () => MENYER[S.meny] || MENYER.husman;
  sim.matRop = () => sim.meny().rop.map((x) => sim.T(x));
  sim.unrulyIn = (r) => S.students.filter((s) => s.cls === r.id && sim.unruly(s)).length;
  sim.disruption = (r) => Math.min(0.15, sim.unrulyIn(r) * 0.03);
  // hur långt terminen har kommit (0–1) och betygsprognosen: elevens takt hittills framräknad till terminens slut.
  // Utan prognos visar elevrutan bara E och F mitt i terminen (kunskapen växer ju hela terminen).
  // första terminen i första skolan är 5 skoldagar, så att betyget och första stjärnan kommer efter ~6 minuter (apprapporten 21 dec, m105)
  sim.termDays = () => (S.level === 0 && S.term === 1 && !S.fritt ? 5 : TERM_DAYS);
  sim.termProgress = () => Math.min(1, ((S.termDay - 1) + Math.max(0, Math.min(1, (S.min - DAY_START) / (DAY_END - DAY_START)))) / sim.termDays());
  sim.forecast = (st) => {
    const p0 = st.p0 || 0, k0 = st.k0 || 0, gick = sim.termProgress() - p0;
    if (gick < 0.06) return null;
    return gradeOf(Math.min(100, k0 + (st.know - k0) * (1 - p0) / gick));
  };
  const BASE_LEARN = 0.046;   // kunskap per lektionsminut vid faktor 1 (≈ 80 över en termin)
  function tickLearning(dm, per) {
    if (per.kind !== 'lesson') return;
    for (const r of roomsOf(w, 'class')) {
      const t = S.staff.find((s) => s.room === r.id && s.role === 'teacher');
      const ta = t && sim.agents.get('p' + t.id);
      if (!ta || ta.path || !ta.spot || ta.spot.use !== 'teach') continue;
      const rate = sim.learnRate(r);
      for (const st of S.students) {
        if (st.cls !== r.id) continue;
        const a = sim.agents.get('s' + st.id);
        if (!a || a.path || a.goal !== 'desk') continue;
        let g = BASE_LEARN * rate * st.apt * (0.75 + st.happy / 200) * TERM_DAYS / sim.termDays();   // kortare termin = samma betyg (m105)
        if (st.cond) g *= 1 - CONDITIONS[st.cond.id].pen;
        st.know = Math.min(100, st.know + g * dm);
        // synligt lärande (apprapporten 17 dec, m11): ett «+» stiger från bänken för varje och en halv kunskapspoäng
        st.kf = (st.kf || 0) + g * dm;
        if (st.kf >= 1.5 && st.know < 100) { st.kf = 0; float(a.x, a.y - 0.6, '+1', '#6cc05a'); }
        // läraren märker krämpor
        if (st.cond && !st.cond.diag) {
          st.cond.dg = (st.cond.dg || 0) + dm * (0.5 + t.skill * 0.25);
          if (st.cond.dg > 35) diagnosed(st, a);
        }
      }
    }
  }
  function diagnosed(st, a) {
    st.cond.diag = true;
    const C = CONDITIONS[st.cond.id], t = treatRoomFor(st.cond.id);
    const who = sim.T(ROLES[C.role].name);
    if (t.why === 'research') say(sim.T('{0} har {1}. Labbet måste forska fram ett botemedel!', st.name, sim.T(C.name)), 'warn', [a.x, a.y]);
    else if (t.why === 'room') say(sim.T('{0} har {1} – bygg {2}!', st.name, sim.T(C.name), sim.T(ROOMS[t.type].name)), 'warn', [a.x, a.y]);
    else if (t.why === 'staff') say(sim.T('{0} har {1} – anställ en {2}!', st.name, sim.T(C.name), who.toLowerCase()), 'warn', [a.x, a.y]);
    else say(sim.T('{0} har {1} → {2}', st.name, sim.T(C.name), who), 'info', [a.x, a.y]);
  }

  // ---------- forskning ----------
  sim.availableResearch = () => RESEARCH_ORDER.filter((id) => RESEARCH[id].lvl <= S.level + 1 && !researchDone(id) && (RESEARCH[id].kind !== 'cure' || L.conds.includes(RESEARCH[id].cond)));
  function tickResearch(dm) {
    const labs = roomsOf(w, 'lab');
    if (!labs.length) return;
    if (!S.research.cur || researchDone(S.research.cur)) { S.research.cur = sim.availableResearch()[0] || null; S.research.pts = 0; }
    if (!S.research.cur) return;
    let pts = 0;
    for (const p of S.staff) {
      if (p.role !== 'researcher') continue;
      const a = sim.agents.get('p' + p.id);
      if (!a || a.path || !a.spot || a.spot.use !== 'research') continue;
      pts += dm * (1 + (w.rooms.get(p.room)?.niva || 0) * 0.1) * (0.55 + p.skill * 0.2) * (1 + fx(p, 'research')) * (p.energy < 0.3 ? 0.7 : 1);
    }
    S.research.pts += pts * (sim.hooks.researchBoost?.() || 1) * (roomsOf(w, 'observatory').length ? 1.25 : 1);
    const R = RESEARCH[S.research.cur];
    if (S.research.pts >= R.pts) {
      S.research.done.push(S.research.cur);
      say(sim.T('Färdigforskat: {0}! {1}', sim.T(R.name), sim.T(R.desc)), 'good');
      sound('research');
      S.research.cur = sim.availableResearch()[0] || null; S.research.pts = 0;
      checkGoals();
    }
  }
  sim.setResearch = (id) => { if (S.research.cur !== id) { S.research.cur = id; S.research.pts = 0; } };

  // ---------- dagar och terminer ----------
  // ---------- utflykter (s8) ----------
  // S.utfl = [{ room, day, mal, term }]: klassen är borta dagen day och får kunskap och trivsel på kvällen
  sim.utflyktFor = (roomId) => (S.utfl || []).find((u) => u.room === roomId && u.term === S.term);
  sim.utflyktPris = (roomId) => utflyktPris(S.students.filter((q) => q.cls === roomId).length, S.level);
  sim.bokaUtflykt = (roomId) => {
    if (sim.utflyktFor(roomId)) return null;
    const pris = sim.utflyktPris(roomId);
    if (S.cash < pris) return null;
    S.cash -= pris;
    const u = { room: roomId, day: S.phase === 'day' ? S.day + 1 : S.day, mal: pick(UTFLYKT_MAL), term: S.term };
    (S.utfl ||= []).push(u);
    S.utfl = S.utfl.filter((x) => x.term >= S.term - 1);
    return u;
  };
  function startDay() {
    S.phase = 'day'; sim.night = 0; S.min = DAY_START; lastPeriod = null;
    for (const st of S.students) { st.left = false; st.ate = false; st.full = false; }
    for (const p of S.staff) { p.left = false; p.energy = clamp(p.energy + 0.5, 0, 1); }
    // krämpor dyker upp på morgonen
    const prev = resVal('prevent');
    const litterN = w.litter.size, n = Math.max(1, S.students.length);
    for (const st of S.students) {
      if (st.absent > 0) { st.absent--; continue; }
      if (st.cond) {
        // obehandlad länge → hem en dag
        if (S.day - st.cond.since >= 3 && rnd() < 0.5) {
          st.absent = 1; S.rep = clamp(S.rep - 1, 0, 100);
          say(sim.T('{0} stannade hemma med {1}. Föräldrarna är missnöjda.', st.name, sim.T(CONDITIONS[st.cond.id].name)), 'bad');
        }
        continue;
      }
      const p = 0.045 * (1.35 - st.happy / 100) * (1 - prev) * (1 + Math.min(0.5, litterN / n)) * (roomsOf(w, 'pool').length ? 0.85 : 1);   // simhallen: färre krämpor
      if (rnd() < p) giveCondition(st);
    }
    // idrottsdag på Idrottsön (s9): en dag varje termin, medaljerna delas ut på kvällen
    if (L.world === 'idrott' && S.termDay === IDROTTSDAG && S.idrDag !== S.term) { S.idrDag = S.term; say(sim.T('Idrottsdag! Eleverna tävlar i Gympasalen och Simhallen på rasterna. Medaljerna delas ut i kväll.'), 'good'); st8('idrottsdag_start'); }
    // utflykt i dag: klassen åker iväg (borta hela dagen, tillbaka i morgon)
    for (const u of S.utfl || []) if (u.day === S.day && !u.klar) {
      const kl = S.students.filter((q) => q.cls === u.room);
      for (const q of kl) { q.absent = 1; q.cond = null; }
      const tch = S.staff.find((p) => p.room === u.room);
      say(sim.T('{0}s klass åker på utflykt till {1} i dag!', tch ? tch.name.split(' ')[0] : sim.T('Klassen'), sim.T(u.mal)), 'good');
    }
    // andra dagen får någon alltid snuva (så att spelaren lär sig skolsköterskan)
    if (S.day === 2 && !S.students.some((s) => s.cond) && S.students.length) giveCondition(pick(S.students), 'sniffles');
    for (const r of roomsOf(w, 'class')) if (S.staff.some((s) => s.room === r.id)) enroll(r);
    S.stats.studentsMax = Math.max(S.stats.studentsMax, S.students.length);
    sim.events?.dayStart();
    spawnPets();
    sim.hooks.onDayStart?.();
    checkGoals();
  }
  function giveCondition(st, id) {
    const pool = L.conds;
    if (!id && sim.events?.blockSniffles()) id = pick(pool.filter((c) => c !== 'sniffles')) || null;   // handsprit
    if (!id && pool.length && sim.events?.blockSniffles()) return;
    id ||= pick(pool);
    st.cond = { id, diag: false, since: S.day, dg: 0 };
    sound('sick');
  }
  sim.giveCondition = giveCondition;

  function endDay() {
    for (const a of [...sim.agents.values()]) { releaseSpot(a); }
    sim.agents.clear(); claimedLitter.clear(); sim.life?.clear();
    const present = S.students.length;
    const income = present * ECON.skolpeng;
    const salaries = S.staff.reduce((s, p) => s + p.salary, 0);
    const mat = roomsOf(w, 'cafe').length ? present * sim.meny().kr : 0;   // skolmaten (s104)
    S.cash += income - salaries - mat;
    // trivsel driver ryktet lite varje dag
    const avgHappy = S.students.length ? S.students.reduce((s, st) => s + st.happy, 0) / S.students.length : 50;
    S.rep = clamp(S.rep + (avgHappy - 55) / 60, 0, 100);
    const principal = S.staff.find((p) => p.role === 'principal');
    if (principal && roomsOf(w, 'principal').length) S.rep = clamp(S.rep + 0.08 * principal.skill, 0, 100);
    if (roomsOf(w, 'observatory').length) S.rep = clamp(S.rep + 0.12, 0, 100);   // Observatoriet: skolan syns i tidningen
    for (const u of S.utfl || []) if (u.day === S.day && !u.klar) {
      u.klar = true;
      for (const q of S.students.filter((x) => x.cls === u.room)) { q.know = Math.min(100, q.know + 6); q.happy = Math.min(100, q.happy + 20); q.glad = 3; }   // glad: +trivsel i tre dagar
      say(sim.T('Klassen kom hem från {0}: mer kunskap och gladare elever!', sim.T(u.mal)), 'good');
      st8('utflykt_klar');
    }
    let idrott = null;
    if (S.idrDag === S.term && S.termDay === IDROTTSDAG && S.students.length >= 3) {
      const har = roomsOf(w, 'gymhall').length + roomsOf(w, 'pool').length;
      const pall = S.students.map((q) => ({ q, v: q.happy + q.know * 0.3 + rnd() * 40 })).sort((a, b) => b.v - a.v).slice(0, 3).map((x) => ({ name: x.q.name, sprite: x.q.sprite }));
      const kr = har ? Math.round(1500 * har * (1 + S.level * 0.3) / 50) * 50 : 0;
      if (har) { S.stats.idrottsdagar = (S.stats.idrottsdagar || 0) + 1; S.cash += kr; S.rep = clamp(S.rep + 2 * har, 0, 100); }
      idrott = { pall, kr, har, rep: 2 * har };
      st8(har ? 'idrottsdag_medalj' : 'idrottsdag_tom');
    }
    const summary = { day: S.day, income, salaries, mat, students: present, avgHappy, idrott };
    S.lastDay = summary;
    if (S.level === 0 && summary.day <= 40) st8('skoldag_' + summary.day);   // en händelse per skoldag i första skolan (apprapporten p1)
    S.day++; S.termDay++;
    let report = null;
    if (S.termDay > sim.termDays()) report = endTerm();
    S.phase = 'night'; sim.night = 0;
    tickHappiness();
    sim.hooks.onDayEnd?.(summary, report);
  }
  function tickHappiness() {
    const toilets = roomsOf(w, 'toilet').length, cafes = roomsOf(w, 'cafe').length;
    const deco = [...w.objs.values()].filter((o) => o.deco).reduce((s, o) => s + (DECOR[o.deco].decor || 0), 0);
    const n = Math.max(1, S.students.length);
    const decoScore = Math.min(12, deco / Math.max(1, n / 6) * 2.5);
    const litter = Math.min(15, (w.litter.size / n) * 40);
    // skolgården: lekplatserna ger trivsel (mer per elev om de räcker åt fler)
    const fun = yards().reduce((s, o) => s + (YARD[o.yard]?.fun || 0) * YARD[o.yard].slots.length, 0);
    const yardScore = Math.min(10, (fun / Math.max(4, n)) * 6);
    // Musiksalen och skoldjuren (Kunskapsön)
    const rustHappy = Math.min(12, [...w.rooms.values()].reduce((s, r) => s + (sim.rustSlag(r) === 'trivsel' ? (r.niva || 0) * 0.75 : 0), 0));   // upprustade rum
    const extraHappy = rustHappy + (roomsOf(w, 'music').length ? 4 : 0) + (roomsOf(w, 'gymhall').length ? 3 : 0) + Math.min(6, sim.petIds().length * 2);
    for (const st of S.students) {
      let target = 52 + decoScore - litter + (toilets ? 6 : -15) + (cafes ? 8 + sim.meny().happy : 0) + (sim.events?.radTrivsel?.() || 0) + resVal('happy') * 100 + yardScore + extraHappy;
      const t = S.staff.find((p) => p.room === st.cls);
      if (t) target += (fx(t, 'happy')) * 100;
      if (st.cond) target -= 12;
      target += Math.min(6, (st.friends?.length || 0) * 2) - (st.foe ? 3 : 0);   // kompisar gör skolan roligare
      if (st.glad > 0) { target += 25; st.glad--; }   // nyss hemma från en utflykt
      st.happy = clamp(st.happy + (target - st.happy) * 0.35, 0, 100);
    }
  }
  function endTerm() {
    const count = Object.fromEntries(GRADES.map((g) => [g, 0]));
    const perClass = [];
    for (const r of roomsOf(w, 'class')) {
      const list = S.students.filter((s) => s.cls === r.id);
      if (!list.length) continue;
      const g = list.map((s) => gradeOf(s.know));
      const t = S.staff.find((p) => p.room === r.id);
      perClass.push({ room: r.id, teacher: t ? t.name : null, n: list.length, grades: Object.fromEntries(GRADES.map((x) => [x, g.filter((y) => y === x).length])), top: list.slice().sort((a, b) => b.know - a.know)[0]?.name });
    }
    for (const st of S.students) { const g = gradeOf(st.know); count[g]++; st.last = g; }
    const bonus = GRADES.reduce((s, g) => s + count[g] * ECON.gradeBonus[g], 0);
    S.cash += bonus;
    S.rep = clamp(S.rep + (count.A * 1.2 + count.B * 0.5 - count.E * 0.6 - count.F * 1.2) * 0.5, 0, 100);
    S.stats.aBest = Math.max(S.stats.aBest, count.A);
    const rep = { term: S.term, count, bonus, perClass, students: S.students.length };
    // terminsavslutningen (apprapporten 17 dec, s4): eleverna på gården, A-eleverna först
    rep.elever = S.students.map((s) => ({ sprite: s.sprite, name: s.name, A: s.last === 'A' })).sort((a, b) => b.A - a.A).slice(0, 24);
    S.stats.terms.push({ term: S.term, count, bonus, tid: Date.now() });
    // personalen: en termin mer erfarenhet, och kursen i personalrummet ger en stjärna till
    rep.kurser = [];
    for (const p of S.staff) { p.erf = (p.erf || 0) + 1; if (p.kurs) { p.kurs = false; p.skill = Math.min(5, p.skill + 1); rep.kurser.push({ n: p.name, s: p.skill }); } }   // tid: veckoligan räknar terminer klara den här veckan
    if (S.term === 1) st8('termin1_klar');
    // ny termin: en del elever slutar, alla börjar om på ny kurs
    const kvar = [], slutar = [];
    for (const st of S.students) (rnd() > 0.2 ? kvar : slutar).push(st);
    // alumnerna (apprapporten 17 dec, s6): de som slutar med A; gick ingen A-elev ut tar den bästa A-eleven examen ibland
    if (!slutar.some((s) => s.last === 'A') && count.A > 0 && rnd() < 0.5) { const b = kvar.filter((s) => s.last === 'A').sort((a, b) => b.know - a.know)[0]; if (b) { kvar.splice(kvar.indexOf(b), 1); slutar.push(b); } }
    rep.alumner = slutar.filter((s) => s.last === 'A').map((s) => s.name);
    S.students = kvar;
    for (const st of S.students) { st.know = st.know * 0.25; st.k0 = st.know; st.p0 = 0; st.cond = null; st.absent = 0; }
    S.term++; S.termDay = 1;
    checkGoals();
    return rep;
  }

  // ---------- mål ----------
  sim.goalValue = (g) => {
    switch (g.t) {
      case 'aTerm': return S.stats.aBest;
      case 'rep': return Math.floor(S.rep);
      case 'cash': return Math.floor(S.cash);
      case 'cured': return S.stats.cured;
      case 'students': return S.students.length;
      case 'research': return S.research.done.length;
      case 'culture': return S.stats.culture || 0;
      case 'sport': return S.stats.sport || 0;
      case 'rust': return S.stats.rust || 0;
      case 'idrottsdag': return S.stats.idrottsdagar || 0;
      default: return 0;
    }
  };
  function checkGoals() {
    if (S.fritt) return;   // fritt bygge: inga mål och inga stjärnor
    L.goals.forEach((g, i) => {
      if (S.stars[i]) return;
      if (sim.goalValue(g) >= g.n) { S.stars[i] = true; sim.hooks.onStar?.(i, g); }
    });
  }
  sim.checkGoals = checkGoals;

  // ---------- rusta upp rum (balansrundan 23 dec) ----------
  // klassrum: +3 % lärtakt per steg, behandlingsrum och labbet: +10 % fart, övriga rum: trivsel i hela skolan. Alltid +1 rykte.
  sim.rustSlag = (r) => (r.type === 'class' ? 'larande' : r.type === 'lab' ? 'forskning' : ROOMS[r.type].staff ? 'behandling' : 'trivsel');
  sim.rustPris = (r) => rustPris(r.niva || 0, S.level);
  sim.rusta = (r) => {
    const pris = sim.rustPris(r);
    if (pris == null || S.cash < pris) return 0;
    S.cash -= pris; r.niva = (r.niva || 0) + 1; r.cost += pris;   // rivs rummet kommer halva tillbaka
    S.stats.rust = (S.stats.rust || 0) + 1; S.rep = clamp(S.rep + 1, 0, 100);
    checkGoals();
    return pris;
  };
  // rummet som är billigast att rusta upp (klassrummen först), eller null när allt har högsta nivån
  sim.rustNasta = () => {
    let b = null, bp = Infinity;
    for (const r of w.rooms.values()) { const p = sim.rustPris(r); if (p == null) continue; const v = p - (r.type === 'class' ? 1 : 0); if (v < bp) { bp = v; b = r; } }
    return b;
  };

  // ---------- bygga ----------
  sim.afterBuild = () => {
    const live = new Set(S.students.map((s) => 's' + s.id));
    for (const a of [...sim.agents.values()]) {
      if (a.kind === 's' && !live.has(a.id)) { releaseSpot(a); sim.agents.delete(a.id); continue; }
      // platsen kan ha rivits
      if (a.spot && ![...w.objs.values()].some((o) => o.spots.includes(a.spot))) { a.spot = null; a.goal = null; }
      a.think = 0; if (a.path) { a.path = null; a.goal = null; }
    }
    assignStaff();
  };
  sim.serialize = () => { S.world = serializeWorld(w); return S; };

  // ---------- start ----------
  // mitt på dagen: alla närvarande står på sina platser direkt
  sim.resume = () => {
    lastPeriod = null;
    if (S.phase === 'night') { startDay(); return; }
    const per = periodAt(S.min);
    if (per.kind === 'home') return;
    for (const p of S.staff) spawnStaff(p, false);
    for (const st of S.students) if (!st.absent) spawnStudent(st, false);
    spawnPets();
  };
  // ---------- skoldjuren (Kunskapsön, 1.4): finns i alla skolor när de är upplåsta ----------
  sim.petIds = () => (hooks.pets?.() || []).filter((id) => PETS[id]);
  function spawnPets() {
    for (const id of sim.petIds()) {
      if (sim.agents.has('d' + id)) continue;
      const [x, y] = randomCorridor(w);
      const a = mkAgent('d' + id, 'd', { pet: id, sprite: PETS[id].sprite, id: 9000 + id.length }, x, y);
      a.speed = PETS[id].speed; a.think = rnd() * 4;
    }
  }
  sim.spawnPets = spawnPets;
  function decidePet(a, per) {
    const outOk = per.kind === 'break' || per.kind === 'lunch' || per.kind === 'arrive';
    if (outOk && rnd() < 0.45) { const t = yardTile(); if (t && goTo(a, t[0], t[1], 'pet')) return; }
    const beds = allSpots('petbed').filter((q) => !q.taken);
    if (beds.length && rnd() < 0.2 && goSpot(a, beds, 'pet')) return;
    let t = null;
    for (let k = 0; k < 6 && !t; k++) { const c = randomCorridor(w); if (Math.abs(c[0] - a.x) + Math.abs(c[1] - a.y) < 14) t = c; }
    t ||= randomCorridor(w);
    releaseSpot(a);
    goTo(a, t[0], t[1], 'pet');
  }
  // eleverna i närheten klappar djuret: +trivsel och ett hjärta
  function petted(a) {
    let n = 0;
    for (const b of sim.agents.values()) {
      if (b.kind !== 's' || b.path || n >= 2) continue;
      if (Math.abs(b.x - a.x) + Math.abs(b.y - a.y) > 2.5) continue;
      b.ref.happy = clamp(b.ref.happy + 3, 0, 100); n++;
      float(b.x, b.y - 1.2, '♥', '#f29bb5');
    }
    if (n) S.stats.petted = (S.stats.petted || 0) + n;
  }
  sim.startDay = startDay;
  sim.dropLitter = dropLitter;
  sim.releaseSpot = releaseSpot;
  sim.life = makeLife(sim);
  sim.events = makeEvents(sim);
  sim.goTo = goTo;
  sim.street = makeStreet(sim);
  sim.randomFloor = () => randomCorridor(w);
  sim.periodNow = () => periodAt(S.min);
  return sim;
}
