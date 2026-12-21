// Mitt i terminen: önskemål och händelser, så att det finns saker att bestämma och bygga även när skolan står klar.
//  - Önskemål (S.wish): elever eller lärare önskar sig något (en lekplats, en automat, en jordglob i klassrummet, ett
//    klassrum till …). Tre skoldagar på sig. Uppfyllt: pengar, rykte och glada elever. Missat: lite sämre rykte.
//  - Händelser (sim.events.card): ungefär en gång per skoldag ett kort med två val (studiebesök, föräldramöte,
//    skolinspektion, snöfall, sjuk lärare, snuva som går runt, disco, kurs för en lärare …). Spelet pausar medan kortet visas.
// Allt som ska sparas ligger i S (wish, ev, insp, snow, sub, sanit). Texterna är svenska nycklar som översätts vid visning.
import { YARD, DECOR, ROOMS, ROLES, DAY_START, MENYER, MENY_ORDER } from './data.js';
import { roomsOf, findYardSpot, placeYard } from './world.js';
import { julAktiv } from './jul.js';
import { vinterHar } from './vinter.js';

const rnd = Math.random;
const pick = (a) => a[Math.floor(rnd() * a.length)];
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

export function makeEvents(sim) {
  const S = sim.S, w = sim.w, L = sim.L;
  const E = { card: null };
  const T = (s, ...v) => sim.T(s, ...v);
  const kids = () => S.students;
  const happyAll = (n) => { for (const st of kids()) st.happy = clamp(st.happy + n, 0, 100); };
  const rep = (n) => { S.rep = clamp(S.rep + n, 0, 100); };
  const cash = (n) => { S.cash += n; };
  const classes = () => roomsOf(w, 'class').filter((r) => S.staff.some((p) => p.room === r.id && p.role === 'teacher'));
  const teacherOf = (r) => S.staff.find((p) => p.room === r.id && p.role === 'teacher');
  const decoCount = (key, room = null) => [...w.objs.values()].filter((o) => o.deco === key && (room === null || o.room === room)).length;
  const cheer = () => {   // eleverna jublar
    const ag = [...sim.agents.values()].filter((a) => a.kind === 's' && !a.hide);
    for (let i = 0; i < Math.min(5, ag.length); i++) { const a = pick(ag); sim.life?.say(a, pick(['Jaa!', 'Tack!', 'Yes!']), { force: true }); sim.life?.icon(a, 'e_heart'); }
  };

  // ---------- önskemål ----------
  function wishPool() {
    const out = [];
    const has = (t) => roomsOf(w, t).length > 0;
    const yardsNow = new Set([...w.objs.values()].filter((o) => o.yard).map((o) => o.yard));
    for (const k of Object.keys(YARD)) if (!yardsNow.has(k)) out.push({ kind: 'yard', key: k, t: 'Eleverna önskar sig {0} på skolgården', v: [YARD[k].name], go: 'build', pay: Math.round(YARD[k].price * 0.5) + 150 });
    for (const k of ['vending', 'water_fountain', 'bench', 'plant', 'beanbag']) out.push({ kind: 'deco', key: k, base: decoCount(k), t: 'Eleverna önskar sig: {0}', v: [DECOR[k].name], go: 'decor', pay: Math.round(DECOR[k].price * 0.6) + 120 });
    for (const r of classes()) {
      const tch = teacherOf(r);
      for (const k of ['globe', 'bookshelf_tall', 'plant', 'floor_lamp']) out.push({ kind: 'deco', key: k, room: r.id, base: decoCount(k, r.id), t: 'Klassen hos {0} önskar sig: {1} i klassrummet', v: [tch.name.split(' ')[0], DECOR[k].name], go: 'decor', pay: Math.round(DECOR[k].price * 0.6) + 120 });
      out.push({ kind: 'desks', room: r.id, base: sim.deskCount(r), t: 'Fler vill gå i klassen hos {0}: köp två elevbänkar', v: [tch.name.split(' ')[0]], go: 'decor', pay: 300 });
    }
    for (const t0 of ['staff', 'cafe', 'library']) if (L.rooms.includes(t0) && !has(t0)) out.push({ kind: 'room', key: t0, t: t0 === 'staff' ? 'Lärarna önskar sig: {0}' : 'Eleverna önskar sig: {0}', v: [ROOMS[t0].name], go: 'build', pay: 500 });
    if (classes().length >= 1) out.push({ kind: 'class', base: roomsOf(w, 'class').length, t: 'Fler familjer vill börja hos er: bygg ett klassrum till', v: [], go: 'build', pay: 700 });
    return out;
  }
  function wishDone(wi) {
    if (wi.kind === 'yard') return [...w.objs.values()].some((o) => o.yard === wi.key);
    if (wi.kind === 'deco') return decoCount(wi.key, wi.room ?? null) > wi.base;
    if (wi.kind === 'desks') { const r = w.rooms.get(wi.room); return !r || sim.deskCount(r) >= wi.base + 2; }
    if (wi.kind === 'room') return roomsOf(w, wi.key).length > 0;
    if (wi.kind === 'class') return roomsOf(w, 'class').length > wi.base;
    return false;
  }
  function newWish() {
    const pool = wishPool().filter((p) => !(S.wishSeen || []).includes(p.kind + (p.key || '') + (p.room || '')) && !wishDone(p));
    if (!pool.length) return;
    const wi = pick(pool);
    wi.until = S.day + 2;   // i dag + två dagar till
    S.wish = wi;
    (S.wishSeen ||= []).push(wi.kind + (wi.key || '') + (wi.room || '')); if (S.wishSeen.length > 8) S.wishSeen.shift();
    sim.say(T('Ny önskan: {0}', T(wi.t, ...wi.v.map((x) => T(x)))), 'good');
    sim.hooks.sound?.('open');
  }
  function checkWish() {
    const wi = S.wish; if (!wi) return;
    if (wishDone(wi)) {
      S.wish = null; cash(wi.pay); rep(2); happyAll(4); cheer();
      sim.hooks.sound?.('coin');
      sim.hooks.onToast?.(T('Önskan uppfylld! +{0} kr och +2 rykte', wi.pay));
      S.stats.wishes = (S.stats.wishes || 0) + 1;
    }
  }
  E.wishText = () => (S.wish ? T(S.wish.t, ...S.wish.v.map((x) => T(x))) : null);
  // kort form till HUD:ens rosa lapp (apprapporten 17 dec, m14): «Önskan: Hopprep» + ikon
  E.wishShort = () => {
    const wi = S.wish; if (!wi) return null;
    const name = wi.kind === 'desks' ? T('Elevbänkar') : wi.kind === 'class' ? T('Klassrum') : T(wi.v[wi.v.length - 1]);
    const ic = wi.kind === 'yard' ? 'smile' : wi.kind === 'room' ? (ROOMS[wi.key]?.icon || 'hammer') : wi.kind === 'class' ? 'room_class' : wi.kind === 'desks' ? 'student' : 'heart';
    return { txt: T('Önskan: {0}', name), icon: ic };
  };
  E.wishDays = () => (S.wish ? Math.max(0, S.wish.until - S.day) + 1 : 0);

  // ---------- händelser med val ----------
  // varje händelse: ok() om den passar nu, make() → { title, text, v, opts: [{ label, sub, run() → resultattext }] }
  const EVENTS = {
    museum: { ok: () => classes().length && S.cash >= 400, make() {
      const r = pick(classes()), tch = teacherOf(r).name.split(' ')[0];
      return { title: 'Studiebesök', text: 'Muséet bjuder in klassen hos {0}. Bussen kostar 400 kr.', v: [tch], opts: [
        { label: 'Åk!', sub: '-400 kr · +kunskap · +trivsel', run() { cash(-400); for (const st of kids()) if (st.cls === r.id) { st.know = Math.min(100, st.know + 3); st.happy = clamp(st.happy + 8, 0, 100); } return T('Klassen hos {0} kom hem full av dinosaurier!', tch); } },
        { label: 'Tacka nej', sub: '', run() { return null; } }] };
    } },
    homework: { ok: () => kids().length > 3, make() { return { title: 'Föräldramöte', text: 'Föräldrarna vill att eleverna får mer läxor.', v: [], opts: [
      { label: 'Mer läxor', sub: '+kunskap · -trivsel', run() { for (const st of kids()) { st.know = Math.min(100, st.know + 2); st.happy = clamp(st.happy - 6, 0, 100); } return T('Suck … men betygen blir bättre.'); } },
      { label: 'Mer rast', sub: '+trivsel', run() { happyAll(6); return T('Eleverna jublar!'); } }] }; } },
    inspection: { ok: () => S.insp == null && kids().length > 3, make() { return { title: 'Skolinspektionen', text: 'Skolinspektionen kommer på besök i morgon. Se till att det är rent och lugnt!', v: [], opts: [
      { label: 'Vi är redo!', sub: '+rykte om skolan är fin', run() { S.insp = S.day + 1; return null; } }] }; } },
    snow: { ok: () => S.snow !== S.day, make() { return { title: 'Snöfall!', text: 'Det har snöat i natt. Får eleverna ha snöbollskrig på rasten?', v: [], opts: [
      { label: 'Ja, snöbollskrig!', sub: '+trivsel · fler bråk', run() { S.snow = S.day; happyAll(8); return T('Snöbollar överallt!'); } },
      { label: 'Nej, bygg snögubbar', sub: '+lite trivsel', run() { S.snow = S.day; S.snowCalm = S.day; happyAll(3); return null; } }] }; } },
    sick: { ok: () => classes().length > 0, make() {
      const r = pick(classes()), tch = teacherOf(r);
      return { title: 'Sjuk lärare', text: '{0} är förkyld i dag. Vill ni ta in en vikarie för 150 kr?', v: [tch.name.split(' ')[0]], opts: [
        { label: 'Ta in en vikarie', sub: '-150 kr', run() { cash(-150); return null; } },
        { label: 'Klassen läser själv', sub: 'halv lärtakt i dag', run() { S.sub = { day: S.day, room: r.id }; return null; } }] };
    } },
    cold: { ok: () => kids().length > 4 && L.conds.includes('sniffles'), make() { return { title: 'Snuvan går runt', text: 'Flera elever snörvlar. Köp handsprit till alla klassrum för 200 kr?', v: [], opts: [
      { label: 'Köp handsprit', sub: '-200 kr · ingen snuva på tre dagar', run() { cash(-200); S.sanit = S.day + 3; return null; } },
      { label: 'Det går över', sub: 'några blir snuviga', run() { const ok = kids().filter((st) => !st.cond && !st.absent); for (let i = 0; i < 3 && ok.length; i++) sim.giveCondition(ok.splice(Math.floor(rnd() * ok.length), 1)[0], 'sniffles'); return T('Atjoo!'); } }] }; } },
    bakery: { ok: () => true, make() { return { title: 'Sponsor', text: 'Bageriet vill ge skolan 600 kr om de får sätta upp en reklamskylt.', v: [], opts: [
      { label: 'Ja tack', sub: '+600 kr · -1 rykte', run() { cash(600); rep(-1); return null; } },
      { label: 'Nej tack', sub: '+1 rykte', run() { rep(1); return null; } }] }; } },
    disco: { ok: () => kids().length > 4 && S.cash >= 300, make() { return { title: 'Disco!', text: 'Eleverna vill ha disco i korridoren efter skolan.', v: [], opts: [
      { label: 'Ordna disco', sub: '-300 kr · ++trivsel · skräp', run() { cash(-300); happyAll(12); for (let i = 0; i < 4; i++) { const p = sim.randomFloor?.(); if (p) sim.dropLitter(p[0], p[1]); } return T('Discot var en succé!'); } },
      { label: 'Inte nu', sub: '-trivsel', run() { happyAll(-3); return null; } }] }; } },
    photo: { ok: () => kids().length > 3 && S.cash >= 250, make() { return { title: 'Skolfoto', text: 'Skolfotografen är här. Klassfoton för 250 kr?', v: [], opts: [
      { label: 'Ja, säg omelett!', sub: '-250 kr · +3 rykte', run() { cash(-250); rep(3); return null; } },
      { label: 'Nästa år', sub: '', run() { return null; } }] }; } },
    gift: { ok: () => S.day > 4, make() { const n = 300 + Math.round(rnd() * 5) * 100; return { title: 'En gåva', text: 'En gammal elev skänker {0} kr till skolan. Tack!', v: [n], opts: [
      { label: 'Tack!', sub: '+' + n + ' kr', run() { cash(n); return null; } }] }; } },
    talent: { ok: () => kids().length > 5 && S.cash >= 350, make() { return { title: 'Talangshow', text: 'Eleverna vill ha talangshow. Hyra ljud och ljus för 350 kr?', v: [], opts: [
      { label: 'Kör!', sub: '-350 kr · +trivsel · +2 rykte', run() { cash(-350); happyAll(10); rep(2); return T('Applåder!'); } },
      { label: 'Inte i år', sub: '', run() { return null; } }] }; } },
    course: { ok: () => S.cash >= 500 && S.staff.some((p) => p.role === 'teacher' && p.skill < 5), make() {
      const p = pick(S.staff.filter((q) => q.role === 'teacher' && q.skill < 5));
      return { title: 'Lärarkurs', text: '{0} vill gå en kurs i bättre undervisning för 500 kr.', v: [p.name.split(' ')[0]], opts: [
        { label: 'Skicka på kurs', sub: '-500 kr · +1 stjärna · högre lön', run() { cash(-500); p.skill++; p.salary += ROLES.teacher.per; return T('{0} är nu ännu bättre!', p.name.split(' ')[0]); } },
        { label: 'Inte nu', sub: '', run() { return null; } }] };
    } },
    sports: { ok: () => sim.yards().length >= 2 && S.cash >= 200, make() { return { title: 'Idrottsdag', text: 'Idrottsdag på skolgården! Bjuda in föräldrarna med saft och bullar för 200 kr?', v: [], opts: [
      { label: 'Ja!', sub: '-200 kr · +3 rykte · +trivsel', run() { cash(-200); rep(3); happyAll(6); return null; } },
      { label: 'Bara eleverna', sub: '+trivsel', run() { happyAll(3); return null; } }] }; } },
    // julavslutningen (js/jul.js): två kort per sparfil och jul, luciatåget först
    lucia: { ok: () => false, make() { return { title: 'Luciatåg', text: 'Eleverna har övat på luciatåget. Bjuda in föräldrarna på lussekatter och pepparkakor för 300 kr?', v: [], opts: [
      { label: 'Ja, bjud in alla', sub: '-300 kr · +3 rykte · +trivsel', run() { cash(-300); rep(3); happyAll(8); return T('Sankta Lucia!'); } },
      { label: 'Bara eleverna', sub: '+trivsel', run() { happyAll(4); return null; } }] }; } },
    julavslutning: { ok: () => false, make() { return { title: 'Julavslutning', text: 'Sista dagen före jullovet. Ge personalen en julklapp och dansa kring granen för 400 kr?', v: [], opts: [
      { label: 'God jul!', sub: '-400 kr · +2 rykte · personalen piggnar till', run() { cash(-400); rep(2); happyAll(6); for (const p of S.staff) p.energy = 1; return T('God jul och gott nytt år!'); } },
      { label: 'Bara en julsång', sub: '+trivsel', run() { happyAll(3); return null; } }] }; } },
    // Vintersportveckan (js/vinter.js): två kort per sparfil och vinter, skridskotävlingen först
    skridsko: { ok: () => false, make() { return { title: 'Skridskotävling', text: 'Isbanan på skolgården är spolad. Ordna en skridskotävling med medaljer till de snabbaste för 300 kr?', v: [], opts: [
      { label: 'Ja, på era platser!', sub: '-300 kr · +2 rykte · +trivsel', run() { cash(-300); rep(2); happyAll(8); return T('Guld på isen!'); } },
      { label: 'Bara fri åkning', sub: '+trivsel', run() { happyAll(3); return null; } }] }; } },
    snoborg: { ok: () => false, make() { return { title: 'Snöborgar', text: 'Klasserna vill bygga snöborgar på rasten. Bjuda alla på varm choklad efteråt för 200 kr?', v: [], opts: [
      { label: 'Varm choklad till alla', sub: '-200 kr · +1 rykte · +trivsel', run() { cash(-200); rep(1); happyAll(7); return T('Mmm, varm choklad!'); } },
      { label: 'Bara snöborgarna', sub: '+trivsel', run() { happyAll(3); return null; } }] }; } },
    dog: { ok: () => true, make() { return { title: 'En hund!', text: 'En glad hund har sprungit in på skolgården.', v: [], opts: [
      { label: 'Ring ägaren', sub: '+1 rykte', run() { rep(1); return null; } },
      { label: 'Låt eleverna klappa den', sub: '+trivsel', run() { happyAll(5); return T('Voff!'); } }] }; } },
  };
  function julKort() {
    if (!julAktiv()) return null;
    const d = new Date(), ar = d.getMonth() === 0 ? d.getFullYear() - 1 : d.getFullYear();
    if (!S.julKort || S.julKort.ar !== ar) S.julKort = { ar, sett: [] };
    const id = ['lucia', 'julavslutning'].find((k) => !S.julKort.sett.includes(k));
    if (id) S.julKort.sett.push(id);
    return id || null;
  }
  function vinterKort() {
    if (!vinterHar(sim)) return null;
    const ar = new Date().getFullYear();
    if (!S.vinterKort || S.vinterKort.ar !== ar) S.vinterKort = { ar, sett: [] };
    const id = ['skridsko', 'snoborg'].find((k) => !S.vinterKort.sett.includes(k));
    if (id) S.vinterKort.sett.push(id);
    return id || null;
  }
  function showEvent() {
    const jid = julKort() || vinterKort();
    if (jid) { const c = EVENTS[jid].make(); E.card = { id: jid, ...c, wasPaused: sim.paused }; sim.paused = true; sim.hooks.sound?.('open'); return; }
    const ids = Object.keys(EVENTS).filter((k) => !(S.evSeen || []).includes(k) && EVENTS[k].ok());
    if (!ids.length) return;
    const id = pick(ids);
    (S.evSeen ||= []).push(id);
    const c = EVENTS[id].make();
    E.card = { id, ...c, wasPaused: sim.paused };
    sim.paused = true;
    sim.hooks.sound?.('open');
  }
  E.choose = (i) => {
    const c = E.card; if (!c) return;
    const res = c.opts[i]?.run?.();
    sim.paused = c.wasPaused; E.card = null;
    if (res) sim.hooks.onToast?.(res);
    if (c.id === 'rad' && S.rad && S.rad.i < S.rad.ko.length - 1) { E.card = { wasPaused: c.wasPaused }; visaRad(S.rad.i + 1); }   // nästa förslag
  };

  // ---------- varje steg och varje morgon ----------
  let acc = 0;
  E.tick = (dt) => {
    acc += dt; if (acc < 0.5) return; acc = 0;
    if (S.phase !== 'day' || E.card) return;
    if (S.rad?.term !== S.term && S.termDay >= 2 && (S.term > 1 || S.level > 0) && S.min >= DAY_START + 90 && S.min < 13 * 60 && !S.fritt) { E.visaRad(); return; }
    if (S.menyVecka !== vecka() && roomsOf(w, 'cafe').length && S.min >= DAY_START + 20 && S.min < 11 * 60) { S.menyVecka = vecka(); E.visaMeny(); return; }
    checkWish();
    // händelsen för i dag
    if (S.evAt && S.min >= S.evAt && S.evDay !== S.day) { S.evDay = S.day; S.evAt = 0; showEvent(); }
    // skolinspektionen vid lunch
    if (S.insp && S.insp <= S.day && S.min >= 12 * 60) {
      S.insp = null;
      const n = Math.max(1, kids().length), clean = w.litter.size <= Math.max(2, n / 8), calm = kids().filter((st) => sim.unruly(st)).length <= n * 0.15;
      if (clean && calm) { rep(4); cash(300); sim.hooks.onToast?.(T('Inspektionen: Mycket bra skola! +4 rykte och 300 kr')); }
      else { rep(-3); sim.hooks.onToast?.(T('Inspektionen: {0}. -3 rykte', T(!clean ? 'För mycket skräp' : 'För stökigt'))); }
    }
  };
  // Skolmaten (s104): veckans meny väljs första skoldagen varje vecka, när det finns en matsal
  const vecka = () => Math.floor((S.day - 1) / 5);
  function menyKort() {
    return { title: 'Veckans skolmat', text: 'Vad ska matsalen servera den här veckan? Godare mat ger gladare elever men kostar mer.', v: [], opts: MENY_ORDER.map((id) => {
      const m = MENYER[id];
      const sub = [m.kr ? T('{0} kr per elev och dag', m.kr) : T('Ingen extra kostnad'), m.happy ? T('+{0} trivsel', m.happy) : null, m.learn ? T('+lärande') : null].filter(Boolean).join(' · ');
      return { label: m.name, sub, run() { S.meny = id; S.menyVecka = vecka(); return T('Veckans meny: {0}', T(m.name)); } };
    }) };
  }
  // Elevrådet (apprapporten 21 dec, s105): andra skoldagen varje termin kommer elevrådet med tre förslag, ett kort i taget.
  // Ja kostar ibland pengar och ger trivsel, rykte eller lärtakt resten av terminen. Nej kostar inget.
  // happy/learn gäller terminen ut (sim.radTrivsel/radLar), rep och nu (trivsel i dag) direkt.
  const RAD = {
    rast: { name: 'Längre rast', text: 'Elevrådet vill ha fem minuter längre rast. Det blir lite mindre tid till lektionerna.', kr: 0, happy: 6, learn: -0.04, rep: 1 },
    frukt: { name: 'Fruktstund', text: 'Elevrådet vill ha frukt på förmiddagen varje dag.', kr: 400, happy: 4, rep: 1 },
    lekplats: { name: 'Ny lekplats', text: 'Elevrådet önskar sig en ny lekplats på skolgården: {0}.', kr: -1, rep: 2, nu: 5 },
    disco: { name: 'Skoldisco', text: 'Elevrådet vill ordna ett disco i matsalen på fredag.', kr: 500, rep: 2, nu: 10 },
    mobil: { name: 'Mobilfri skola', text: 'Elevrådet föreslår att mobilerna ligger i skåpet hela dagen.', kr: 0, happy: -2, learn: 0.05, rep: 2 },
    pyjamas: { name: 'Pyjamasdag', text: 'Elevrådet vill ha en pyjamasdag. Alla kommer i pyjamas, lärarna också!', kr: 0, rep: 1, nu: 6 },
    kompis: { name: 'Kompisbänk', text: 'Elevrådet vill ha en kompisbänk på gården där den som är ensam kan sätta sig.', kr: 250, happy: 3, rep: 2 },
    tavling: { name: 'Klasstävling', text: 'Elevrådet vill ha en tävling om vilken klass som läser flest böcker.', kr: 300, learn: 0.04, rep: 1 },
  };
  const radIdag = () => S.rad && S.rad.term === S.term && S.rad.day === S.day;
  const nyLekplats = () => {   // en lekplats som skolan inte har än, den roligaste som får plats
    const har = new Set(sim.yards().map((o) => o.yard));
    const k = Object.keys(YARD).filter((key) => !har.has(key)).sort((a, b) => YARD[b].fun - YARD[a].fun)
      .find((key) => YARD[key].price <= 900 && findYardSpot(w, key, w.ex, w.by + w.bh + 4));
    return k || null;
  };
  function radKort(i) {
    const id = S.rad.ko[i], f = RAD[id], lek = id === 'lekplats' ? S.rad.lek : null;
    const kr = id === 'lekplats' ? YARD[lek].price : f.kr;
    const delar = [kr ? T('-{0} kr', kr) : null, f.rep ? T('+{0} rykte', f.rep) : null, f.happy > 0 || f.nu ? T('+trivsel') : f.happy < 0 ? T('-trivsel') : null, f.learn > 0 ? T('+lärande') : f.learn < 0 ? T('-lärande') : null].filter(Boolean);
    return { id: 'rad', title: T('Elevrådet ({0} av 3)', i + 1), text: f.text, v: lek ? [T(YARD[lek].name)] : [], opts: [
      { label: T('Ja: {0}', T(f.name)), sub: delar.join(' · '), run() {
        if (kr && S.cash < kr) return T('Det finns inte {0} kr i kassan', kr);
        if (kr) cash(-kr);
        if (f.rep) rep(f.rep);
        if (f.nu) happyAll(f.nu);
        if (lek) { const p = findYardSpot(w, lek, w.ex, w.by + w.bh + 4); if (p && placeYard(w, lek, p[0], p[1])) sim.afterBuild(); }
        S.rad.ja.push(id); sim.hooks.sound?.('buy');
        return T('Elevrådet jublar: {0}!', T(f.name));
      } },
      { label: T('Nej tack'), sub: T('Inget händer'), run() { return null; } }] };
  }
  function visaRad(i) { S.rad.i = i; E.card = { ...radKort(i), wasPaused: E.card?.wasPaused ?? sim.paused }; sim.paused = true; sim.hooks.sound?.('open'); }
  E.radTrivsel = () => (S.rad?.term === S.term ? S.rad.ja.reduce((s, id) => s + (RAD[id]?.happy || 0), 0) : 0);
  E.radLar = () => (S.rad?.term === S.term ? S.rad.ja.reduce((s, id) => s + (RAD[id]?.learn || 0), 0) : 0);
  E.visaRad = () => {   // för proven och tick
    if (E.card) return;
    const lek = nyLekplats();
    const pool = Object.keys(RAD).filter((k) => k !== 'lekplats' || lek).sort(() => rnd() - 0.5);
    if (lek && !pool.slice(0, 3).includes('lekplats') && rnd() < 0.6) pool.unshift('lekplats');
    S.rad = { term: S.term, day: S.day, ko: pool.slice(0, 3), ja: [], lek, i: 0 };
    visaRad(0);
  };
  E.visaMeny = () => { if (E.card) return; E.card = { id: 'meny', ...menyKort(), wasPaused: sim.paused }; sim.paused = true; sim.hooks.sound?.('open'); };
  E.dayStart = () => {
    if (S.wish && S.day > S.wish.until) { sim.say(T('Önskan hann inte uppfyllas: {0}', E.wishText()), 'bad'); S.wish = null; rep(-1); happyAll(-2); }
    if (!S.wish && S.day >= 3 && rnd() < 0.6) newWish();
    // en händelse om dagen (inte de första dagarna, då spelaren lär sig bygga)
    // apprapporten 17 dec (m15): 21 kort på 24 dagar var för många – nu varannan dag, och samma kort kommer inte två gånger samma termin
    if (S.evTerm !== S.term) { S.evTerm = S.term; S.evSeen = []; }
    S.evAt = S.day >= 3 && (S.day - 3) % 2 === 0 && classes().length ? DAY_START + 60 + Math.floor(rnd() * 300) : 0;
  };
  // påverkan på simuleringen
  E.learnMul = (r) => (S.sub && S.sub.day === S.day && S.sub.room === r.id ? 0.5 : 1);
  E.blockSniffles = () => S.sanit && S.day < S.sanit;
  E.snowy = () => S.snow === S.day;
  E.newWish = newWish; E.show = showEvent;   // för proven
  E.snowFights = () => S.snow === S.day && S.snowCalm !== S.day;
  E.snobollar = () => E.snowFights() || (vinterHar(sim) && S.snowCalm !== S.day);   // Vintersportveckan: snöbollar på varje rast
  return E;
}
