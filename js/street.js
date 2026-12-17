// Gatan nedanför skolgården: trottoar, väg, skolbussen, cyklarna och busshållplatsen (Fables bilder i assets/street,
// tools/pix/c/street.py). Var elev åker buss, cyklar eller går, och det bestäms av elevens id (inget sparas).
// Morgonbussen kör in, stannar vid hållplatsen, skakar på tomgång, puffar avgaser, och barnen syns i fönstren
// tills de kliver av. På eftermiddagen väntar bussbarnen vid hållplatsen och bussen hämtar dem.
// Cyklisterna cyklar längs trottoaren till cykelstället vid gången och går sista biten.
import { T } from './world.js';
import { streetImg, floorImg } from './assets.js';
import { DAY_START, DAY_END } from './data.js';

const BUS = { w: 96, h: 40, windows: [[5, 9, 10, 10], [17, 9, 10, 10], [29, 9, 10, 10], [41, 9, 10, 10], [53, 9, 10, 10]], door: [65, 9, 10, 22], exhaust: [1, 33] };
const HAIR = ['#3b2a20', '#e8c46a', '#8a4b2a', '#2b1d2e', '#c46a3a', '#f0d890', '#5a3a28'];
const SKIN = ['#f6c9a3', '#e0a878', '#c4885c', '#8a5a3c'];
const hash = (n) => ((n + 7) * 2654435761) >>> 0;
// universitetet har ingen skolbuss: de som annars åkt buss går
export const rideOf = (st, noBus = false) => { const h = hash(st.id) % 100; return h < 45 ? (noBus ? 'walk' : 'bus') : h < 65 ? 'bike' : 'walk'; };
export const bikeOf = (st) => (hash(st.id) >> 8) % 2 ? 'red' : 'blue';
const look = (st) => { const h = hash(st.id * 13); return { hair: HAIR[h % HAIR.length], skin: SKIN[(h >> 4) % SKIN.length] }; };

export function makeStreet(sim) {
  const w = sim.w, S = sim.S;
  const ride = (st) => rideOf(st, !!sim.stage?.noBus);
  const Y = w.street;                        // trottoaren
  const stopX = w.ex + 7;                    // hållplatsen: så långt till höger att bussen står bredvid övergångsstället, inte på det (apprapporten 17 dec, a22)
  const rackX = w.ex - 6;                    // cykelstället står på gräset bakom trottoaren
  const doorMid = BUS.door[0] + BUS.door[2] / 2;
  const stopPx = stopX * T + 8 - doorMid;    // bussens vänsterkant när dörren står vid hållplatsen
  const busY = (Y + 4) * T - 1 - BUS.h;      // bussens överkant (hjulen på nedre körfältet)
  const B = { phase: 'gone', trip: '', x: -BUS.w - 30, v: 0, t: 0, next: 0, load: [], aboard: [], done: { am: -1, pm: -1 }, honked: false };
  const puffs = [];
  let puffT = 0;
  const E = { B, Y, stopX, rackX };

  const kids = () => [...sim.agents.values()].filter((a) => a.kind === 's');
  // bussbarn som är kvar i skolan och ännu inte sitter på bussen
  const riders = () => kids().filter((a) => ride(a.ref) === 'bus' && a.ref.missed !== S.day);
  const atStop = () => kids().filter((a) => a.goal === 'busstop' && !a.path);
  // från vänster eller höger längs trottoaren, högst 16 rutor från gången (de stora skolorna har bred tomt)
  const edge = () => [Math.max(0, Math.min(w.W - 1, w.ex + (Math.random() < 0.5 ? -16 : 16))), Y];

  function start(trip) {
    B.trip = trip; B.phase = 'in'; B.x = -BUS.w - 10; B.v = 70; B.next = 0.4; B.honked = false; B.aboard = [];
    if (trip === 'am') {
      B.load = S.students.filter((st) => !st.absent && ride(st) === 'bus' && !sim.agents.has('s' + st.id));
      if (!B.load.length) { B.phase = 'gone'; B.done.am = S.day; }
      else sim.hooks.onBus?.('in', stopX, Y);   // första bussen visas för spelaren (js/game.js)
    }
  }
  // en elev kliver av bussen
  function unload(st) {
    const tx = Math.round((B.x + doorMid - 8) / T);
    const a = sim.spawnAt(st, Math.max(0, Math.min(w.W - 1, tx)), Y);
    st.bus = S.day;
    if (!a) return;
    a.hop = 0; a.hopT = 0.45;
    if (Math.random() < 0.3) sim.life.say(a, ['Hej!', 'God morgon!', 'Först!', 'Skola!', 'Gäsp…'][Math.floor(Math.random() * 5)]);
  }
  function board(a) {
    if (Math.random() < 0.25) sim.life.say(a, ['Hej då!', 'Vi ses i morgon!', 'Hem!'][Math.floor(Math.random() * 3)], { force: true });
    sim.releaseSpot(a); sim.agents.delete(a.id);
    B.aboard.push(a.ref);
  }

  E.update = (dt, dm) => {
    // avgaserna lever i realtid
    for (const p of puffs) { p.t += dt; p.x -= 9 * dt; p.y -= 5 * dt; }
    while (puffs.length && puffs[0].t > 0.9) puffs.shift();
    if (B.phase !== 'gone' && (puffT -= dt) <= 0) { puffT = B.phase === 'stop' ? 0.28 : 0.12; puffs.push({ x: B.x + BUS.exhaust[0] - 4, y: busY + BUS.exhaust[1] - 4, t: 0 }); }
    B.t += dt;
    if (S.phase !== 'day') { if (B.phase !== 'gone') B.phase = 'gone'; return; }
    if (B.phase === 'gone') {
      if (B.done.am !== S.day && S.min >= DAY_START && S.min < DAY_START + 22) start('am');
      else if (B.done.pm !== S.day && S.min >= DAY_END + 3 && S.min < DAY_END + 40 && riders().length) start('pm');
      return;
    }
    if (B.phase === 'in') {
      const d = stopPx - B.x;
      B.x += Math.min(d, Math.max(6, Math.min(70, d * 0.9)) * dm);   // bromsar in mot hållplatsen (px per spelminut)
      if (!B.honked && d < 60) { B.honked = true; sim.sfx?.('honk'); }
      if (d < 0.5) { B.x = stopPx; B.phase = 'stop'; B.next = 0.6; B.wait = 0; if (B.trip === 'am') sim.hooks.onBus?.('stop', stopX, Y); }
      return;
    }
    if (B.phase === 'stop') {
      B.wait += dm; B.next -= dm;
      if (B.trip === 'am') {
        if (B.next <= 0 && B.load.length) { unload(B.load.shift()); B.next = 0.55; }
        if (!B.load.length && B.next < -1) depart();
      } else {
        const q = atStop();
        if (B.next <= 0 && q.length) { board(q.sort((a, b) => Math.abs(a.x - stopX) - Math.abs(b.x - stopX))[0]); B.next = 0.5; }
        const left = riders().filter((a) => a.goal !== 'busstop' || a.path);
        if ((!q.length && !left.length && B.next < -1) || S.min > DAY_END + 45) {
          // den som inte hann fram får gå hem
          for (const a of riders()) { a.ref.missed = S.day; if (a.goal === 'busstop') { a.wait = 0; a.goal = null; } }
          depart();
        }
      }
      return;
    }
    if (B.phase === 'out') {
      B.v = Math.min(90, B.v + 40 * dm);
      B.x += B.v * dm;
      if (B.x > w.W * T + 30) { B.phase = 'gone'; B.aboard = []; }
    }
  };
  function depart() { B.phase = 'out'; B.v = 4; B.done[B.trip] = S.day; sim.sfx?.('honk'); }

  // ----- för simuleringen -----
  // bussbarnen kommer med bussen (om den inte redan har gått)
  E.hold = (st) => ride(st) === 'bus' && st.bus !== S.day && S.min < DAY_START + 26;
  // var en elev dyker upp när den kommer gående eller cyklande
  E.spawn = (st) => (ride(st) === 'bus' ? [stopX, Y] : edge());
  E.startOf = (a) => {
    if (a.kind !== 's') return;
    if (ride(a.ref) === 'bike') { a.bike = bikeOf(a.ref); sim.goTo(a, rackX + 1 + Math.floor(Math.random() * 2), Y, 'park'); }
  };
  // hemfärden: buss, cykel eller till fots. → true om eleven fick ett mål här
  E.goHome = (a) => {
    const r = ride(a.ref);
    if (r === 'bus' && a.ref.missed !== S.day && S.min < DAY_END + 38) {
      const n = atStop().length + kids().filter((b) => b.goal === 'busstop' && b.path).length;
      return sim.goTo(a, stopX + 1 + (n % 4), Y, 'busstop');
    }
    if (r === 'bike') return sim.goTo(a, rackX + 1 + Math.floor(Math.random() * 2), Y, 'unpark');
    return false;
  };
  E.arrive = (a) => {
    if (a.goal === 'busstop') { a.wait = 999; a.face = 'down'; return true; }
    if (a.goal === 'park') { a.bike = null; a.wait = 0.4; a.face = 'up'; return true; }
    if (a.goal === 'unpark') { a.bike = bikeOf(a.ref); const [x, y] = edge(); sim.goTo(a, x, y, 'home'); return true; }
    return false;
  };
  E.edge = edge;
  E.reset = () => { B.phase = 'gone'; puffs.length = 0; };

  // ----- ritning -----
  // cykelstället och hållplatsskylten står bakom trottoaren (ritas före figurerna)
  E.ground = (ctx) => {
    // gräs nedanför vägen (utanför kartan, syns när man scrollar ner till bussen)
    for (let y = w.H; y < w.H + 5; y++) for (let x = 0; x < w.W; x++) {
      const g = floorImg('grass', x, y);
      if (g) ctx.drawImage(g, x * T, y * T); else { ctx.fillStyle = '#6cc05a'; ctx.fillRect(x * T, y * T, T, T); }
    }
    const parked = kids().some((a) => ride(a.ref) === 'bike' && !a.bike);
    const rk = streetImg(parked ? 'bike_rack_full' : 'bike_rack');
    if (rk) ctx.drawImage(rk, rackX * T - 4, Y * T - rk.height + 4);
    const sg = streetImg('bus_stop');
    if (sg) ctx.drawImage(sg, stopX * T + 10, Y * T - sg.height + 6);
  };
  // bussen och avgaserna ritas överst (bussen står längst fram, på vägen)
  E.top = (ctx) => {
    const pf = streetImg('puff');
    for (const p of puffs) {
      const f = Math.min(2, Math.floor(p.t / 0.3));
      if (pf) ctx.drawImage(pf, f * 6, 0, 6, 6, Math.round(p.x), Math.round(p.y), 6, 6);
      else { ctx.fillStyle = 'rgba(200,200,200,' + (0.7 - p.t * 0.7) + ')'; ctx.fillRect(Math.round(p.x), Math.round(p.y), 4, 4); }
    }
    if (B.phase === 'gone') return;
    const open = B.phase === 'stop' && (B.trip === 'am' ? B.load.length > 0 || B.next > -0.6 : true);
    const im = streetImg(open ? 'school_bus_door_open' : 'school_bus');
    // skakar på tomgång, gungar lite när den kör
    const sh = B.phase === 'stop' ? Math.floor(B.t * 9) % 2 : Math.floor(B.t * 5) % 2;
    const x = Math.round(B.x), y = busY - sh;
    const inside = B.trip === 'am' ? B.load : B.aboard;
    if (im) ctx.drawImage(im, x, y);
    else { ctx.fillStyle = '#f2b632'; ctx.fillRect(x, y + 6, BUS.w, BUS.h - 12); }
    // barnen i fönstren, två per fönster (ritas på det mörka glaset)
    for (let i = 0; i < Math.min(inside.length, BUS.windows.length * 2); i++) {
      const [wx, wy] = BUS.windows[i >> 1], lk = look(inside[i]);
      const hx = x + wx + 1 + (i & 1) * 5, hy = y + wy + 3 + ((i * 3) % 2);
      ctx.fillStyle = lk.skin; ctx.fillRect(hx, hy + 2, 4, 4);
      ctx.fillStyle = '#2b1d2e'; ctx.fillRect(hx + 1, hy + 3, 1, 1); ctx.fillRect(hx + 3, hy + 3, 1, 1);
      ctx.fillStyle = lk.hair; ctx.fillRect(hx, hy, 4, 2);
    }
  };
  return E;
}
