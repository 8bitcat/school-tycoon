// Skolans karta: rutnät, rum, dörrar, möbler, var man får gå och vägen dit (BFS).
// Koordinater i rutor. Byggnaden ligger mitt på tomten med gräs runt om. Byggnadens översta rad är väggrad
// (väggframsidor), och varje rums översta rad är rummets egen väggrad. Övriga väggar är tunna kanter.
import { ROOMS, DECOR, ECON } from './data.js';

export const T = 16;

export function makeWorld(level, saved) {
  const [bw, bh] = level.size, out = level.out;
  const W = bw + out * 2, H = bh + out * 2;
  const bx = out, by = out;
  const w = {
    W, H, bx, by, bw, bh,
    ex: bx + (bw >> 1), // ingångens kolumn
    room: new Int16Array(W * H),       // rummets id, 0 = korridor/ute
    occ: new Int32Array(W * H),        // blockerande sak (objekt-id), 0 = fritt
    rooms: new Map(), objs: new Map(), nextId: 1,
    litter: new Map(),                 // ruta → skräp (0..1)
    ver: 0,                            // räknas upp vid varje ändring (vägarna räknas om)
  };
  w.ey = by + bh - 1;                  // ingångens ruta (nedersta raden inne)
  if (saved) {
    w.nextId = saved.nextId;
    for (const r of saved.rooms) addRoomRaw(w, r);
    for (const o of saved.objs) addObjRaw(w, o);
    for (const [k, v] of saved.litter || []) w.litter.set(k, v);
  } else {
    outdoorDecor(w, level);
  }
  return w;
}
export function serializeWorld(w) {
  return {
    nextId: w.nextId,
    rooms: [...w.rooms.values()].map((r) => ({ id: r.id, type: r.type, x: r.x, y: r.y, w: r.w, h: r.h, door: r.door, cost: r.cost })),
    objs: [...w.objs.values()].map((o) => ({ id: o.id, key: o.key, x: o.x, y: o.y, fw: o.fw, fh: o.fh, room: o.room, deco: o.deco, wall: o.wall, out: o.out, price: o.price })),
    litter: [...w.litter.entries()].filter(([, v]) => v > 0.05),
  };
}

// ---------- rutor ----------
export const idx = (w, x, y) => y * w.W + x;
export const inMap = (w, x, y) => x >= 0 && y >= 0 && x < w.W && y < w.H;
export const inBuilding = (w, x, y) => x >= w.bx && x < w.bx + w.bw && y >= w.by && y < w.by + w.bh;
export const isBuildingWall = (w, x, y) => y === w.by && x >= w.bx && x < w.bx + w.bw;
export const roomAt = (w, x, y) => (inMap(w, x, y) ? w.rooms.get(w.room[idx(w, x, y)]) || null : null);
// rummets väggrad (översta raden), utom dörren
export function isRoomWall(w, x, y) {
  const r = roomAt(w, x, y);
  return !!r && y === r.y && !(r.door && r.door.x === x && r.door.y === y);
}
export function isDoor(w, x, y) { const r = roomAt(w, x, y); return !!r && r.door && r.door.x === x && r.door.y === y; }

// golvtyp för ritningen
export function floorAt(w, x, y) {
  const r = roomAt(w, x, y);
  if (r) return ROOMS[r.type].floor;
  if (inBuilding(w, x, y)) return 'corridor';
  // ute: gång från ingången rakt ner, och en gård framför
  if (Math.abs(x - w.ex) <= 1 && y > w.by + w.bh - 1) return 'paving';
  if (y >= w.by + w.bh && y <= w.by + w.bh + 1 && x >= w.bx - 1 && x <= w.bx + w.bw) return 'paving';
  return 'grass';
}

// ---------- gå ----------
// kan man stå på rutan (bortsett från möbler)?
export function walkableBase(w, x, y) {
  if (!inMap(w, x, y)) return false;
  if (isBuildingWall(w, x, y) && !roomAt(w, x, y)) return false;
  if (isRoomWall(w, x, y)) return false;
  return true;
}
// får man gå från a till b (grannar)?
export function canStep(w, ax, ay, bx, by) {
  const ra = w.room[idx(w, ax, ay)], rb = w.room[idx(w, bx, by)];
  const ina = inBuilding(w, ax, ay), inb = inBuilding(w, bx, by);
  if (ina !== inb) { // bara genom ingången
    const [ix, iy, ox, oy] = ina ? [ax, ay, bx, by] : [bx, by, ax, ay];
    return ix === w.ex && iy === w.ey && ox === w.ex && oy === w.ey + 1;
  }
  if (ra !== rb) { // bara genom dörren
    const check = (rid, x, y, x2, y2) => { const r = w.rooms.get(rid); return r && r.door && r.door.x === x && r.door.y === y && r.door.ox === x2 && r.door.oy === y2; };
    return check(ra, ax, ay, bx, by) || check(rb, bx, by, ax, ay);
  }
  if (ina === false) return true;
  // samma rum eller korridor: väggens kant mellan byggnadens nedersta rad och ute är redan täckt ovan
  return true;
}
const DIRS = [[0, -1], [1, 0], [0, 1], [-1, 0]];
// BFS från (sx,sy) till närmaste mål. goal(x,y) → true. allowBlocked: mål får vara upptagna av en möbel.
// Returnerar listan av rutor [[x,y],...] (utan start) eller null.
let prev = null, seen = null, stamp = 0, queue = null;
export function findPath(w, sx, sy, goal, maxNodes = 99999) {
  const N = w.W * w.H;
  if (!prev || prev.length < N) { prev = new Int32Array(N); seen = new Int32Array(N); queue = new Int32Array(N); }
  stamp++;
  let qh = 0, qt = 0;
  const s = idx(w, sx, sy);
  seen[s] = stamp; prev[s] = -1; queue[qt++] = s;
  while (qh < qt) {
    const c = queue[qh++], cx = c % w.W, cy = (c / w.W) | 0;
    if (c !== s && goal(cx, cy)) {
      const path = []; let k = c;
      while (k !== s) { path.push([k % w.W, (k / w.W) | 0]); k = prev[k]; }
      return path.reverse();
    }
    if (qh > maxNodes) break;
    for (const [dx, dy] of DIRS) {
      const nx = cx + dx, ny = cy + dy;
      if (!inMap(w, nx, ny)) continue;
      const n = idx(w, nx, ny);
      if (seen[n] === stamp) continue;
      if (!walkableBase(w, nx, ny)) continue;
      if (!canStep(w, cx, cy, nx, ny)) continue;
      const blocked = w.occ[n] !== 0;
      if (blocked && !goal(nx, ny)) continue;
      seen[n] = stamp; prev[n] = c;
      if (blocked) { // målet: stanna här, gå inte vidare genom möbeln
        const path = []; let k = n;
        while (k !== s) { path.push([k % w.W, (k / w.W) | 0]); k = prev[k]; }
        return path.reverse();
      }
      queue[qt++] = n;
    }
  }
  if (goal(sx, sy)) return [];
  return null;
}
export const pathTo = (w, sx, sy, tx, ty) => (sx === tx && sy === ty ? [] : findPath(w, sx, sy, (x, y) => x === tx && y === ty));

// alla rutor som går att nå från ingången (utan att gå genom möbler)
export function reachable(w) {
  const N = w.W * w.H, r = new Uint8Array(N), q = [];
  const s = idx(w, w.ex, w.ey);
  r[s] = 1; q.push(s);
  while (q.length) {
    const c = q.pop(), cx = c % w.W, cy = (c / w.W) | 0;
    for (const [dx, dy] of DIRS) {
      const nx = cx + dx, ny = cy + dy;
      if (!inBuilding(w, nx, ny)) continue;
      const n = idx(w, nx, ny);
      if (r[n] || !walkableBase(w, nx, ny) || !canStep(w, cx, cy, nx, ny) || w.occ[n]) continue;
      r[n] = 1; q.push(n);
    }
  }
  return r;
}
// når man alla rum och alla sakers platser (spots) från ingången?
export function allConnected(w) {
  const r = reachable(w);
  const ok = (x, y) => {
    if (r[idx(w, x, y)]) return true;
    for (const [dx, dy] of DIRS) { const nx = x + dx, ny = y + dy; if (inMap(w, nx, ny) && r[idx(w, nx, ny)] && canStep(w, nx, ny, x, y) && walkableBase(w, x, y)) return true; }
    return false;
  };
  for (const rm of w.rooms.values()) if (!rm.door || !r[idx(w, rm.door.ox, rm.door.oy)]) return false;
  for (const o of w.objs.values()) for (const sp of o.spots || []) if (!ok(sp.x, sp.y)) return false;
  return true;
}

// ---------- rum ----------
function addRoomRaw(w, r) {
  const room = { ...r, items: [] };
  w.rooms.set(r.id, room);
  for (let y = r.y; y < r.y + r.h; y++) for (let x = r.x; x < r.x + r.w; x++) w.room[idx(w, x, y)] = r.id;
  w.ver++;
  return room;
}
function removeRoomRaw(w, room) {
  for (let y = room.y; y < room.y + room.h; y++) for (let x = room.x; x < room.x + room.w; x++) if (w.room[idx(w, x, y)] === room.id) w.room[idx(w, x, y)] = 0;
  w.rooms.delete(room.id);
  w.ver++;
}

// Får ett rum ligga här? → { ok, why, door, cost }
export function canPlaceRoom(w, type, x, y, rw, rh) {
  const def = ROOMS[type];
  if (rw < def.min[0] || rh < def.min[1]) return { ok: false, why: 'För litet' };
  if (rw > def.max[0] || rh > def.max[1]) return { ok: false, why: 'För stort' };
  if (x < w.bx || y < w.by || x + rw > w.bx + w.bw || y + rh > w.by + w.bh) return { ok: false, why: 'Utanför skolan' };
  for (let yy = y; yy < y + rh; yy++) for (let xx = x; xx < x + rw; xx++) {
    const i = idx(w, xx, yy);
    if (w.room[i]) return { ok: false, why: 'Krockar med ett rum' };
    if (w.occ[i]) return { ok: false, why: 'Något står i vägen' };
    if (xx === w.ex && (yy === w.ey || yy === w.ey - 1)) return { ok: false, why: 'Ingången måste vara fri' };
  }
  // väggföremål i korridorens väggrad som skulle hamna inne i rummet
  for (const o of w.objs.values()) if (o.wall && !o.room && o.y >= y && o.y < y + rh && o.x + o.fw > x && o.x < x + rw) return { ok: false, why: 'Något står i vägen' };
  if (def.unique && [...w.rooms.values()].some((r) => r.type === type)) return { ok: false, why: 'Finns redan' };
  // prova att lägga rummet och hitta en dörr
  const id = -1;
  const probe = { id, type, x, y, w: rw, h: rh, door: null };
  w.rooms.set(id, probe);
  for (let yy = y; yy < y + rh; yy++) for (let xx = x; xx < x + rw; xx++) w.room[idx(w, xx, yy)] = id;
  let door = null;
  for (const d of doorCandidates(w, probe)) {
    probe.door = d;
    if (allConnected(w)) { door = d; break; }
  }
  for (let yy = y; yy < y + rh; yy++) for (let xx = x; xx < x + rw; xx++) w.room[idx(w, xx, yy)] = 0;
  w.rooms.delete(id);
  if (!door) return { ok: false, why: 'Behöver en dörr mot korridoren' };
  const cost = def.base + rw * rh * ECON.tilePrice;
  return { ok: true, door, cost };
}
// dörrkandidater: helst söderut mot ingången, sedan sidorna, sist norrut
function doorCandidates(w, r) {
  const c = [];
  const push = (x, y, ox, oy, pref) => {
    if (!inBuilding(w, ox, oy) || w.room[idx(w, ox, oy)] !== 0 || isBuildingWall(w, ox, oy) || w.occ[idx(w, ox, oy)]) return;
    c.push({ x, y, ox, oy, pref: pref + Math.abs(x - w.ex) * 0.1 + Math.abs(oy - w.ey) * 0.05 });
  };
  const mid = r.x + (r.w >> 1);
  for (let x = r.x; x < r.x + r.w; x++) push(x, r.y + r.h - 1, x, r.y + r.h, Math.abs(x - mid) * 0.3);
  for (let y = r.y + 1; y < r.y + r.h; y++) { push(r.x, y, r.x - 1, y, 3 + (r.y + r.h - 1 - y) * 0.2); push(r.x + r.w - 1, y, r.x + r.w, y, 3 + (r.y + r.h - 1 - y) * 0.2); }
  for (let x = r.x + 1; x < r.x + r.w - 1; x++) push(x, r.y, x, r.y - 1, 8);
  return c.sort((a, b) => a.pref - b.pref).map(({ x, y, ox, oy }) => ({ x, y, ox, oy }));
}
export function buildRoom(w, type, x, y, rw, rh) {
  const chk = canPlaceRoom(w, type, x, y, rw, rh);
  if (!chk.ok) return null;
  const room = addRoomRaw(w, { id: w.nextId++, type, x, y, w: rw, h: rh, door: chk.door, cost: chk.cost });
  furnish(w, room);
  return room;
}
export function demolishRoom(w, room) {
  for (const o of [...w.objs.values()]) if (o.room === room.id) removeObjRaw(w, o);
  removeRoomRaw(w, room);
  return Math.round(room.cost * ECON.refund);
}
export const roomsOf = (w, type) => [...w.rooms.values()].filter((r) => r.type === type);

// ---------- saker ----------
// o: { key, x, y, fw, fh, room, deco, wall, out } — x,y = övre vänstra rutan i fotavtrycket
function addObjRaw(w, o) {
  const obj = { ...o, id: o.id || w.nextId++ };
  obj.spots = spotsFor(w, obj);
  w.objs.set(obj.id, obj);
  if (!obj.wall) for (let y = obj.y; y < obj.y + obj.fh; y++) for (let x = obj.x; x < obj.x + obj.fw; x++) w.occ[idx(w, x, y)] = obj.id;
  const r = w.rooms.get(obj.room); if (r) r.items.push(obj.id);
  w.ver++;
  return obj;
}
function removeObjRaw(w, o) {
  if (!o.wall) for (let y = o.y; y < o.y + o.fh; y++) for (let x = o.x; x < o.x + o.fw; x++) if (w.occ[idx(w, x, y)] === o.id) w.occ[idx(w, x, y)] = 0;
  w.objs.delete(o.id);
  const r = w.rooms.get(o.room); if (r) r.items = r.items.filter((i) => i !== o.id);
  w.ver++;
}
export function removeObj(w, o) { removeObjRaw(w, o); }

// Platserna där någon står/sitter vid en sak: { x, y, pose: 'sit'|'stand'|'lie', face: 'up'|'down'|'left'|'right', use }
// use: 'student' (elevbänk), 'teach', 'treat' (personal), 'patient', 'rest', 'eat', 'read', 'toilet', 'research', 'vend', 'drink'
function spotsFor(w, o) {
  const s = [];
  const add = (x, y, pose, face, use) => s.push({ x, y, pose, face, use, taken: 0 });
  switch (o.key) {
    case 'desk_student': add(o.x, o.y, 'sit', 'up', 'student'); break;
    case 'teacher_desk': add(o.x + 2, o.y, 'stand', 'down', 'teach'); add(o.x - 1, o.y, 'stand', 'down', 'teach'); break;
    case 'nurse_bed': add(o.x, o.y + 1, 'lie', 'down', 'patient'); add(o.x + 1, o.y + 1, 'stand', 'left', 'treat'); add(o.x + 1, o.y, 'stand', 'left', 'treat'); break;
    case 'principal_desk': add(o.x, o.y - 1, 'stand', 'down', 'treat'); add(o.x + 1, o.y - 1, 'stand', 'down', 'treat'); add(o.x, o.y + 1, 'stand', 'up', 'patient'); add(o.x + 1, o.y + 1, 'stand', 'up', 'patient'); break;
    case 'couch': add(o.x, o.y, 'lie', 'down', 'patient'); add(o.x + 1, o.y, 'sit', 'down', 'patient'); break;
    case 'armchair': add(o.x, o.y, 'sit', 'left', 'treat'); break;
    case 'round_table': add(o.x, o.y, 'sit', 'right', 'treat'); add(o.x + 1, o.y, 'sit', 'left', 'patient'); break;
    case 'lab_bench': add(o.x, o.y + 1, 'stand', 'up', 'research'); add(o.x + 1, o.y + 1, 'stand', 'up', 'research'); break;
    case 'computer_desk': add(o.x, o.y, 'sit', 'up', 'research'); break;
    case 'sofa_staff': add(o.x, o.y, 'sit', 'down', 'rest'); add(o.x + 1, o.y, 'sit', 'down', 'rest'); break;
    case 'staff_table': add(o.x, o.y, 'sit', 'right', 'rest'); add(o.x + 1, o.y, 'sit', 'left', 'rest'); break;
    case 'coffee_machine': add(o.x, o.y + 1, 'stand', 'up', 'rest'); break;
    case 'toilet_stall': add(o.x, o.y, 'stand', 'up', 'toilet'); break;
    case 'cafe_table': add(o.x, o.y, 'sit', 'up', 'eat'); add(o.x + 1, o.y, 'sit', 'up', 'eat'); break;
    case 'food_counter': add(o.x, o.y + 1, 'stand', 'up', 'food'); add(o.x + 1, o.y + 1, 'stand', 'up', 'food'); break;
    case 'reading_table': add(o.x, o.y, 'sit', 'up', 'read'); add(o.x + 1, o.y, 'sit', 'up', 'read'); break;
    case 'bookshelf_tall': if (o.room) add(o.x, o.y + 1, 'stand', 'up', 'read'); break;
    case 'bench': add(o.x, o.y, 'sit', 'down', 'sitbench'); add(o.x + 1, o.y, 'sit', 'down', 'sitbench'); break;
    case 'vending': add(o.x, o.y + 1, 'stand', 'up', 'vend'); break;
    case 'water_fountain': add(o.x, o.y + 1, 'stand', 'up', 'drink'); break;
    case 'beanbag': add(o.x, o.y, 'sit', 'down', o.room ? 'patient2' : 'sitbench'); break;
    default: break;
  }
  // platser utanför kartan eller på väggrader tas bort
  return s.filter((p) => inMap(w, p.x, p.y) && walkableBase(w, p.x, p.y));
}

// Försöker ställa en sak; behåller den bara om allt fortfarande går att nå. → objektet eller null
export function tryPlace(w, o, { check = true } = {}) {
  if (!o.wall) {
    for (let y = o.y; y < o.y + o.fh; y++) for (let x = o.x; x < o.x + o.fw; x++) {
      if (!inMap(w, x, y) || !walkableBase(w, x, y) || w.occ[idx(w, x, y)]) return null;
      if (w.room[idx(w, x, y)] !== (o.room || 0)) return null;
      if (isDoor(w, x, y)) return null;
      if (inBuilding(w, x, y) && x === w.ex && y >= w.ey - 1) return null;
      for (const r of w.rooms.values()) if (r.door && r.door.ox === x && r.door.oy === y) return null;   // framför en dörr
    }
  } else {
    for (let x = o.x; x < o.x + o.fw; x++) {
      const okWall = isRoomWall(w, x, o.y) ? w.room[idx(w, x, o.y)] === (o.room || 0) : (isBuildingWall(w, x, o.y) && !o.room);
      if (!okWall) return null;
      for (const p of w.objs.values()) if (p.wall && p.y === o.y && x >= p.x && x < p.x + p.fw) return null;
    }
  }
  const obj = addObjRaw(w, o);
  if (check && !obj.wall && !allConnected(w)) { removeObjRaw(w, obj); w.nextId--; return null; }
  return obj;
}

// ---------- automatisk inredning ----------
function furnish(w, r) {
  const x0 = r.x, x1 = r.x + r.w - 1, y0 = r.y + 1, y1 = r.y + r.h - 1;   // inne (utan väggraden)
  const cx = r.x + ((r.w - 1) >> 1);
  const put = (key, x, y, fw = 1, fh = 1, extra = {}) => tryPlace(w, { key, x, y, fw, fh, room: r.id, ...extra });
  const wallPut = (key, x, fw = 1) => tryPlace(w, { key, x, y: r.y, fw, fh: 0, room: r.id, wall: true });
  const tiles = []; for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) tiles.push([x, y]);
  const fill = (key, list, fw = 1, fh = 1, max = 99) => { let n = 0; for (const [x, y] of list) { if (n >= max) break; if (put(key, x, y, fw, fh)) n++; } return n; };
  const corners = [[x1, y0], [x0, y0], [x1, y1], [x0, y1]];
  const windows = () => { for (let x = x0; x <= x1; x++) if ((x - x0) % 3 === 1) wallPut('wall_window', x); };
  switch (r.type) {
    case 'class': {
      wallPut('blackboard', cx, 2) || wallPut('blackboard', cx - 1, 2);
      put('teacher_desk', cx, y0, 2, 1) || put('teacher_desk', cx - 1, y0, 2, 1) || fill('teacher_desk', tiles, 2, 1, 1);
      const desks = []; for (let y = y0 + 2; y <= y1; y++) for (let x = x0; x <= x1; x++) desks.push([x, y]);
      fill('desk_student', desks);
      put('plant', x1, y0) || put('plant', x0, y0);
      put('shelf_low', x0, y0);
      windows();
      break;
    }
    case 'nurse':
      put('nurse_bed', x0, y0, 1, 2) || fill('nurse_bed', tiles, 1, 2, 1);
      if (r.w >= 5 && r.h >= 5) put('nurse_bed', x0, y0 + 3, 1, 2);
      put('med_cabinet', x1, y0) || fill('med_cabinet', corners, 1, 1, 1);
      put('sink', x1, y1) || put('sink', x1 - 1, y0);
      wallPut('eye_chart', x0 + 1); windows();
      break;
    case 'principal':
      put('principal_desk', x0, y0 + 1, 2, 1) || fill('principal_desk', tiles, 2, 1, 1);
      put('trophy_case', x1, y0); put('flag_stand', x1, y1);
      wallPut('diploma', x0); windows();
      break;
    case 'psych':
      put('couch', x0, y0 + 1, 2, 1) || fill('couch', tiles, 2, 1, 1);
      put('armchair', x0 + 2, y0 + 1) || fill('armchair', tiles, 1, 1, 1);
      put('floor_lamp', x1, y0); put('plant', x0, y0);
      wallPut('painting_calm', x0 + 1); windows();
      break;
    case 'counsel':
      put('round_table', x0, y0 + 1, 2, 1) || fill('round_table', tiles, 2, 1, 1);
      put('toy_shelf', x1, y0); put('beanbag', x0, y0);
      windows();
      break;
    case 'lab': {
      const benches = []; for (let y = y0; y <= y1; y += 2) for (let x = x0; x < x1; x += 3) benches.push([x, y]);
      fill('lab_bench', benches, 2, 1, Math.max(1, Math.floor((r.w * r.h) / 10)));
      put('computer_desk', x1, y0) || fill('computer_desk', corners, 1, 1, 1);
      put('bookstack', x1, y1);
      wallPut('whiteboard', x0, 2) || wallPut('whiteboard', x0 + 1, 2); windows();
      break;
    }
    case 'staff':
      put('sofa_staff', x0, y0, 2, 1) || fill('sofa_staff', tiles, 2, 1, 1);
      put('coffee_machine', x1, y0); put('fridge', x1 - 1 > x0 + 1 ? x1 - 1 : x1, y0);
      put('staff_table', x0, y0 + 2, 2, 1) || fill('staff_table', tiles.slice(r.w), 2, 1, 1);
      windows();
      break;
    case 'toilet': {
      const n = Math.max(1, r.w - 1);
      const stalls = []; for (let x = x0; x <= x1; x++) stalls.push([x, y0]);
      fill('toilet_stall', stalls, 1, 1, n);
      put('sink', x0, y1) || put('sink', x1, y1);
      break;
    }
    case 'cafe': {
      put('food_counter', x0, y0, 2, 1) || fill('food_counter', tiles, 2, 1, 1);
      const tabs = []; for (let y = y0 + 2; y <= y1; y += 2) for (let x = x0; x < x1; x += 3) tabs.push([x, y]);
      fill('cafe_table', tabs, 2, 1);
      put('plant', x1, y0); windows();
      break;
    }
    case 'library': {
      const shelves = []; for (let x = x0; x <= x1; x++) if ((x - x0) % 3 !== 2) shelves.push([x, y0]);
      fill('bookshelf_tall', shelves, 1, 1, Math.max(2, r.w - 2));
      const tabs = []; for (let y = y0 + 2; y <= y1; y += 2) for (let x = x0; x < x1; x += 3) tabs.push([x, y]);
      fill('reading_table', tabs, 2, 1);
      put('plant', x1, y1);
      break;
    }
  }
}

// gräs, träd och skylt runt skolan (bara utseende, men träden blockerar)
function outdoorDecor(w, level) {
  const add = (key, x, y, fw, fh) => tryPlace(w, { key, x, y, fw, fh, room: 0, out: true }, { check: false });
  const sy = w.by + w.bh + 1;
  add('school_sign', w.ex + 2, sy, 2, 1);
  add('flagpole', w.ex - 3, sy, 1, 1);
  add('bike_rack', w.bx + 1, sy, 2, 1);
  add('bike_rack', w.bx + w.bw - 3, sy, 2, 1);
  let seed = level.id.length * 7;
  const rnd = () => { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; };
  for (let i = 0; i < 60; i++) {
    const x = Math.floor(rnd() * (w.W - 2)), y = Math.floor(rnd() * (w.H - 2));
    if (x >= w.bx - 2 && x < w.bx + w.bw + 1 && y >= w.by - 2 && y < w.by + w.bh + 3) continue;
    if (Math.abs(x - w.ex) <= 2) continue;
    const k = rnd();
    if (k < 0.35) add('tree', x, y, 2, 2); else if (k < 0.7) add('bush', x, y, 1, 1); else add('flowerbed', x, y, 1, 1);
  }
}

// ---------- inredning från Inred-menyn ----------
export function placeDecor(w, key, x, y) {
  const d = DECOR[key];
  const room = roomAt(w, x, y);
  const o = { key: d.obj, x, y, fw: d.w || 1, fh: d.wall ? 0 : 1, room: room ? room.id : 0, deco: key, wall: !!d.wall, price: d.price };
  return tryPlace(w, o);
}
// slumpad gångbar korridorruta (för rasterna)
export function randomCorridor(w, rnd = Math.random) {
  for (let k = 0; k < 40; k++) {
    const x = w.bx + Math.floor(rnd() * w.bw), y = w.by + 1 + Math.floor(rnd() * (w.bh - 1));
    const i = idx(w, x, y);
    if (!w.room[i] && !w.occ[i] && walkableBase(w, x, y)) return [x, y];
  }
  return [w.ex, w.ey];
}
