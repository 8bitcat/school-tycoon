// Livet i skolan: pratbubblor, småikoner (idélampor, hjärtan, ilska …), partiklar, lekarna på skolgården,
// slagsmålsmoln, rastvakten, matsalspersonalen, fåglar och fjärilar. Bara utseende och småeffekter:
// simuleringen (sim.js) bestämmer vart alla går – här bestäms vad de säger och hur de rör sig på plats.
// Allt räknas i verklig tid (sekunder), så att bubblorna går att läsa även i 3× fart.
import { T, inBuilding, roomAt } from './world.js';
import { YARD } from './data.js';
import { emoteImg, yardImg, charImg, iconImg, cellH } from './assets.js';
import { text, tw, C } from './ui.js';

const rnd = Math.random;
const pick = (a) => a[Math.floor(rnd() * a.length)];
const lerp = (a, b, k) => a + (b - a) * k;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

// ---------- repliker (svenskan är nyckeln, i18n-en.js har engelskan) ----------
export const LINES = {
  pep: ['Bra jobbat!', 'Snyggt!', 'Heja!', 'Toppen!', 'Kanon!', 'Superbra!', 'Fortsätt så!', 'Ni är bäst!', 'Wow!', 'Du klarar det!', 'Smart tänkt!', 'Jättebra!', 'Grymt!'],
  ask: ['Vem vet?', 'Någon som vet?', 'Vad blir 7×8?', 'Räck upp handen!', 'Hur stavas katt?', 'Vad blir 3+4?'],
  hand: ['Jag vet!', 'Jag!', 'Jag, jag!', 'Ooh!'],
  right: ['Rätt!', 'Precis!', 'Helt rätt!', 'Ja!'],
  praise: ['Snyggt, {0}!', 'Bra, {0}!', 'Toppen, {0}!', 'Rätt, {0}!'],
  joke: ['Knack knack!', 'Ett skämt!', 'Hö hö!'],
  laugh: ['Haha!', 'Hihi!', 'Hahaha!'],
  strict: ['Tyst nu!', 'Läxa till fredag!', 'Sitt still!', 'Fokus!'],
  groan: ['Åh nej!', 'Suck...'],
  calm: ['Lugnt och fint.', 'Ta den tid ni behöver.'],
  curious: ['Visste ni att...?', 'Spännande!', 'Vi gör ett försök!'],
  tired: ['Gääsp...', 'Kaffe...'],
  hush: ['Sch!', 'Lugn nu!', 'Fokus!', 'Snälla, lyssna!'],
  hushStrict: ['Tyst!', 'Sitt still!', 'Inget bus!'],
  unruly: ['Tråkigt!', 'Hihi!', 'Bu!', 'Psst!', 'Jag vill ha rast!', 'Nej!'],
  hitTeacher: ['Vem kastade?!', 'Hallå!'],
  hitKid: ['Hey!', 'Aj!'],
  nurse: ['Säg aaa!', 'Ett plåster!', 'Så där!', 'Snart bra!'],
  principal: ['Nu pratar vi.', 'Hmm...', 'Inget bus nu!', 'Lova det?'],
  counselor: ['Hur känns det?', 'Ni är vänner!', 'Berätta!'],
  psychologist: ['Andas lugnt...', 'Du klarar det!', 'Ett steg i taget.'],
  researcher: ['Hmm...', 'Intressant!', 'Eureka!'],
  janitor: ['Så där!', 'Rent och fint!'],
  rest: ['Kaffe!', 'Puh!', 'Fika!', 'Vilken dag!', 'Mmm!'],
  duty: ['Bra spelat!', 'Försiktigt!', 'Ingen knuffas!', 'Bra lekt!'],
  stop: ['Sluta bråka!', 'Nu räcker det!', 'Hallå där!'],
  fight: ['Hmpf!', 'Ge hit!', 'Nej, min!'],
  hello: ['Hej!', 'God morgon!'],
  bye: ['Hej då!', 'Hem!', 'Vi ses!'],
  recess: ['Rast!', 'Jaa!', 'Kom!', 'Ut och lek!'],
  lunch: ['Mat!', 'Mums!'],
  chat: ['Kolla!', 'Haha!', 'Visst!', 'Va?', 'Oj!', 'Coolt!'],
  hurry: ['Spring!', 'Oj, lektion!'],
  thanks: ['Tack!'],
  lady: ['Varsågod!', 'Smaklig måltid!'],
  goal: ['MÅL!'], cheer: ['Jaa!', 'Snyggt!'], save: ['Räddning!', 'Tagen!'],
  king: ['Kung!'], out: ['Åh nej!', 'Ut!'],
  oops: ['Oj!'], again: ['Igen!'], jumpIn: ['Hoppa in!'],
  heja: ['Heja!'], swing: ['Wiii!', 'Högre!'], castle: ['Ett slott!'], swish: ['Swish!'], almost: ['Nästan!'],
  climb: ['Wiii!', 'Titta!'], queue: ['Snart?'], candy: ['Godis!'], bell: ['RIIING!'],
  // kompisar och bråk
  meet: ['Vill du vara kompis?', 'Ska vi leka?', 'Vad heter du?', 'Får jag vara med?'],
  yes: ['Ja!', 'Gärna!', 'Okej!', 'Klart!'],
  no: ['Nej!', 'Inte nu.'],
  buddy: ['Kompis!', 'Bästis!', 'Vi är ett gäng!'],
  fchat: ['Har du sett...?', 'Vet du vad?', 'Lyssna!', 'Imorgon då?', 'Kul!', 'Psst...'],
  fwow: ['Va?!', 'Nej!', 'Seriöst?', 'Haha!'],
  five: ['High five!', 'Gimme five!', 'Yes!'],
  sing: ['La la la!', 'Dansa!'],
  sorry: ['Förlåt!', 'Förlåt för innan.'],
  okay: ['Det är lugnt!', 'Kompisar igen?'],
  argue: ['Det var min plats!', 'Du fuskade!', 'Sluta!', 'Det var jag först!', 'Ge tillbaka!'],
  pow: ['POW!', 'BONK!', 'KAPOW!', 'SMACK!', 'BAM!', 'ZONK!'],
};
// krämpornas beteende i klassrummet
const COND_FX = {
  sniffles: { say: ['Atjoo!'], puff: true }, scrape: { say: ['Aj!'], icon: 'e_sweat' }, sugar: { say: ['Wiii!'], hop: true },
  prank: { say: ['Hihi!'], plane: true }, doodle: { icon: 'e_scribble', plane: true }, feud: { say: ['Hmpf!'], icon: 'e_anger' },
  lonely: { icon: 'e_rain' }, testjitters: { icon: 'e_sweat', shake: true }, mathpanic: { say: ['1+1=?'], icon: 'e_question' },
  daydream: { icon: 'e_sparkle' }, screen: { say: ['Blink?'], icon: 'e_sparkle' }, forget: { say: ['Läxan?'], icon: 'e_question' },
  yawn: { say: ['Gääsp...'], icon: 'e_zzz' }, giggle: { say: ['Hihi!', 'Fniss!'], shake: true }, homesick: { say: ['Mjau?'], icon: 'e_rain' },
  late: { say: ['Oj, sen!'], icon: 'e_sweat' },
};
const TRAIT_W = {   // vikter för lärarens påhitt under lektionen
  base: { pep: 3, chalk: 2, ask: 2, praise: 2 },
  peppig: { pep: 3, praise: 2 }, rolig: { joke: 4 }, strang: { strict: 3, pep: -2 }, nyfiken: { ask: 3, curious: 2 },
  lugn: { chalk: 2, calm: 2 }, sovig: { tired: 2 }, noggrann: { chalk: 1, ask: 1 }, snabb: { pep: 1, ask: 1 },
};

export function makeLife(sim) {
  const w = sim.w, S = sim.S;
  const L = { t: 0, parts: [], later: [], fights: [], open: new Set(), fightCd: 20, zones: new Map(), fixed: [], bell: 0, birds: [], birdT: 12, flies: null };
  const tr = (s, ...v) => sim.T(s, ...v);
  let nBub = 0;
  const MAXB = 12;

  // ---------- bubblor och ikoner ----------
  function say(a, s, o = {}) {
    if (!a || a.hide) return;
    if (!o.force && (nBub >= MAXB || a.bub)) return;
    if (!a.bub) nBub++;
    a.bub = { s: tr(s, ...(o.v || [])), life: o.life || 2.2, max: o.life || 2.2, gold: !!o.gold };
  }
  function icon(a, name, o = {}) {
    if (!a || a.hide) return;
    a.ico = { name, life: o.life || 1.5, max: o.life || 1.5, dx: o.dx || 0, dy: o.dy || 0 };
  }
  // bubbla på en fast punkt (världspixlar), t.ex. matsalspersonalen eller skolklockan
  function sayAt(x, y, s, o = {}) { L.fixed.push({ x, y, s: tr(s), life: o.life || 2, max: o.life || 2, gold: !!o.gold }); }
  const feet = (a) => [(a.x + (a.ox || 0)) * T + 8, (a.y + (a.oy || 0)) * T + 13 - (a.hop || 0)];
  // huvudets läge (äldre elever och professorer är längre, se cellH i render.js)
  const head = (a) => [(a.x + (a.ox || 0)) * T + 8, (a.y + (a.oy || 0)) * T - 8 - (cellH(a.ref?.sprite) - 24) - (a.hop || 0)];
  function burst(x, y, kind, n = 5, o = {}) {
    for (let i = 0; i < n; i++) {
      const ang = rnd() * Math.PI * 2, sp = (o.sp || 18) * (0.5 + rnd());
      L.parts.push({ kind, x, y, vx: Math.cos(ang) * sp, vy: Math.sin(ang) * sp * 0.6 - (o.up || 10), g: o.g ?? 30, life: o.life || 0.9, max: o.life || 0.9, color: o.color || pick(o.colors || ['#ffe272']), img: o.img });
    }
  }
  function floatIcon(x, y, img, o = {}) { L.parts.push({ kind: 'img', img, x, y, vx: (rnd() - 0.5) * 6, vy: -(o.up || 12), g: 0, life: o.life || 1.2, max: o.life || 1.2 }); }
  const later = (s, f) => L.later.push({ t: s, f });
  function faceTo(a, b) {
    const dx = b.x - a.x, dy = b.y - a.y;
    a.faceT = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 'right' : 'left') : (dy > 0 ? 'down' : 'up');
    a.faceTT = 1.6;
  }
  function plane(from, to, onHit) {
    const [x0, y0] = head(from), [x1, y1] = head(to);
    L.parts.push({ kind: 'plane', x0, y0: y0 + 4, x1, y1: y1 + 4, x: x0, y: y0, k: 0, dur: 0.9 + Math.hypot(x1 - x0, y1 - y0) / 160, life: 9, max: 9, onHit });
  }

  // ---------- hjälp ----------
  const staffOf = (roomId) => S.staff.find((p) => p.room === roomId);
  const agentOf = (p) => p && sim.agents.get((p.cls !== undefined ? 's' : 'p') + p.id);

  // ---------- läraren under lektionen ----------
  function teacherAct(a, kids, room) {
    const p = a.ref, wts = { ...TRAIT_W.base };
    for (const [k, v] of Object.entries(TRAIT_W[p.trait] || {})) wts[k] = (wts[k] || 0) + v;
    if (p.energy < 0.3) wts.tired = (wts.tired || 0) + 4;
    if (!kids.length) { wts.ask = 0; wts.praise = 0; wts.joke = 0; }
    const tot = Object.values(wts).reduce((s, v) => s + Math.max(0, v), 0);
    let r = rnd() * tot, act = 'pep';
    for (const [k, v] of Object.entries(wts)) { r -= Math.max(0, v); if (r <= 0) { act = k; break; } }
    a.faceT = 'down'; a.faceTT = 0.1;
    switch (act) {
      case 'pep': say(a, pick(LINES.pep)); if (p.trait === 'peppig' || rnd() < 0.3) icon(a, pick(['e_heart', 'e_sparkle', 'e_thumb']), { dx: 9 }); break;
      case 'chalk': {
        a.faceT = 'up'; a.faceTT = 1.5;
        const bb = room.items.map((id) => w.objs.get(id)).find((o) => o && (o.key === 'blackboard' || o.key === 'lecture_board'));
        const [hx, hy] = bb ? [bb.x * T + 8 + rnd() * 16, bb.y * T + 7] : head(a);
        for (let i = 0; i < 4; i++) later(i * 0.3, () => burst(hx + (rnd() - 0.5) * 8, hy + rnd() * 4, 'dot', 3, { colors: ['#fbf3e4', '#ffffff', '#ffe272'], sp: 6, up: 0, g: 18, life: 0.7 }));
        break;
      }
      case 'ask': {
        say(a, pick(LINES.ask));
        const kid = pick(kids);
        later(0.9, () => { if (kid.goal === 'desk') { icon(kid, 'e_hand', { life: 1.8, dx: 6, dy: 3 }); say(kid, pick(LINES.hand), { life: 1.4 }); faceTo(a, kid); } });
        later(2.4, () => { if (kid.goal === 'desk') { icon(kid, 'e_idea', { life: 1.6 }); say(a, pick(LINES.right), { force: true }); burst(...head(kid), 'dot', 6, { colors: ['#ffe272', '#ffffff'], sp: 22, life: 0.7 }); } });
        break;
      }
      case 'praise': { const kid = pick(kids); faceTo(a, kid); say(a, pick(LINES.praise), { v: [kid.ref.name] }); later(0.6, () => { icon(kid, pick(['e_sparkle', 'e_heart', 'e_thumb'])); }); break; }
      case 'joke': say(a, pick(LINES.joke)); for (const kid of kids.slice().sort(() => rnd() - 0.5).slice(0, 3)) later(0.9 + rnd() * 0.8, () => { say(kid, pick(LINES.laugh), { life: 1.4 }); kid.hopT = 0.4; }); break;
      case 'strict': say(a, pick(LINES.strict)); if (kids.length && rnd() < 0.6) later(0.8, () => say(pick(kids), pick(LINES.groan), { life: 1.4 })); break;
      case 'calm': say(a, pick(LINES.calm)); icon(a, 'e_note', { dx: 9 }); break;
      case 'curious': say(a, pick(LINES.curious)); icon(a, 'e_idea', { dx: 9 }); break;
      case 'tired': say(a, pick(LINES.tired)); icon(a, 'e_zzz', { dx: 9 }); break;
      default: break;
    }
  }
  // läraren reagerar på bus
  function hush(roomId, kid) {
    const t = staffOf(roomId), ta = t && sim.agents.get('p' + t.id);
    if (!ta || ta.path) return;
    const strict = t.trait === 'strang';
    if (!strict && rnd() < 0.35) return;
    later(0.5, () => { faceTo(ta, kid); say(ta, pick(strict ? LINES.hushStrict : LINES.hush), { force: true }); icon(ta, 'e_exclaim', { dx: 9 }); });
  }
  function unrulyAct(a, kids) {
    const st = a.ref, k = rnd();
    if (k < 0.3 && kids.length > 1) {
      const t = staffOf(st.cls), ta = t && sim.agents.get('p' + t.id);
      const target = rnd() < 0.3 && ta ? ta : pick(kids.filter((b) => b !== a));
      if (!target) return;
      plane(a, target, () => {
        if (target === ta) { say(ta, pick(LINES.hitTeacher), { force: true }); icon(ta, 'e_anger', { dx: 9 }); }
        else { say(target, pick(LINES.hitKid)); icon(target, 'e_anger'); }
      });
      say(a, 'Hihi!', { life: 1.2 });
    } else if (k < 0.55) { say(a, pick(LINES.unruly)); a.shakeT = 0.8; }
    else if (k < 0.75) { icon(a, pick(['e_anger', 'e_scribble'])); a.hopT = 0.5; }
    else { a.faceT = 'down'; a.faceTT = 1.6; say(a, 'Psst!', { life: 1.3 }); }
    hush(st.cls, a);
  }
  function condAct(a) {
    const C0 = COND_FX[a.ref.cond.id]; if (!C0) return;
    if (C0.say && rnd() < 0.6) say(a, pick(C0.say), { life: 1.6 });
    if (C0.icon) icon(a, C0.icon, { dx: a.bub ? 10 : 0 });
    if (C0.puff) burst(head(a)[0] + 4, head(a)[1] + 10, 'dot', 5, { colors: ['#ffffff', '#ebdfcd'], sp: 14, up: 2, g: 4, life: 0.6 });
    if (C0.hop) a.hopT = 1.2;
    if (C0.shake) a.shakeT = 1.2;
  }

  // ---------- lekarna ----------
  const zoneList = () => [...w.objs.values()].filter((o) => o.yard && YARD[o.yard]);
  const slotPx = (o, i) => { const s = YARD[o.yard].slots[i]; return [(o.x + s[0]) * T + 8, (o.y + s[1]) * T + 13]; };
  function players(o) {
    return o.spots.map((sp) => { const a = sp.taken && sim.agents.get(sp.taken); return a && a.goal === 'play' && !a.path && a.spot === sp ? a : null; });
  }
  function zstate(o) { let s = L.zones.get(o.id); if (!s) { s = { t: rnd() * 10, pos: {}, n: 0 }; L.zones.set(o.id, s); } return s; }
  // placera spelaren i (px, py) och animera springet
  function put(s, a, i, px, py, base, dt, speed = 6) {
    const p = s.pos[a.id] || (s.pos[a.id] = { x: base[0], y: base[1] });
    const k = Math.min(1, dt * speed), nx = lerp(p.x, px, k), ny = lerp(p.y, py, k);
    const mv = Math.hypot(nx - p.x, ny - p.y);
    p.x = nx; p.y = ny;
    a.ox = (p.x - base[0]) / T; a.oy = (p.y - base[1]) / T;
    if (mv > dt * 4) { a.amove = true; a.walk = (a.walk || 0) + dt * 5; if (Math.abs(px - p.x) > 1) a.faceT = px > p.x ? 'right' : 'left', a.faceTT = 0.2; }
    return p;
  }
  const ZONE = {
    football(o, s, pl, dt) {
      const W0 = o.x * T, H0 = o.y * T, Wd = o.fw * T, Hd = o.fh * T;
      const ps = pl.map((a, i) => (a ? i : -1)).filter((i) => i >= 0);
      const b = s.ball || (s.ball = { x: W0 + Wd / 2, y: H0 + Hd / 2 + 4, h: 0, mv: null, holder: -1, hold: 0, wait: 0 });
      s.ballOn = ps.length > 0;
      if (!ps.length) return;
      if (b.wait > 0) { b.wait -= dt; if (b.wait <= 0) { b.x = W0 + Wd / 2; b.y = H0 + Hd / 2 + 4; b.holder = -1; } }
      if (b.mv) {
        b.mv.k += dt / b.mv.dur; const k = Math.min(1, b.mv.k);
        b.x = lerp(b.mv.x0, b.mv.x1, k); b.y = lerp(b.mv.y0, b.mv.y1, k); b.h = Math.sin(Math.PI * k) * b.mv.h;
        if (k >= 1) { const m = b.mv; b.mv = null; b.h = 0; m.done(); }
      } else if (b.wait <= 0) {
        if (b.holder < 0 || !pl[b.holder]) { // närmaste spelare tar bollen
          let best = ps[0], bd = 1e9;
          for (const i of ps) { const p = s.pos[pl[i].id] || { x: slotPx(o, i)[0], y: slotPx(o, i)[1] }; const d = Math.hypot(p.x - b.x, p.y - b.y); if (d < bd) { bd = d; best = i; } }
          b.holder = best; b.hold = 0.6;
        }
        const ha = pl[b.holder], hp = s.pos[ha.id];
        if (hp && Math.hypot(hp.x - b.x, hp.y - b.y) < 8) {
          b.hold -= dt;
          if (b.hold <= 0) {
            const me = b.holder, team = me < 4 ? 0 : 1;
            ha.hopT = 0.15;
            if (rnd() < 0.28) { // skott
              const right = team === 0, gx = right ? W0 + Wd - 2 : W0 + 2, gy = H0 + Hd / 2 + (rnd() - 0.5) * 14;
              const keeper = right ? 7 : 0;
              b.holder = -1;
              b.mv = { x0: b.x, y0: b.y, x1: gx, y1: gy, k: 0, dur: 0.45, h: 4, done: () => {
                if (pl[keeper] && rnd() < 0.4) { say(pl[keeper], pick(LINES.save), { force: true }); b.holder = keeper; b.hold = 0.8; }
                else {
                  say(pl[me] || ha, 'MÅL!', { force: true, gold: true }); s.n++;
                  burst(gx, gy - 4, 'dot', 12, { colors: ['#ffe272', '#ffffff', '#dc4c44', '#58a2e4'], sp: 30, life: 0.9 });
                  const mates = ps.filter((i) => i !== me && (i < 4) === (me < 4));
                  if (mates.length) later(0.4, () => say(pl[pick(mates)], pick(LINES.cheer), { force: true }));
                  if (pl[keeper]) later(0.3, () => say(pl[keeper], 'Nej!', {}));
                  b.wait = 1.1;
                }
              } };
            } else { // passning
              const others = ps.filter((i) => i !== me);
              const mates = others.filter((i) => (i < 4) === (me < 4));
              const tg = others.length ? (mates.length && rnd() < 0.7 ? pick(mates) : pick(others)) : me;
              const [tx0, ty0] = slotPx(o, tg);
              const tx = clamp(tg === me ? b.x + (rnd() - 0.5) * 40 : tx0 + (rnd() - 0.5) * 16, W0 + 6, W0 + Wd - 6);
              const ty = clamp(tg === me ? b.y + (rnd() - 0.5) * 24 : ty0 + (rnd() - 0.5) * 10, H0 + 6, H0 + Hd - 4);
              const d = Math.hypot(tx - b.x, ty - b.y);
              b.holder = -1;
              b.mv = { x0: b.x, y0: b.y, x1: tx, y1: ty, k: 0, dur: 0.2 + d / 120, h: Math.min(9, d * 0.1), done: () => { b.holder = tg; b.hold = 0.25 + rnd() * 0.6; } };
            }
          }
        }
      }
      // spelarna jagar bollen
      const dest = b.mv ? [b.mv.x1, b.mv.y1] : [b.x, b.y];
      const recv = b.mv ? ps.reduce((best, i) => { const p = slotPx(o, i), d = Math.hypot(p[0] - dest[0], p[1] - dest[1]); return d < best[1] ? [i, d] : best; }, [-1, 1e9])[0] : b.holder;
      for (const i of ps) {
        const a = pl[i], base = slotPx(o, i), keeper = i === 0 || i === 7;
        let tx, ty;
        if (i === recv || i === b.holder) { tx = dest[0] + (a.faceT === 'left' ? 4 : -4); ty = dest[1]; }
        else { tx = base[0] + clamp((b.x - base[0]) * 0.35, -18, 18); ty = base[1] + clamp((b.y - base[1]) * 0.35, -12, 12); }
        if (keeper) { tx = base[0] + (i === 0 ? 2 : -2); ty = base[1] + clamp(b.y - base[1], -12, 12); }
        tx = clamp(tx, W0 + 2, W0 + Wd - 2); ty = clamp(ty, H0 + 4, H0 + Hd - 2);
        put(s, a, i, tx, ty, base, dt, keeper ? 5 : 3.2);
        if (!a.amove) a.faceT = b.x > base[0] + (a.ox || 0) * T ? 'right' : 'left', a.faceTT = 0.3;
      }
      if (b.holder >= 0 && pl[b.holder] && !b.mv) { const p = s.pos[pl[b.holder].id]; if (p) { const f = pl[b.holder].faceT === 'left' ? -5 : 5; b.x = lerp(b.x, p.x + f, Math.min(1, dt * 8)); b.y = lerp(b.y, p.y + 1, Math.min(1, dt * 8)); b.h = Math.abs(Math.sin(L.t * 9)) * 1.5; } }
    },
    king(o, s, pl, dt) {
      const ps = pl.map((a, i) => (a ? i : -1)).filter((i) => i >= 0);
      const cx = o.x * T + o.fw * T / 2, cy = o.y * T + o.fh * T / 2 + 4;
      for (const i of ps) { const base = slotPx(o, i); const p = put(s, pl[i], i, lerp(base[0], cx, 0.15), lerp(base[1], cy, 0.12), base, dt, 5); pl[i].faceT = p.x < cx ? 'right' : 'left'; pl[i].faceTT = 0.3; }
      const b = s.ball || (s.ball = { x: cx, y: cy, h: 0, mv: null, from: ps[0] ?? 0, wait: 0 });
      s.ballOn = ps.length > 0;
      if (!ps.length) return;
      if (b.wait > 0) { b.wait -= dt; return; }
      if (b.mv) {
        b.mv.k += dt / b.mv.dur; const k = Math.min(1, b.mv.k);
        b.x = lerp(b.mv.x0, b.mv.x1, k); b.y = lerp(b.mv.y0, b.mv.y1, k);
        b.h = k < 0.72 ? Math.sin(Math.PI * k / 0.72) * 11 : Math.sin(Math.PI * (k - 0.72) / 0.28) * 5;   // en studs i mottagarens ruta
        if (k >= 1) { const m = b.mv; b.mv = null; b.h = 0; m.done(); }
        return;
      }
      if (ps.length < 2) { const p = s.pos[pl[ps[0]].id]; if (p) { b.x = p.x + 4; b.y = p.y; b.h = Math.abs(Math.sin(L.t * 6)) * 6; } return; }
      const from = pl[b.from] ? b.from : ps[0];
      const to = pick(ps.filter((i) => i !== from));
      const pf = s.pos[pl[from].id], pt = s.pos[pl[to].id];
      if (!pf || !pt) return;
      pl[from].hopT = 0.15;
      b.mv = { x0: pf.x, y0: pf.y - 2, x1: pt.x, y1: pt.y - 2, k: 0, dur: 0.55, done: () => {
        b.from = to; b.wait = 0.15;
        if (rnd() < 0.1) { say(pl[to], pick(LINES.out), { force: true }); const k2 = ps.filter((i) => i !== to); if (k2.length) later(0.5, () => say(pl[pick(k2)], 'Kung!', { force: true, gold: true })); b.wait = 1; }
      } };
    },
    hopscotch(o, s, pl, dt) {
      const ps = pl.map((a, i) => (a ? i : -1)).filter((i) => i >= 0);
      if (!ps.length) return;
      const X = o.x * T, Y = o.y * T;
      const cells = [[24, 68], [24, 57], [24, 46], [24, 35], [24, 24], [24, 13], [24, 24], [24, 35], [24, 46], [24, 57], [24, 68]];
      if (s.cur === undefined || !pl[s.cur]) { s.cur = ps[0]; s.k = 0; s.pause = 0.4; }
      // de som väntar på sin tur studsar lite och hejar
      for (const i of ps) { const base = slotPx(o, i); if (i !== s.cur) { put(s, pl[i], i, base[0], base[1], base, dt); pl[i].faceT = 'up'; pl[i].faceTT = 0.3; pl[i].hop = Math.max(0, Math.sin(L.t * 8 + i * 2.1)) * 2; if (rnd() < dt * 0.25) say(pl[i], pick(['Heja!', 'Bra!', 'Min tur sen!']), { life: 1.2 }); } }
      const a = pl[s.cur], base = slotPx(o, s.cur);
      if (s.pause > 0) { s.pause -= dt; put(s, a, s.cur, base[0], base[1], base, dt); return; }
      s.k += dt / 0.32;
      const n = Math.floor(s.k), f = s.k - n;
      const path = [[base[0] - X, base[1] - Y], ...cells, [base[0] - X, base[1] - Y]];
      if (n >= path.length - 1) { s.k = 0; s.pause = 0.8; const nxt = ps[(ps.indexOf(s.cur) + 1) % ps.length]; s.cur = nxt; return; }
      const p0 = path[n], p1 = path[n + 1];
      const p = s.pos[a.id] || (s.pos[a.id] = { x: base[0], y: base[1] });
      p.x = X + lerp(p0[0], p1[0], f); p.y = Y + lerp(p0[1], p1[1], f);
      a.ox = (p.x - base[0]) / T; a.oy = (p.y - base[1]) / T; a.hop = Math.sin(Math.PI * f) * 5;
      a.faceT = n < 6 ? 'up' : 'down'; a.faceTT = 0.3;
    },
    jumprope(o, s, pl, dt) {
      const ps = pl.map((a, i) => (a ? i : -1)).filter((i) => i >= 0);
      for (const i of ps) { const base = slotPx(o, i); put(s, pl[i], i, base[0], base[1], base, dt); }
      s.ropeOn = !!(pl[1] && pl[2]);
      if (!s.ropeOn) { if (ps.length && rnd() < dt * 0.1) say(pl[ps[0]], pick(LINES.jumpIn), { life: 1.4 }); return; }
      pl[1].faceT = 'right'; pl[2].faceT = 'left'; pl[1].faceTT = pl[2].faceTT = 0.3;
      const ph0 = s.ph || 0; s.ph = ph0 + dt * 6.5;
      const turns = Math.floor(s.ph / (Math.PI * 2)) - Math.floor(ph0 / (Math.PI * 2));
      const j = pl[0];
      if (j) {
        j.hop = Math.pow(Math.max(0, Math.cos(s.ph)), 3) * 7; j.faceT = 'down'; j.faceTT = 0.3;
        if (turns > 0) {
          s.n = (s.n || 0) + 1;
          if (s.n > 4 && rnd() < 0.08) { say(j, 'Oj!', { force: true }); later(0.5, () => say(pl[pick([1, 2].filter((i) => pl[i]))], 'Igen!', {})); s.n = 0; }
          else if (s.n % 2 === 0 || s.n < 4) say(j, s.n + '!', { force: true, life: 0.55 });
        }
      }
    },
    swings(o, s, pl, dt) {
      pl.forEach((a, i) => {
        if (!a) return;
        const base = slotPx(o, i);
        const sw = Math.sin(L.t * 2.4 + i * 1.7);
        const p = s.pos[a.id] || (s.pos[a.id] = { x: base[0], y: base[1] });
        p.x = base[0] + 8; p.y = base[1] + sw * 5;
        a.ox = 0.5; a.oy = sw * 5 / T; a.hop = 4 + Math.abs(sw) * 2; a.poseT = 'sit'; a.faceT = 'down'; a.faceTT = 0.3;
        if (Math.abs(sw) > 0.97 && rnd() < dt * 0.6) say(a, pick(LINES.swing), { life: 1.2 });
      });
    },
    sandbox(o, s, pl, dt) {
      pl.forEach((a, i) => {
        if (!a) return;
        const base = slotPx(o, i); put(s, a, i, base[0], base[1] - 2, base, dt);
        a.poseT = 'sit'; a.faceT = YARD.sandbox.slots[i][2]; a.faceTT = 0.3;
        a.hop = (Math.floor(L.t * 3 + i) % 4 === 0) ? 1 : 0;
        if (rnd() < dt * 0.5) burst(base[0] + (rnd() - 0.5) * 8, base[1] - 2, 'dot', 3, { colors: ['#f6dc9c', '#e6c078'], sp: 10, up: 8, g: 40, life: 0.5 });
        if (rnd() < dt * 0.05) say(a, pick(LINES.castle), { life: 1.4 });
      });
    },
    basket(o, s, pl, dt) {
      const ps = pl.map((a, i) => (a ? i : -1)).filter((i) => i >= 0);
      s.ballOn = ps.length > 0;
      if (!ps.length) return;
      const rim = [o.x * T + 24, o.y * T + 16 - 44 + 15];
      for (const i of ps) { const base = slotPx(o, i); put(s, pl[i], i, base[0], base[1], base, dt); pl[i].faceT = 'up'; pl[i].faceTT = 0.3; }
      const b = s.ball || (s.ball = { x: 0, y: 0, h: 0, mv: null, who: ps[0], t: 0 });
      if (!pl[b.who]) b.who = ps[0];
      const sh = s.pos[pl[b.who].id];
      if (b.mv) {
        b.mv.k += dt / b.mv.dur; const k = Math.min(1, b.mv.k);
        b.x = lerp(b.mv.x0, b.mv.x1, k); b.y = lerp(b.mv.y0, b.mv.y1, k); b.h = Math.sin(Math.PI * k) * b.mv.h + (b.mv.h0 || 0) * (1 - k) + (b.mv.h1 || 0) * k;
        if (k >= 1) { const m = b.mv; b.mv = null; m.done(); }
        return;
      }
      if (!sh) return;
      b.t += dt;
      b.x = sh.x + 5; b.y = sh.y; b.h = 4 + Math.abs(Math.sin(L.t * 8)) * 6;   // studsar bollen
      if (b.t > 1.2) {
        b.t = 0; pl[b.who].hopT = 0.25;
        const swish = rnd() < 0.55, who = b.who;
        b.mv = { x0: b.x, y0: b.y, x1: rim[0], y1: rim[1] + 20, h0: 10, h1: 20, k: 0, dur: 0.75, h: 22, done: () => {
          if (swish) { say(pl[who], 'Swish!', { force: true, gold: true }); burst(rim[0], rim[1], 'dot', 8, { colors: ['#ffe272', '#ffffff'], sp: 20, life: 0.7 }); }
          else say(pl[who], 'Nästan!', { force: true });
          const nx = ps[(ps.indexOf(who) + 1) % ps.length], np = s.pos[pl[nx].id];
          b.mv = { x0: rim[0], y0: rim[1] + 20, x1: np ? np.x + 5 : rim[0], y1: np ? np.y : rim[1] + 40, h0: swish ? 14 : 20, h1: 2, k: 0, dur: 0.6, h: swish ? 0 : 8, done: () => { b.who = nx; } };
        } };
      }
    },
    climber(o, s, pl, dt) {
      pl.forEach((a, i) => {
        if (!a) return;
        const base = slotPx(o, i);
        let px = base[0], py = base[1];
        if (i === 0) { py -= Math.abs(Math.sin(L.t * 1.3)) * 17; a.faceT = 'up'; }
        else if (i === 1) { py -= 19; a.hop = Math.floor(L.t * 2) % 3 === 0 ? 1 : 0; }
        else { // rutschkanan
          const c = (L.t * 0.45 + 0.3) % 1;
          if (c < 0.25) { px -= 8; py -= 19; }
          else if (c < 0.45) { const k = (c - 0.25) / 0.2; px = base[0] - 8 + k * 16; py = base[1] - 19 + k * 19; if (k < 0.1 && rnd() < 0.3) say(a, pick(LINES.climb), { life: 1 }); }
          else { const k = (c - 0.45) / 0.55; px = base[0] + 8 - k * 16; py = base[1] - Math.max(0, k - 0.6) / 0.4 * 19; }
        }
        const p = s.pos[a.id] || (s.pos[a.id] = { x: base[0], y: base[1] });
        p.x = px; p.y = py; a.ox = (px - base[0]) / T; a.oy = (py - base[1]) / T;
      });
    },
  };

  // ---------- slagsmål på rasten ----------
  function tryFight(a, target = null) {
    if (L.fightCd > 0 || L.fights.length >= 2) return false;
    let best = target, bd = 2.3;
    if (!best) for (const b of sim.agents.values()) {
      if (b === a || b.kind !== 's' || b.path || b.task || ['fight', 'patient', 'toilet', 'desk', 'home', 'play'].includes(b.goal)) continue;
      const d = Math.abs(b.x - a.x) + Math.abs(b.y - a.y);
      if (d < bd) { bd = d; best = b; }
    }
    if (!best) return false;
    L.fightCd = 14 + rnd() * 14; L.nFights = (L.nFights || 0) + 1;
    say(a, pick(LINES.fight), { force: true }); icon(best, 'e_anger');
    later(0.5, () => {
      if (a.path || best.path) return;
      for (const x of [a, best]) { sim.releaseSpot(x); x.path = null; x.goal = 'fight'; x.wait = 6 + rnd() * 4; x.think = 0; }
      L.fights.push({ a, b: best, x: (a.x + best.x) / 2, y: (a.y + best.y) / 2, t: 0, staff: null, stop: 0, pow: 0.3 });
      sim.hooks.sound?.('fight');
    });
    return true;
  }

  // ---------- kompisar ----------
  // eleverna blir kompisar på rasterna (sparas i eleven: friends = id:n, foe = den man bråkat med)
  const fr = (st) => (st.friends ||= []);
  const areFriends = (a, b) => fr(a.ref).includes(b.ref.id);
  function befriend(a, b) {
    for (const [x, y] of [[a, b], [b, a]]) {
      const l = fr(x.ref); if (!l.includes(y.ref.id)) { l.push(y.ref.id); if (l.length > 4) l.shift(); }
      if (x.ref.foe === y.ref.id) x.ref.foe = 0;
      x.ref.happy = clamp(x.ref.happy + 3, 0, 100);
    }
  }
  function unfriend(a, b) {
    for (const [x, y] of [[a, b], [b, a]]) { x.ref.friends = fr(x.ref).filter((i) => i !== y.ref.id); x.ref.foe = y.ref.id; }
  }
  const mid = (a, b) => { const [x1, y1] = head(a), [x2, y2] = head(b); return [(x1 + x2) / 2, (y1 + y2) / 2]; };
  function hearts(a, b) {
    const [x, y] = mid(a, b);
    for (let i = 0; i < 3; i++) later(i * 0.18, () => floatIcon(x + (rnd() - 0.5) * 12, y + 2, emoteImg('e_heart'), { up: 14, life: 1.1 }));
  }
  // vad två kompisar gör när de möts
  const FRIEND_ACTS = [
    (a, b) => {   // high five: båda hoppar, stjärnor och en klapp
      say(a, pick(LINES.five), { force: true });
      later(0.45, () => { a.hopT = b.hopT = 0.35; const [x, y] = mid(a, b); burst(x, y + 8, 'dot', 7, { colors: ['#ffe272', '#fff3a8', '#ffffff'], sp: 22, up: 16, life: 0.6 }); sayAt(x, y - 2, 'KLAPP!', { gold: true, life: 0.7 }); });
    },
    (a, b) => { say(a, pick(LINES.fchat), { force: true }); later(1.1, () => { say(b, pick(LINES.fwow), { force: true }); icon(b, 'e_exclaim'); }); },
    (a, b) => { say(a, pick(LINES.laugh), { force: true }); a.hopT = 0.5; later(0.4, () => { say(b, pick(LINES.laugh), { force: true }); b.hopT = 0.5; }); },
    (a, b) => { icon(a, 'e_heart'); icon(b, 'e_heart'); say(a, pick(LINES.buddy), { force: true }); hearts(a, b); },
    (a, b) => {   // dansar och sjunger
      say(a, pick(LINES.sing), { force: true }); a.shakeT = b.shakeT = 1.2;
      for (let i = 0; i < 4; i++) later(i * 0.3, () => { const [x, y] = mid(a, b); floatIcon(x + (rnd() - 0.5) * 16, y, emoteImg('e_note'), { up: 12, life: 0.9 }); });
    },
    (a, b) => { say(a, 'Psst...', { force: true }); later(1, () => { icon(b, 'e_exclaim'); say(b, 'Va?!', { force: true }); b.hopT = 0.3; }); },
  ];
  function social(a, breakTime) {
    if (L.t - (a.socT || -99) < 7) return;
    let b = null, bd = 3.6;
    for (const c of sim.agents.values()) {
      if (c === a || c.kind !== 's' || c.path || c.hide || !['bench', 'wander', 'out', 'locker', 'vend', 'drink', 'admire'].includes(c.goal) || L.t - (c.socT || -99) < 7) continue;
      const d = Math.abs(c.x - a.x) + Math.abs(c.y - a.y);
      if (d < bd) { bd = d; b = c; }
    }
    if (!b) return;
    a.socT = b.socT = L.t;
    faceTo(a, b); faceTo(b, a);
    if (areFriends(a, b)) { pick(FRIEND_ACTS)(a, b); a.ref.happy = clamp(a.ref.happy + 1, 0, 100); b.ref.happy = clamp(b.ref.happy + 1, 0, 100); return; }
    const foes = a.ref.foe === b.ref.id || b.ref.foe === a.ref.id;
    const grumpy = sim.unruly(a.ref) || sim.unruly(b.ref);
    const r = rnd();
    if (foes) {   // bråkat förut: bli sams eller bråka igen
      if (r < 0.45) { say(a, pick(LINES.sorry), { force: true }); later(1.1, () => { say(b, pick(LINES.okay), { force: true }); icon(a, 'e_heart'); icon(b, 'e_heart'); hearts(a, b); befriend(a, b); }); }
      else if (breakTime) { say(a, pick(LINES.argue), { force: true }); icon(b, 'e_anger'); later(0.9, () => tryFight(b, a)); }
      return;
    }
    const outside = !inBuilding(w, Math.round(a.x), Math.round(a.y)) && !inBuilding(w, Math.round(b.x), Math.round(b.y));
    if (breakTime && outside && sim.events?.snobollar() && r < 0.6) {   // snöbollskrig: kasta och träffa
      say(a, pick(['Fånga!', 'Snöboll!', 'Haha!']), { force: true });
      const [x0, y0] = head(a), [x1, y1] = head(b);
      L.parts.push({ kind: 'snow', x: x0, y: y0, x0, y0, x1, y1, k: 0, dur: 0.5, life: 0.5, max: 0.5, vx: 0, vy: 0, g: 0 });
      later(0.5, () => { burst(x1, y1 + 6, 'dot', 6, { colors: ['#ffffff', '#ebdfcd'], sp: 18, up: 10, life: 0.5 }); say(b, pick(['Träff!', 'Aj, kallt!', 'Hämnd!']), { force: true }); b.shakeT = 0.4; if (rnd() < 0.15) later(0.8, () => tryFight(b, a)); });
      return;
    }
    if (breakTime && r < (grumpy ? 0.45 : sim.events?.snowFights() ? 0.3 : 0.18)) {   // gräl som kan bli slagsmål
      say(a, pick(LINES.argue), { force: true }); icon(b, 'e_anger');
      later(0.9, () => { if (rnd() < 0.7) tryFight(b, a); else say(b, 'Hmpf!', { force: true }); });
      return;
    }
    if (r < 0.7) {   // nya kompisar
      say(a, pick(LINES.meet), { force: true });
      later(1.2, () => {
        if (rnd() < 0.85) { say(b, pick(LINES.yes), { force: true }); later(0.6, () => { icon(a, 'e_heart'); icon(b, 'e_heart'); hearts(a, b); a.hopT = b.hopT = 0.3; befriend(a, b); }); }
        else { say(b, pick(LINES.no), { force: true }); icon(a, 'e_rain'); }
      });
      return;
    }
    say(a, pick(LINES.chat), { life: 1.5 });
  }
  function tickFights(dt) {
    for (const f of L.fights) {
      f.t += dt;
      const on = f.a.goal === 'fight' && f.b.goal === 'fight' && sim.agents.has(f.a.id) && sim.agents.has(f.b.id);
      if (!on) { f.done = true; continue; }
      f.a.hide = f.b.hide = true;
      if (!f.staff) {
        for (const p of sim.agents.values()) {
          if (p.kind !== 'p' || p.path) continue;
          if (Math.abs(p.x - f.x) + Math.abs(p.y - f.y) <= 6 && roomAt(w, Math.round(p.x), Math.round(p.y)) === roomAt(w, Math.round(f.x), Math.round(f.y))) {
            f.staff = p; f.stop = 1.3; faceTo(p, { x: f.x, y: f.y }); say(p, pick(LINES.stop), { force: true }); icon(p, 'e_whistle', { dx: 9 });
            sim.hooks.sound?.('whistle');
            break;
          }
        }
      } else if ((f.stop -= dt) <= 0) { f.a.wait = Math.min(f.a.wait, 0.01); f.b.wait = Math.min(f.b.wait, 0.01); }
      if (rnd() < dt * 4) burst(f.x * T + 8 + (rnd() - 0.5) * 20, f.y * T + 8, 'dot', 2, { colors: ['#ebdfcd', '#b9aca2'], sp: 16, life: 0.5 });
      // som i tecknat: POW! och BONK! och stjärnor som flyger ur molnet
      if ((f.pow -= dt) <= 0) {
        f.pow = 0.45 + rnd() * 0.35;
        const px = f.x * T + 8 + (rnd() - 0.5) * 26, py = f.y * T - 10 + (rnd() - 0.5) * 10;
        sayAt(px, py, pick(LINES.pow), { gold: true, life: 0.5 });
        burst(px, py + 10, 'dot', 4, { colors: ['#ffe272', '#ffffff', '#dc4c44'], sp: 26, up: 18, life: 0.5 });
        if (rnd() < 0.5) floatIcon(px, py + 6, emoteImg('e_sparkle', L.t), { up: 18, life: 0.6 });
      }
    }
    for (const f of L.fights.filter((x) => x.done)) {
      for (const x of [f.a, f.b]) {
        if (x.goal === 'fight') { x.goal = null; x.wait = 0; }
        x.hide = false;
        if (sim.agents.has(x.id)) { icon(x, 'e_anger', { life: 1.4 }); x.ref.happy = clamp(x.ref.happy - 4, 0, 100); }
      }
      unfriend(f.a, f.b);
      if (f.staff) later(1.2, () => { say(f.a, pick(LINES.sorry), { force: true }); });
      say(pick([f.a, f.b]), 'Hmpf!', { force: true });
      if (!f.staff) { S.rep = clamp(S.rep - 0.15, 0, 100); sim.dropLitter(f.x, f.y); }
    }
    L.fights = L.fights.filter((x) => !x.done);
  }

  // ---------- varje bildruta ----------
  function update(dt, per) {
    L.t += dt;
    const spd = Math.min(2, Math.sqrt(sim.speed || 1));
    const ch = (perSec) => rnd() < perSec * dt * spd;
    nBub = 0;
    const lesson = per.kind === 'lesson', breakTime = per.kind === 'break' || per.kind === 'lunch';
    const byRoom = new Map();
    for (const a of sim.agents.values()) {
      if (a.bub) { a.bub.life -= dt; if (a.bub.life <= 0) a.bub = null; else nBub++; }
      if (a.ico) { a.ico.life -= dt; if (a.ico.life <= 0) a.ico = null; }
      if (a.faceTT > 0) { a.faceTT -= dt; if (a.faceTT <= 0) a.faceT = null; }
      a.ox = 0; a.oy = 0; a.hop = 0; a.amove = false; a.poseT = null; a.hide = false; a.shake = 0;
      if (a.hopT > 0) { a.hopT -= dt; a.hop = Math.abs(Math.sin(a.hopT * 14)) * 3; }
      if (a.shakeT > 0) { a.shakeT -= dt; a.shake = Math.floor(L.t * 20) % 2 ? 1 : -1; }
      if (a.kind === 's' && a.goal === 'desk' && !a.path) { const k = a.ref.cls; if (!byRoom.has(k)) byRoom.set(k, []); byRoom.get(k).push(a); }
    }
    for (const a of sim.agents.values()) {
      const g = a.goal;
      // målbyten: ett ord på vägen
      if (g !== a.lastGoal) {
        if (a.kind === 's') {
          if (g === 'home' && rnd() < 0.15) say(a, pick(LINES.bye));
          else if ((g === 'play' || g === 'out') && rnd() < 0.2) say(a, pick(LINES.recess));
          else if (g === 'food' && rnd() < 0.25) say(a, pick(sim.matRop?.() || LINES.lunch));
          else if (g === 'desk' && a.run && rnd() < 0.25) say(a, pick(LINES.hurry));
        }
        a.lastGoal = g;
      }
      if (a.kind === 's') {
        const st = a.ref;
        if (a.path) { if (per.kind === 'arrive' && ch(0.012)) say(a, pick(LINES.hello)); continue; }
        if (g === 'desk' && lesson) {
          const kids = byRoom.get(st.cls) || [];
          if (st.cond && ch(0.045)) condAct(a);
          else if (sim.unruly(st) && ch(0.06)) unrulyAct(a, kids);
          else {
            const rm = w.rooms.get(st.cls);
            const rate = rm ? sim.learnRate(rm) : 0;
            if (rate > 0 && ch(0.03 * rate) && !a.ico) { const lamps = kids.filter((k) => k.ico?.name === 'e_idea').length; if (lamps < 2) { icon(a, 'e_idea', { life: 1.4 }); a.lamp = 1.4; } }
          }
        } else if (g === 'eat') { if (ch(0.04)) { icon(a, 'e_apple'); if (rnd() < 0.5) say(a, 'Mums!', { life: 1.2 }); } }
        else if (g === 'read') { if (ch(0.03)) icon(a, 'e_book'); }
        else if (g === 'bench' || g === 'wander' || g === 'out') {
          if (ch(breakTime || per.kind === 'arrive' ? 0.6 : 0.03)) social(a, breakTime);
          else if (ch(0.015)) say(a, pick(LINES.chat), { life: 1.5 });
          if (breakTime && sim.unruly(st) && ch(0.02)) tryFight(a);
        } else if (g === 'queue') { if (ch(0.008)) { say(a, 'Snart?', { life: 1.3 }); icon(a, 'e_sweat', { dx: 8 }); } }
      } else {
        const p = a.ref;
        if (a.path) { if (p.role === 'janitor' && ch(0.08)) floatIcon(...head(a), emoteImg('e_note'), { life: 1 }); continue; }
        const use = a.spot?.use;
        if (p.role === 'teacher' && use === 'teach' && lesson) {
          a.lt = (a.lt ?? 1 + rnd() * 2) - dt * spd;
          if (a.lt <= 0) { a.lt = 2.6 + rnd() * 3.4; teacherAct(a, byRoom.get(p.room) || [], w.rooms.get(p.room)); }
        } else if (use === 'treat') {
          const busy = [...sim.agents.values()].some((b) => b.task && b.task.room === p.room && b.task.state === 'treat');
          if (busy && ch(0.12)) { say(a, pick(LINES[p.role] || LINES.nurse)); if (p.role === 'nurse') icon(a, 'e_plus', { dx: 9 }); else if (p.role === 'counselor') icon(a, 'e_heart', { dx: 9 }); else if (p.role === 'psychologist') icon(a, 'e_note', { dx: 9 }); }
        } else if (use === 'research') {
          if (ch(1.6)) { const [x, y] = head(a); burst(x + (rnd() - 0.5) * 10, y + 10, 'dot', 1, { colors: ['#7fd8c8', '#6cc04e', '#ca6694', '#ffffff'], sp: 3, up: 14, g: -4, life: 0.9 }); }
          if (ch(0.025)) { say(a, pick(LINES.researcher)); if (rnd() < 0.5) icon(a, 'e_idea', { dx: 9 }); }
        } else if (g === 'rest') {
          if (ch(0.03)) say(a, pick(LINES.rest), { life: 1.6 });
          if (ch(0.15)) { const [x, y] = head(a); floatIcon(x + 6, y + 6, emoteImg('e_steam', L.t), { up: 6, life: 1.1 }); }
        } else if (g === 'duty') {
          if (ch(0.04)) { say(a, pick(LINES.duty)); if (rnd() < 0.4) { icon(a, 'e_whistle', { dx: 9 }); sim.hooks.sound?.('whistle'); } }
        } else if (a.cleaning != null) {
          if (ch(3)) { const [x, y] = feet(a); burst(x + (rnd() - 0.5) * 10, y, 'dot', 1, { colors: ['#b9aca2', '#ebdfcd'], sp: 8, up: 6, g: 10, life: 0.5 }); }
          if (ch(0.05)) say(a, pick(LINES.janitor), { life: 1.3 });
        }
        if (p.energy < 0.3 && ch(0.02)) say(a, pick(LINES.tired));
      }
    }
    // lekarna
    for (const o of zoneList()) {
      const s = zstate(o), pl = players(o); s.t += dt; ZONE[o.yard]?.(o, s, pl, dt);
      // de som leker ihop blir kompisar – eller blir osams om vem som fuskade
      const ps = pl.filter(Boolean);
      // den som just kommit fram hälsar på de andra – rasterna är korta, så det första mötet räknas
      const seen = s.seen || (s.seen = new Set()), fresh = ps.find((x) => !seen.has(x.id));
      for (const id of seen) if (!ps.some((x) => x.id === id)) seen.delete(id);
      for (const x of ps) seen.add(x.id);
      if (fresh && ps.length >= 2) s.soc = Math.min(s.soc ?? 9, 0.6 + rnd() * 0.6);
      if (ps.length >= 2 && (s.soc = (s.soc ?? 1 + rnd() * 1.5) - dt) <= 0) {
        s.soc = 1.6 + rnd() * 2.2;
        const a = fresh || pick(ps), b = pick(ps.filter((x) => x !== a));
        if (!areFriends(a, b) && rnd() < 0.75) { say(a, pick(['Bra spelat!', 'Du är bra!', 'Kompis?']), { force: true }); later(0.8, () => { say(b, pick(LINES.yes), { force: true }); icon(a, 'e_heart'); icon(b, 'e_heart'); hearts(a, b); befriend(a, b); }); }
        else if (areFriends(a, b)) { say(a, pick(LINES.five), { force: true }); later(0.4, () => { a.hopT = b.hopT = 0.35; const [x, y] = mid(a, b); sayAt(x, y - 2, 'KLAPP!', { gold: true, life: 0.7 }); }); }
        else if (breakTime) { say(a, pick(['Du fuskade!', 'Det var ut!', 'Min tur!']), { force: true }); icon(b, 'e_anger'); later(0.9, () => { if (rnd() < 0.6) tryFight(b, a); else say(b, 'Hmpf!', { force: true }); }); }
      }
    }
    // slagsmål
    for (const o of L.open) { o.openT -= dt; if (o.openT <= 0 || !w.objs.has(o.id)) { o.openT = 0; L.open.delete(o); } }
    L.fightCd -= dt * spd;
    if (breakTime && L.fightPlan > 0 && (L.fightPlan -= dt) <= 0) {
      L.fightPlan = 0.5;   // försök igen om en halv sekund om ingen står nära någon
      const idle = [...sim.agents.values()].filter((x) => x.kind === 's' && !x.path && !x.hide && !x.task && ['wander', 'out', 'bench', 'play', 'locker', 'vend', 'drink'].includes(x.goal)).sort(() => rnd() - 0.5);
      outer: for (const a of idle) for (const b of idle) {
        if (a === b || areFriends(a, b) || Math.abs(a.x - b.x) + Math.abs(a.y - b.y) > 4) continue;
        faceTo(a, b); faceTo(b, a);
        say(a, pick(LINES.argue), { force: true }); icon(b, 'e_anger');
        later(0.9, () => { L.fightCd = 0; tryFight(b, a); });
        L.fightsLeft--; L.fightPlan = L.fightsLeft > 0 ? 3 + rnd() * 3 : 0;
        break outer;
      }
    }
    if (!breakTime) L.fightPlan = 0;
    tickFights(dt);
    // planerade småhändelser
    for (const e of L.later) e.t -= dt;
    const due = L.later.filter((e) => e.t <= 0); L.later = L.later.filter((e) => e.t > 0);
    for (const e of due) { try { e.f(); } catch (err) { if (window.__lifeDebug) console.log('later-fel', String(err.stack || err)); } }   // figuren kan ha gått hem
    // partiklar
    for (const q of L.parts) {
      q.life -= dt;
      if (q.kind === 'snow') { q.k += dt / q.dur; const k = Math.min(1, q.k); q.x = lerp(q.x0, q.x1, k); q.y = lerp(q.y0, q.y1, k) - Math.sin(Math.PI * k) * 12; continue; }
      if (q.kind === 'plane') {
        q.k += dt / q.dur; const k = Math.min(1, q.k);
        q.x = lerp(q.x0, q.x1, k); q.y = lerp(q.y0, q.y1, k) - Math.sin(Math.PI * k) * 10;
        if (k >= 1) { q.life = 0; q.onHit?.(); }
      } else { q.vy += q.g * dt; q.x += q.vx * dt; q.y += q.vy * dt; }
    }
    L.parts = L.parts.filter((q) => q.life > 0);
    if (L.parts.length > 400) L.parts.splice(0, L.parts.length - 400);
    for (const f of L.fixed) f.life -= dt;
    L.fixed = L.fixed.filter((f) => f.life > 0);
    if (L.bell > 0) L.bell -= dt;
    ambient(dt);
  }

  // ---------- fåglar och fjärilar ----------
  function ambient(dt) {
    if (!L.flies) {
      const beds = [...w.objs.values()].filter((o) => o.key === 'flowerbed' || o.key === 'bush');
      L.flies = beds.sort(() => rnd() - 0.5).slice(0, 6).map((o) => ({ hx: o.x * T + 8, hy: o.y * T + 4, ph: rnd() * 10, col: rnd() < 0.5 }));
    }
    L.birdT -= dt;
    if (L.birdT <= 0) {
      L.birdT = 18 + rnd() * 25;
      const y = (2 + rnd() * (w.H - 6)) * T, dir = rnd() < 0.5 ? 1 : -1, x = dir > 0 ? -30 : w.W * T + 30;
      for (let i = 0; i < 2 + Math.floor(rnd() * 3); i++) L.birds.push({ x: x - dir * i * 12, y: y + (i % 2) * 8 + i * 3, vx: dir * (34 + rnd() * 6), ph: rnd() * 6 });
    }
    for (const b of L.birds) { b.x += b.vx * dt; b.y += Math.sin(L.t * 2 + b.ph) * 4 * dt; }
    L.birds = L.birds.filter((b) => b.x > -60 && b.x < w.W * T + 60);
  }

  // ---------- händelser från simuleringen ----------
  function arrive(a) {
    if (a.kind === 's') {
      if (a.goal === 'food') {
        const o = [...w.objs.values()].find((q) => q.key === 'food_counter' && q.spots.includes(a.spot));
        if (o && rnd() < 0.5) sayAt(o.x * T + 16, o.y * T - 8, pick(LINES.lady), { life: 1.6 });
      } else if (a.goal === 'vend') {   // köp: myntet klirrar, automaten blinkar och snacksen trillar ut
        const [x, y] = head(a);
        burst(x, y + 2, 'dot', 6, { colors: ['#ffe272', '#f2a93b', '#fff3a8'], sp: 16, up: 24, g: 70, life: 0.7 });
        const ci = iconImg('coin'); if (ci) floatIcon(x - 4, y - 6, ci, { up: 14, life: 1 });
        if (rnd() < 0.45) say(a, pick(['Godis!', 'Mums!', 'Chips!', 'Kaching!']), { life: 1.3 });
        if (L.t - (L.coinT || -9) > 1.2) { L.coinT = L.t; sim.sfx?.('coin'); }
      }
      else if (a.goal === 'locker') {   // skåpdörren öppnas en stund
        const o = [...w.objs.values()].find((q) => q.spots?.includes(a.spot));
        if (o) { o.openT = 1.6; L.open.add(o); }
        if (rnd() < 0.3) say(a, pick(['Var är min bok?', 'Klonk!', 'Gympapåsen!', 'Hittade den!']), { life: 1.3 });
        else if (rnd() < 0.3) icon(a, 'e_book');
      } else if (a.goal === 'admire') { say(a, pick(['Wow!', 'Snygg pokal!', 'Vi vann!']), { life: 1.4 }); icon(a, 'e_sparkle'); }
      else if (a.goal === 'drink') { const [x, y] = head(a); burst(x, y + 6, 'dot', 4, { colors: ['#96d2f0', '#58a2e4'], sp: 10, up: 14, g: 50, life: 0.5 }); }
      else if (a.goal === 'play' && rnd() < 0.25) icon(a, pick(['e_sparkle', 'e_heart']));
    } else if (a.goal === 'duty') { say(a, 'Priiip!', { force: true }); icon(a, 'e_whistle', { dx: 9 }); }
  }
  function cured(a, staffAgent) {
    const [x, y] = head(a);
    for (let i = 0; i < 4; i++) later(i * 0.15, () => floatIcon(x + (rnd() - 0.5) * 10, y, emoteImg('e_heart'), { up: 16, life: 1.2 }));
    say(a, 'Tack!', { force: true });
    if (staffAgent) later(0.6, () => say(staffAgent, 'Så där!', { force: true }));
  }
  function bell(per) {
    L.bell = 1.8;
    sayAt((w.bx + w.bw / 2) * T, w.by * T - 14, 'RIIING!', { gold: true, life: 1.6 });
    if (per.kind === 'break' || per.kind === 'lunch') {
      // de flesta raster blir det ett bråk någonstans (snödag: två)
      const snow = sim.events?.snowFights();
      L.fightPlan = rnd() < (snow ? 1 : 0.7) ? 1.5 + rnd() * 4 : 0; L.fightsLeft = snow ? 2 : 1;
      const kids = [...sim.agents.values()].filter((a) => a.kind === 's').sort(() => rnd() - 0.5).slice(0, 4);
      kids.forEach((k, i) => later(0.2 + i * 0.25, () => say(k, pick(per.kind === 'lunch' ? (sim.matRop?.() || LINES.lunch) : LINES.recess), { force: true })));
    } else if (per.kind === 'lesson') {
      const out = [...sim.agents.values()].filter((a) => a.kind === 's' && sim.outside(a.x, a.y)).slice(0, 3);
      out.forEach((k, i) => later(0.3 + i * 0.3, () => say(k, pick(LINES.hurry), { force: true })));
    }
  }
  function clear() { L.parts = []; L.later = []; L.fights = []; L.fixed = []; L.zones.clear(); }

  // ---------- ritning ----------
  // marken under lekarna (direkt efter golvet)
  function ground(ctx) {
    // snödag: ett vitt täcke på gräset utanför skolan
    if (sim.events?.snowy()) {
      ctx.fillStyle = 'rgba(251,247,239,0.55)';
      const bx0 = w.bx * T, by0 = w.by * T - 4, bx1 = (w.bx + w.bw) * T, by1 = (w.by + w.bh) * T + 2;
      ctx.fillRect(0, 0, w.W * T, by0); ctx.fillRect(0, by1, w.W * T, w.H * T - by1);
      ctx.fillRect(0, by0, bx0 - 4, by1 - by0); ctx.fillRect(bx1 + 4, by0, w.W * T - bx1 - 4, by1 - by0);
    }
    for (const o of zoneList()) GROUND[o.yard]?.(ctx, o);
  }
  // saker som ska djupsorteras med figurerna: mål, ställningar, korgen, matsalspersonalen, slagsmålsmoln
  function depth(list) {
    for (const o of zoneList()) {
      const s = L.zones.get(o.id);
      if (o.yard === 'football') {
        list.push({ k: (o.y + 1) * T, f: (c) => goal(c, o.x * T - 10, (o.y + 1) * T + 6, false) });
        list.push({ k: (o.y + 1) * T + 1, f: (c) => goal(c, (o.x + o.fw) * T - 3, (o.y + 1) * T + 6, true) });
      } else if (o.yard === 'swings') list.push({ k: (o.y + 2) * T - 1, f: (c) => swingFrame(c, o) });
      else if (o.yard === 'climber') list.push({ k: (o.y + 2) * T - 1, f: (c) => sprite(c, 'climber', o.x * T, (o.y + 2) * T, 48, 44, climberFall) });
      else if (o.yard === 'sandbox') list.push({ k: (o.y + 1) * T, f: (c) => sprite(c, 'sandbox', o.x * T, (o.y + 3) * T, 48, 48, sandFall) });
      else if (o.yard === 'basket') list.push({ k: (o.y + 1) * T - 1, f: (c) => sprite(c, 'hoop', o.x * T + 14, (o.y + 1) * T, 20, 44, hoopFall) });
      else if (o.yard === 'jumprope' && s?.ropeOn) {
        const front = Math.sin(s.ph || 0) > 0;
        list.push({ k: (o.y + 2) * T + (front ? 2 : -2), f: (c) => rope(c, o, s) });
      }
    }
    // matsalspersonalen bakom disken
    const per = sim.periodNow();
    if (per.kind !== 'home') for (const o of w.objs.values()) if (o.key === 'food_counter') list.push({ k: (o.y + 1) * T - 1, f: (c) => lunchLady(c, o) });
    for (const f of L.fights) list.push({ k: (Math.max(f.a.y, f.b.y) + 1) * T + 1, f: (c) => fightCloud(c, f) });
  }
  // ovanpå allt utom bubblorna: bollar, partiklar, fjärilar, fåglar, skolklockan
  function top(ctx) {
    // snöflingor över hela tomten
    if (sim.events?.snowy()) {
      const Wp = w.W * T, Hp = w.H * T, n = Math.floor(w.W * w.H / 5);
      ctx.fillStyle = '#ffffff';
      for (let i = 0; i < n; i++) {
        const sp = 10 + (i % 5) * 4, x = (i * 97.3 + Math.sin(L.t * 0.8 + i) * 6 + L.t * 4) % Wp, y = (i * 53.7 + L.t * sp) % Hp;
        ctx.fillRect(Math.round(x), Math.round(y), i % 3 ? 1 : 2, i % 3 ? 1 : 2);
      }
    }
    // veckans rätt på matsalsdisken under lunchen (s104)
    if (sim.periodNow().kind === 'lunch') for (const o of w.objs.values()) if (o.key === 'food_counter') ratt(ctx, o.x * T + ((o.fw || 1) * T >> 1) - 5, o.y * T - 2, sim.S.meny || 'husman');
    for (const o of zoneList()) {
      const s = L.zones.get(o.id);
      if (!s || !s.ballOn || !s.ball) continue;
      const b = s.ball, kind = o.yard === 'basket' ? 'e_bball' : 'e_ball';
      ctx.fillStyle = 'rgba(58,34,48,0.3)'; ctx.fillRect(Math.round(b.x) - 2, Math.round(b.y) + 1, 4, 1);
      ball(ctx, kind, Math.round(b.x) - 2, Math.round(b.y - 4 - (b.h || 0)));
    }
    for (const q of L.parts) {
      const a = Math.min(1, q.life / (q.max * 0.4));
      if (q.kind === 'snow') { ctx.fillStyle = C.ink; ctx.fillRect(Math.round(q.x) - 2, Math.round(q.y) - 2, 5, 5); ctx.fillStyle = '#ffffff'; ctx.fillRect(Math.round(q.x) - 1, Math.round(q.y) - 1, 3, 3); continue; }
      if (q.kind === 'plane') { const im = emoteImg('e_plane'); if (im) { if (q.x1 < q.x0) { ctx.save(); ctx.translate(Math.round(q.x) + 4, 0); ctx.scale(-1, 1); ctx.drawImage(im, -4, Math.round(q.y) - 3); ctx.restore(); } else ctx.drawImage(im, Math.round(q.x) - 4, Math.round(q.y) - 3); } else { ctx.fillStyle = '#fff'; ctx.fillRect(Math.round(q.x) - 2, Math.round(q.y) - 1, 5, 2); ctx.fillStyle = C.ink; ctx.fillRect(Math.round(q.x) - 2, Math.round(q.y) + 1, 5, 1); } continue; }
      if (q.kind === 'img') { if (q.img) { ctx.globalAlpha = a; ctx.drawImage(q.img, Math.round(q.x - q.img.width / 2), Math.round(q.y - q.img.height)); ctx.globalAlpha = 1; } continue; }
      ctx.globalAlpha = a; ctx.fillStyle = q.color; ctx.fillRect(Math.round(q.x), Math.round(q.y), 1, 1); ctx.globalAlpha = 1;
    }
    // fjärilar
    for (const f of L.flies || []) {
      const x = Math.round(f.hx + Math.sin(L.t * 0.7 + f.ph) * 14 + Math.sin(L.t * 2.3 + f.ph) * 3), y = Math.round(f.hy + Math.sin(L.t * 1.1 + f.ph * 2) * 7 - 8);
      const im = emoteImg('e_butterfly', L.t + f.ph, 8);
      if (im) ctx.drawImage(im, x - 2, y - 2);
      else { ctx.fillStyle = f.col ? '#ffe272' : '#f08eaa'; const open = Math.floor(L.t * 8 + f.ph) % 2; ctx.fillRect(x - (open ? 2 : 1), y, open ? 2 : 1, 2); ctx.fillRect(x + 1, y, open ? 2 : 1, 2); ctx.fillStyle = C.ink; ctx.fillRect(x, y, 1, 2); }
    }
    // fåglar (med skugga på marken)
    for (const b of L.birds) {
      ctx.fillStyle = 'rgba(58,34,48,0.18)'; ctx.fillRect(Math.round(b.x) - 2, Math.round(b.y) + 34, 4, 1);
      const im = emoteImg('e_bird', L.t + b.ph, 5);
      if (im) { if (b.vx < 0) { ctx.save(); ctx.translate(Math.round(b.x), 0); ctx.scale(-1, 1); ctx.drawImage(im, -3, Math.round(b.y) - 2); ctx.restore(); } else ctx.drawImage(im, Math.round(b.x) - 3, Math.round(b.y) - 2); }
      else { ctx.fillStyle = '#4f3842'; const up = Math.floor(L.t * 5 + b.ph) % 2; ctx.fillRect(Math.round(b.x) - 2, Math.round(b.y) - (up ? 1 : 0), 2, 1); ctx.fillRect(Math.round(b.x) + 1, Math.round(b.y) - (up ? 1 : 0), 2, 1); ctx.fillRect(Math.round(b.x), Math.round(b.y), 1, 1); }
    }
    // skolklockan på taket när det ringer
    if (L.bell > 0) {
      const im = iconImg('bell'), x = Math.round((w.bx + w.bw / 2) * T - 8 + Math.sin(L.t * 40) * 1.5), y = w.by * T - 18;
      if (im) ctx.drawImage(im, x, y);
      ctx.fillStyle = C.gold; if (Math.floor(L.t * 10) % 2) { ctx.fillRect(x - 3, y + 4, 2, 1); ctx.fillRect(x + 17, y + 4, 2, 1); ctx.fillRect(x - 4, y + 7, 2, 1); ctx.fillRect(x + 18, y + 7, 2, 1); }
    }
  }
  // pratbubblor och ikoner över huvudena (sist, ovanpå allt)
  // pratbubblorna krockar inte (apprapporten 17 dec, a20): de hålls inom skärmen och under HUD:en (vy i världspixlar),
  // en bubbla som skulle täcka en annan flyttas upp, och högst tre bubblor ritas nära varandra
  let vy = null, rects = [];
  function bubbles(ctx, view = null) {
    vy = view; rects = [];
    // först alla ikoner (uppräckta händer m.m.), sedan alla pratbubblor, så att ingen hand eller ikon täcker texten (apprapporten 21 dec, a101)
    const lista = [];
    for (const a of sim.agents.values()) {
      if (a.hide || (!a.bub && !a.ico)) continue;
      const [hx, hy0] = head(a);
      lista.push([a, hx, hy0 - (a.kind === 's' && a.ref.cond ? 15 : 0)]);
    }
    for (const [a, hx, hy] of lista) {
      if (a.ico) {
        const e = a.ico, k = 1 - e.life / e.max, im = emoteImg(e.name, L.t);
        const rise = Math.min(3, k * 8), bx = Math.round(hx + e.dx), by = Math.round(hy - 1 - rise + e.dy);
        if (!(e.life < 0.3 && Math.floor(e.life * 20) % 2)) {
          if (im) ctx.drawImage(im, bx - (im.width >> 1), by - im.height);
          else fallbackIcon(ctx, e.name, bx, by);
          if (e.name === 'e_idea' && Math.floor(L.t * 6) % 2) { ctx.fillStyle = C.gold; const top0 = by - (im ? im.height : 9); ctx.fillRect(bx - 1, top0 - 3, 1, 2); ctx.fillRect(bx - 6, top0 + 1, 2, 1); ctx.fillRect(bx + 4, top0 + 1, 2, 1); ctx.fillRect(bx - 5, top0 - 2, 1, 1); ctx.fillRect(bx + 4, top0 - 2, 1, 1); }
        }
      }
    }
    for (const [a, hx, hy] of lista) {
      if (a.bub) {
        const off = a.ico && !a.ico.dx ? 12 : 0;
        textBubble(ctx, a.bub.s, Math.round(hx), Math.round(hy - 1 - off), a.bub.gold, a.bub.life / a.bub.max);
      }
    }
    for (const f of L.fixed) textBubble(ctx, f.s, Math.round(f.x), Math.round(f.y), f.gold, f.life / f.max);
  }

  // ---------- ritfunktioner ----------
  function textBubble(ctx, s, cx, tipY, gold, lifeK) {
    const wd = tw(s) + 6, h = 9;
    let x = cx - (wd >> 1), y = tipY - h - 2 + (lifeK > 0.9 ? 1 : 0);
    if (vy) {
      if (cx < vy.x0 || cx > vy.x1 || tipY < vy.y0 - 30 || tipY > vy.y1 + 20) return;   // figuren syns inte
      x = Math.max(vy.x0 + 1, Math.min(vy.x1 - wd - 1, x));
      if (y < vy.y0) y = vy.y0;
    }
    const near = rects.filter((r) => Math.abs(r[0] + r[2] / 2 - cx) < 48 && Math.abs(r[1] - y) < 30).length;
    if (near >= 3) return;
    for (let k = 0; k < 3 && rects.some((r) => x < r[0] + r[2] + 1 && x + wd + 1 > r[0] && y < r[1] + r[3] + 1 && y + h + 1 > r[1]); k++) y -= h + 2;
    if (vy && y < vy.y0) return;
    if (rects.some((r) => x < r[0] + r[2] && x + wd > r[0] && y < r[1] + r[3] && y + h > r[1])) return;
    rects.push([x, y, wd, h]);
    cx = Math.max(x + 2, Math.min(x + wd - 3, cx));
    ctx.fillStyle = C.ink; ctx.fillRect(x + 1, y, wd - 2, h); ctx.fillRect(x, y + 1, wd, h - 2);
    ctx.fillStyle = gold ? '#ffe272' : '#ffffff'; ctx.fillRect(x + 1, y + 1, wd - 2, h - 2);
    ctx.fillStyle = C.ink; ctx.fillRect(cx - 1, y + h, 3, 1); ctx.fillRect(cx, y + h + 1, 1, 1);
    ctx.fillStyle = gold ? '#ffe272' : '#ffffff'; ctx.fillRect(cx, y + h - 1, 1, 2);
    text(ctx, s, x + 3, y + 2, { color: gold ? '#ae343c' : C.ink });
  }
  function fallbackIcon(ctx, name, cx, by) {
    const col = { e_heart: '#dc4c44', e_idea: '#ffe272', e_anger: '#dc4c44', e_sweat: '#58a2e4', e_sparkle: '#ffe272', e_note: C.ink, e_apple: '#dc4c44', e_book: '#4470cc', e_plus: '#6cc04e', e_rain: '#85737a', e_hand: '#f6cc9e', e_thumb: '#f6cc9e', e_whistle: '#b9aca2', e_scribble: C.ink, e_zzz: '#4470cc', e_question: '#4470cc', e_exclaim: '#dc4c44' }[name] || '#fff';
    const ch = { e_question: '?', e_exclaim: '!', e_zzz: 'Z', e_plus: '+' }[name];
    if (ch) { text(ctx, ch, cx, by - 6, { align: 'center', color: col, shadow: '#fff' }); return; }
    ctx.fillStyle = C.ink; ctx.fillRect(cx - 3, by - 6, 7, 5); ctx.fillRect(cx - 2, by - 7, 5, 7);
    ctx.fillStyle = col; ctx.fillRect(cx - 2, by - 6, 5, 5); ctx.fillRect(cx - 1, by - 7 + 1, 3, 6 - 1);
  }
  function ball(ctx, kind, x, y) {
    const im = emoteImg(kind);
    if (im) { ctx.drawImage(im, x, y); return; }
    ctx.fillStyle = C.ink; ctx.fillRect(x, y + 1, 5, 3); ctx.fillRect(x + 1, y, 3, 5);
    ctx.fillStyle = kind === 'e_bball' ? '#f07c38' : '#ffffff'; ctx.fillRect(x + 1, y + 1, 3, 3);
  }
  function sprite(ctx, name, x, bottom, wd, ht, fall) {
    const im = yardImg(name);
    if (im) ctx.drawImage(im, x, bottom - im.height);
    else fall(ctx, x, bottom - ht, wd, ht);
  }
  function goal(ctx, x, y, flip) {
    const im = yardImg('goal');
    if (im) {
      if (flip) { ctx.save(); ctx.translate(x + im.width, 0); ctx.scale(-1, 1); ctx.drawImage(im, 0, y + 32 - im.height); ctx.restore(); }
      else ctx.drawImage(im, x, y + 32 - im.height);
      return;
    }
    const px = flip ? x + 2 : x + 10;
    ctx.fillStyle = 'rgba(255,255,255,0.45)';
    for (let yy = 0; yy < 30; yy += 3) ctx.fillRect(flip ? px : px - 8, y + yy, 8, 1);
    ctx.fillStyle = C.ink; ctx.fillRect(px - 1, y - 1, 3, 32); ctx.fillStyle = '#fff'; ctx.fillRect(px, y, 1, 30);
    ctx.fillStyle = C.ink; ctx.fillRect(flip ? px : px - 8, y - 2, 9, 3); ctx.fillStyle = '#fff'; ctx.fillRect(flip ? px : px - 7, y - 1, 8, 1);
  }
  function swingFrame(ctx, o) {
    const x = o.x * T, bottom = (o.y + 2) * T, bar = bottom - 40 + 6;
    // kedjor till barnen (eller tomma gungor)
    const pl = players(o);
    [16, 32].forEach((cx, i) => {
      const a = pl[i];
      let seatY = bottom - 10;
      if (a) seatY = Math.round((a.y + (a.oy || 0)) * T + T - 24 - 3 - (a.hop || 0) + 16);
      ctx.fillStyle = '#685c60'; ctx.fillRect(x + cx - 5, bar, 1, seatY - bar); ctx.fillRect(x + cx + 4, bar, 1, seatY - bar);
      if (!a) { ctx.fillStyle = C.ink; ctx.fillRect(x + cx - 6, seatY, 12, 3); ctx.fillStyle = '#dc4c44'; ctx.fillRect(x + cx - 5, seatY + 1, 10, 1); }
    });
    sprite(ctx, 'swings', x, bottom, 48, 40, (c, X, Y) => {
      c.fillStyle = C.ink; c.fillRect(X + 1, Y + 3, 46, 4);
      c.fillStyle = '#dc4c44'; c.fillRect(X + 2, Y + 4, 44, 2);
      for (const lx of [2, 42]) { c.fillStyle = C.ink; c.fillRect(X + lx, Y + 5, 4, 35); c.fillStyle = '#ae343c'; c.fillRect(X + lx + 1, Y + 6, 2, 33); }
    });
  }
  function rope(ctx, o, s) {
    const pl = players(o); if (!pl[1] || !pl[2]) return;
    const [ax, ay] = feet(pl[1]), [bx, by] = feet(pl[2]);
    const x0 = ax + 4, y0 = ay - 10, x1 = bx - 4, y1 = by - 10, ry = Math.cos(s.ph) * 13;
    ctx.fillStyle = '#dc4c44';
    for (let i = 0; i <= 24; i++) { const k = i / 24, x = lerp(x0, x1, k), y = lerp(y0, y1, k) + 4 * k * (1 - k) * ry; ctx.fillRect(Math.round(x), Math.round(y), 1, 1); }
  }
  function lunchLady(ctx, o) {
    const im = charImg('lunch_lady'), x = o.x * T + 8, y = o.y * T + T - 24 - 9;
    if (!im) return;
    const col = Math.floor(L.t * 1.2) % 6 === 0 ? 3 : 0;
    ctx.drawImage(im, col === 3 ? 0 : 0, 0, 16, 24, x, y, 16, 24);
  }
  // veckans rätt på disken (s104): en tallrik med det som serveras
  function ratt(ctx, x, y, id) {
    ctx.fillStyle = C.ink; ctx.fillRect(x - 1, y + 3, 12, 4); ctx.fillStyle = '#fffdf6'; ctx.fillRect(x, y + 4, 10, 2); ctx.fillStyle = '#ebdfcd'; ctx.fillRect(x + 1, y + 5, 8, 1);
    if (id === 'pannkakor') {   // en trave pannkakor med sylt
      for (let i = 0; i < 3; i++) { ctx.fillStyle = C.ink; ctx.fillRect(x + 1, y + 2 - i * 2, 8, 2); ctx.fillStyle = i % 2 ? '#f2b03c' : '#ffe272'; ctx.fillRect(x + 2, y + 2 - i * 2, 6, 1); }
      ctx.fillStyle = '#dc4c44'; ctx.fillRect(x + 4, y - 3, 2, 1);
    } else if (id === 'tacos') {   // två tacoskal med sallad
      for (const dx of [0, 5]) { ctx.fillStyle = C.ink; ctx.fillRect(x + dx, y, 5, 4); ctx.fillStyle = '#f2b03c'; ctx.fillRect(x + dx + 1, y + 1, 3, 2); ctx.fillStyle = '#6cc04e'; ctx.fillRect(x + dx + 1, y, 3, 1); ctx.fillStyle = '#dc4c44'; ctx.fillRect(x + dx + 2, y, 1, 1); }
    } else if (id === 'fisk') {   // en fisk och två potatisar
      ctx.fillStyle = C.ink; ctx.fillRect(x + 1, y + 1, 7, 3); ctx.fillStyle = '#96d2f0'; ctx.fillRect(x + 2, y + 2, 4, 1); ctx.fillStyle = '#58a2e4'; ctx.fillRect(x + 6, y + 1, 2, 3);
      ctx.fillStyle = '#efb87a'; ctx.fillRect(x + 1, y + 4, 2, 1); ctx.fillRect(x + 7, y + 4, 2, 1);
    } else {   // köttbullar och potatis
      ctx.fillStyle = '#965a36'; ctx.fillRect(x + 2, y + 3, 2, 1); ctx.fillRect(x + 5, y + 3, 2, 1); ctx.fillStyle = '#ffe272'; ctx.fillRect(x + 7, y + 3, 2, 1);
    }
  }
  function fightCloud(ctx, f) {
    const cx = Math.round(f.x * T + 8), by = Math.round(f.y * T + 15);
    const im = emoteImg('e_fight', L.t, 10);
    if (im) { ctx.drawImage(im, cx - (im.width >> 1), by - im.height + Math.round(Math.sin(L.t * 25))); return; }
    for (let i = 0; i < 7; i++) {
      const a = i * 0.9 + L.t * 9, r = 3 + (i % 3);
      const x = Math.round(cx + Math.cos(a) * 8), y = Math.round(by - 10 + Math.sin(a * 1.3) * 5);
      ctx.fillStyle = C.ink; ctx.fillRect(x - r - 1, y - r, 2 * r + 2, 2 * r); ctx.fillRect(x - r, y - r - 1, 2 * r, 2 * r + 2);
      ctx.fillStyle = i % 2 ? '#ffffff' : '#ebdfcd'; ctx.fillRect(x - r, y - r, 2 * r, 2 * r);
    }
    if (Math.floor(L.t * 8) % 2) { ctx.fillStyle = C.gold; ctx.fillRect(cx - 9, by - 20, 2, 2); ctx.fillRect(cx + 8, by - 16, 2, 2); }
  }
  const climberFall = (c, X, Y) => {
    c.fillStyle = C.ink; c.fillRect(X + 4, Y + 10, 26, 3); c.fillStyle = '#efb87a'; c.fillRect(X + 5, Y + 11, 24, 1);
    for (const lx of [4, 28]) { c.fillStyle = C.ink; c.fillRect(X + lx, Y + 10, 3, 34); c.fillStyle = '#d2925a'; c.fillRect(X + lx + 1, Y + 11, 1, 33); }
    for (let yy = 18; yy < 44; yy += 6) { c.fillStyle = '#965a36'; c.fillRect(X + 6, Y + yy, 22, 1); }
    c.fillStyle = C.ink; c.fillRect(X + 30, Y + 12, 4, 4); c.fillStyle = '#ffe272';
    for (let k = 0; k < 14; k++) c.fillRect(X + 31 + k, Y + 13 + k * 2, 3, 2);
  };
  const sandFall = (c, X, Y) => {
    c.fillStyle = '#703f2a'; c.fillRect(X, Y + 2, 48, 46); c.fillStyle = '#f6dc9c'; c.fillRect(X + 3, Y + 5, 42, 40);
    c.fillStyle = '#e6c078'; for (let i = 0; i < 18; i++) c.fillRect(X + 4 + ((i * 17) % 38), Y + 6 + ((i * 11) % 36), 1, 1);
    c.fillStyle = '#dc4c44'; c.fillRect(X + 34, Y + 32, 5, 5);
  };
  const hoopFall = (c, X, Y) => {
    c.fillStyle = C.ink; c.fillRect(X + 9, Y + 8, 3, 36); c.fillStyle = '#85737a'; c.fillRect(X + 10, Y + 9, 1, 35);
    c.fillStyle = C.ink; c.fillRect(X + 2, Y, 16, 11); c.fillStyle = '#fff'; c.fillRect(X + 3, Y + 1, 14, 9); c.fillStyle = '#dc4c44'; c.fillRect(X + 7, Y + 4, 6, 4);
    c.fillStyle = '#f07c38'; c.fillRect(X + 5, Y + 14, 10, 2); c.fillStyle = '#fff'; c.fillRect(X + 6, Y + 16, 1, 4); c.fillRect(X + 9, Y + 16, 1, 4); c.fillRect(X + 13, Y + 16, 1, 4);
  };

  // marken: planer och kritmålningar (egna, enkla pixlar – inga bilder behövs)
  const GROUND = {
    football(c, o) {
      const X = o.x * T, Y = o.y * T, Wd = o.fw * T, Hd = o.fh * T;
      c.fillStyle = '#306a40'; c.fillRect(X - 1, Y - 1, Wd + 2, Hd + 2); c.fillStyle = '#5fb244'; c.fillRect(X, Y, Wd, Hd);
      c.fillStyle = '#6cc04e'; for (let i = 0; i < o.fw; i += 2) c.fillRect(X + i * T, Y, T, Hd);
      c.fillStyle = '#fbf3e4';
      c.fillRect(X + 1, Y + 1, Wd - 2, 1); c.fillRect(X + 1, Y + Hd - 2, Wd - 2, 1); c.fillRect(X + 1, Y + 1, 1, Hd - 2); c.fillRect(X + Wd - 2, Y + 1, 1, Hd - 2);
      c.fillRect(X + (Wd >> 1), Y + 1, 1, Hd - 2);
      for (let a = 0; a < 24; a++) { const ang = a / 24 * Math.PI * 2; c.fillRect(Math.round(X + Wd / 2 + Math.cos(ang) * 10), Math.round(Y + Hd / 2 + Math.sin(ang) * 8), 1, 1); }
      for (const [gx, d] of [[X + 1, 1], [X + Wd - 2, -1]]) { c.fillRect(Math.min(gx, gx + d * 12), Y + Hd / 2 - 14, 12, 1); c.fillRect(Math.min(gx, gx + d * 12), Y + Hd / 2 + 14, 12, 1); c.fillRect(gx + d * 12, Y + Hd / 2 - 14, 1, 29); }
    },
    king(c, o) {
      const X = o.x * T + 2, Y = o.y * T + 2, S0 = o.fw * T - 4;
      c.fillStyle = '#85737a'; c.fillRect(X - 1, Y - 1, S0 + 2, S0 + 2); c.fillStyle = '#b9aca2'; c.fillRect(X, Y, S0, S0);
      c.fillStyle = '#fbf3e4'; c.fillRect(X, Y, S0, 1); c.fillRect(X, Y + S0 - 1, S0, 1); c.fillRect(X, Y, 1, S0); c.fillRect(X + S0 - 1, Y, 1, S0);
      c.fillRect(X + (S0 >> 1), Y, 1, S0); c.fillRect(X, Y + (S0 >> 1), S0, 1);
      text(c, 'K', X + 4, Y + 4, { color: '#ffe272' }); text(c, '2', X + S0 - 8, Y + 4, { color: '#fbf3e4' }); text(c, '3', X + 4, Y + S0 - 9, { color: '#fbf3e4' }); text(c, '4', X + S0 - 8, Y + S0 - 9, { color: '#fbf3e4' });
    },
    hopscotch(c, o) {
      const X = o.x * T, Y = o.y * T;
      c.fillStyle = '#b9aca2'; c.fillRect(X + 13, Y + 4, 22, 76);
      const box = (x, y, wd, ht, n, col) => { c.fillStyle = '#fbf3e4'; c.fillRect(X + x, Y + y, wd, 1); c.fillRect(X + x, Y + y + ht - 1, wd, 1); c.fillRect(X + x, Y + y, 1, ht); c.fillRect(X + x + wd - 1, Y + y, 1, ht); text(c, String(n), X + x + (wd >> 1) - 1, Y + y + 3, { color: col }); };
      box(19, 63, 10, 11, 1, '#f08eaa'); box(14, 52, 10, 11, 2, '#ffe272'); box(24, 52, 10, 11, 3, '#58a2e4'); box(19, 41, 10, 11, 4, '#6cc04e');
      box(14, 30, 10, 11, 5, '#f08eaa'); box(24, 30, 10, 11, 6, '#ffe272'); box(19, 19, 10, 11, 7, '#58a2e4');
      c.fillStyle = '#fbf3e4'; for (let a = 0; a <= 12; a++) { const ang = Math.PI + a / 12 * Math.PI; c.fillRect(Math.round(X + 24 + Math.cos(ang) * 7), Math.round(Y + 19 + Math.sin(ang) * 9), 1, 1); }
      c.fillStyle = '#ffe272'; c.fillRect(X + 23, Y + 12, 2, 2);
    },
    jumprope(c, o) {
      const X = o.x * T, Y = o.y * T;
      c.fillStyle = '#b9aca2'; c.fillRect(X + 2, Y + 18, o.fw * T - 4, 12);
      c.fillStyle = '#fbf3e4'; for (let a = 0; a < 20; a++) { const ang = a / 20 * Math.PI * 2; c.fillRect(Math.round(X + 24 + Math.cos(ang) * 6), Math.round(Y + 25 + Math.sin(ang) * 3), 1, 1); }
    },
    basket(c, o) {
      const X = o.x * T, Y = o.y * T;
      c.fillStyle = '#85737a'; c.fillRect(X, Y + 8, o.fw * T, o.fh * T - 8); c.fillStyle = '#a99c94'; c.fillRect(X + 1, Y + 9, o.fw * T - 2, o.fh * T - 10);
      c.fillStyle = '#fbf3e4'; c.fillRect(X + 14, Y + 12, 1, 22); c.fillRect(X + 33, Y + 12, 1, 22); c.fillRect(X + 14, Y + 34, 20, 1);
      for (let a = 0; a <= 12; a++) { const ang = a / 12 * Math.PI; c.fillRect(Math.round(X + 24 + Math.cos(ang) * 10), Math.round(Y + 34 + Math.sin(ang) * 7), 1, 1); }
    },
    swings(c, o) { woodChips(c, o.x * T, o.y * T + 6, o.fw * T, o.fh * T - 6); },
    climber(c, o) { woodChips(c, o.x * T - 2, o.y * T + 4, o.fw * T + 4, o.fh * T - 4); },
    sandbox() { /* ramen är bilden */ },
  };
  function woodChips(c, X, Y, Wd, Hd) {
    c.fillStyle = '#703f2a'; c.fillRect(X, Y - 1, Wd, Hd + 2); c.fillRect(X - 1, Y, Wd + 2, Hd);
    c.fillStyle = '#d2925a'; c.fillRect(X + 1, Y, Wd - 2, Hd); c.fillRect(X, Y + 1, Wd, Hd - 2);
    c.fillStyle = '#efb87a'; for (let i = 0; i < Wd * Hd / 14; i++) c.fillRect(X + 1 + ((i * 37) % (Wd - 2)), Y + 1 + ((i * 23) % (Hd - 2)), 2, 1);
    c.fillStyle = '#965a36'; for (let i = 0; i < Wd * Hd / 30; i++) c.fillRect(X + 1 + ((i * 53) % (Wd - 2)), Y + 1 + ((i * 29) % (Hd - 2)), 1, 1);
  }

  return { update, arrive, cured, bell, clear, ground, depth, top, bubbles, say, icon, L, fight: tryFight };
}
export { inBuilding };
