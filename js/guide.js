// Guiden första gången (grundregel 1c, Carl 15 dec: «bättre att göra för att ta dig framåt i tutorialen»).
// Spelaren bygger sitt första klassrum och anställer sin första lärare med de riktiga knapparna:
//  - Ett steg som pekar på en knapp går vidare först när spelaren trycker på just den. Resten av skärmen tonas
//    ned och tar inte emot tryck. Knappen lyser och en pil pekar på den.
//  - Steg som bara förklarar något har «Nästa». «Hoppa över» finns alltid.
//  - Guiden bjuder på pengar om de inte räcker, så att ett steg aldrig fastnar.
//  - Den visas första gången man startar Ekbacka, och kan öppnas igen från Inställningar («Visa guiden»).
// game.js skriver var knapparna ligger i game.rects (bar:<id>, build:<typ>, buildok, hire:<roll>, note) varje bildruta.
import { ui, text, tw, para, wrap, button, chalkPanel, C } from './ui.js';
import { t } from './i18n.js';
import { play } from './sound.js';

const KEY = 'schooltycoon.guide';
const rooms = (gm, type) => [...gm.sim.w.rooms.values()].filter((r) => r.type === type).length;
const teachers = (gm) => gm.sim.S.staff.filter((p) => p.role === 'teacher').length;

// steg: txt, mal (rektangel i game.rects som ska tryckas), klar(gm, bas), vakt(gm) = annars tillbaka till steget «till»
const STEPS = [
  { txt: 'Välkommen, rektor! Skolan är tom. Bygg ett klassrum och anställ en lärare, så kommer eleverna.', next: true },
  { txt: 'Tryck på Bygg.', mal: 'bar:build', klar: (gm) => gm.st.panel === 'build' },
  { txt: 'Tryck på Klassrum.', mal: 'build:class', klar: (gm) => gm.st.mode === 'build' && gm.st.ghost?.type === 'class', vakt: (gm) => gm.st.panel === 'build', till: 1 },
  {
    txt: 'Dra rutan dit du vill ha klassrummet och dra i hörnet för att göra det större. Tryck sedan på Bygg.', mal: 'buildok', fri: true,
    bas: (gm) => rooms(gm, 'class'), klar: (gm, b) => rooms(gm, 'class') > b, vakt: (gm) => gm.st.mode === 'build' && gm.st.ghost?.type === 'class', till: 1,
    bjud: (gm) => { const c = gm.st.ghost?.chk?.cost || 0; return c > gm.sim.S.cash ? c - gm.sim.S.cash + 500 : 0; },
  },
  { txt: 'Klassrummet behöver en lärare. Tryck på Personal.', fore2: (gm) => (gm.forstaKr ? t('Kommunen ger {0} kr för ditt första klassrum!', gm.forstaKr) + ' ' : ''), mal: 'bar:staff', klar: (gm) => gm.st.panel === 'staff' },
  {
    txt: 'Tryck på Anställ. Fler stjärnor betyder en skickligare lärare.', mal: 'hire:teacher', bas: teachers, klar: (gm, b) => teachers(gm) > b,
    vakt: (gm) => gm.st.panel === 'staff', till: 4, flik: 'teacher', bjud: (gm) => { const q = gm.sim.candidates('teacher')[0], c = q ? gm.sim.hireCost(q) : 0; return c > gm.sim.S.cash ? c - gm.sim.S.cash + 200 : 0; },
  },
  { txt: 'Den gula lappen visar alltid nästa steg. Tryck på den.', mal: 'note', fore: (gm) => { gm.st.panel = null; gm.noteTapped = false; }, klar: (gm) => gm.noteTapped },
  { txt: 'Bra jobbat! Eleverna kommer på morgonen. Guiden finns kvar i Inställningar.', next: true },
];

export function makeGuide(G) {
  const g = { on: false, i: 0, bas: 0, tm: 0 };
  g.seen = () => { try { return !!localStorage.getItem(KEY); } catch { return true; } };
  const mark = (v) => { try { localStorage.setItem(KEY, v); } catch { /* privat läge */ } };
  g.start = () => { g.on = true; g.tm = 0; go(0); G.st8('guide_start'); };
  g.skip = () => { g.on = false; mark('hoppad'); G.st8('guide_hoppad'); if (G.sim) G.sim.paused = false; };
  const done = () => { g.on = false; mark('klar'); G.st8('intro_klar'); if (G.sim) G.sim.paused = false; play('star'); };
  function go(i) {
    g.i = i;
    const s = STEPS[i], gm = G.game;
    if (gm) { s.fore?.(gm); g.bas = s.bas ? s.bas(gm) : 0; }
  }
  function next() { if (g.i + 1 >= STEPS.length) done(); else { play('tap'); go(g.i + 1); } }

  // varje bildruta, efter spelets egna knappar (blocken läggs sist och tar därför trycken först)
  g.draw = (c, gm, dt) => {
    if (!g.on || G.menus.open || gm.st.report || gm.st.star) return;
    g.tm += dt;
    const s = STEPS[g.i];
    if (!s.fri) gm.sim.paused = true;
    if (s.flik && gm.st.panel === 'staff') gm.st.tab = s.flik;
    if (s.klar && s.klar(gm, g.bas)) { next(); return; }
    if (s.vakt && !s.vakt(gm)) { go(s.till); return; }
    const gift = s.bjud?.(gm) || 0;
    if (gift > 0) { gm.sim.S.cash += Math.ceil(gift); gm.toast(t('Guiden bjuder på {0} kr', Math.ceil(gift))); }

    const W = ui.W, H = ui.H, r = s.mal ? gm.rects?.[s.mal] : null;
    // nedtoning med hål runt knappen; utanför hålet tas inga tryck emot
    if (!s.fri) {
      const [x, y, w, h] = r ? [r[0] - 2, r[1] - 2, r[2] + 4, r[3] + 4] : [0, 0, 0, 0];
      c.fillStyle = 'rgba(38,22,30,0.62)';
      const parts = r ? [[0, 0, W, y], [0, y + h, W, H - y - h], [0, y, x, h], [x + w, y, W - x - w, h]] : [[0, 0, W, H]];
      for (const [px, py, pw, ph] of parts) if (pw > 0 && ph > 0) { c.fillRect(px, py, pw, ph); ui.block(px, py, pw, ph); }
    }
    // knappen lyser och en pil studsar mot den
    let below = true;
    if (r) {
      const p = (Math.sin(g.tm * 6) + 1) / 2;
      c.strokeStyle = p > 0.5 ? C.gold : C.white; c.lineWidth = 1;
      c.strokeRect(r[0] - 1.5, r[1] - 1.5, r[2] + 3, r[3] + 3);
      c.strokeStyle = C.ink; c.strokeRect(r[0] - 2.5, r[1] - 2.5, r[2] + 5, r[3] + 5);
      below = r[1] + r[3] / 2 < H / 2;
      const ax = r[0] + (r[2] >> 1), bob = Math.round(p * 3);
      arrow(c, ax, below ? r[1] + r[3] + 3 + bob : r[1] - 3 - bob, below);
    }
    // tavlan med texten: på motsatt halva mot knappen; när man bygger står den till vänster, bredvid rutan man drar
    const bw = s.fri ? 150 :Math.min(250, W - 40), txt = (s.fore2?.(gm) || '') + t(s.txt), lines = wrap(txt, bw - 12, true);
    const bh = 10 + lines.length * 10 + 30;
    const bx = s.fri ? ui.safeL + 3 : (W - bw) >> 1;
    const by = s.fri ? 60 : r ? (below ? Math.min(H - bh - 30, r[1] + r[3] + 22) : Math.max(24, r[1] - bh - 22)) : (H - bh) >> 1;
    chalkPanel(c, bx, by, bw, bh);
    ui.block(bx, by, bw, bh);
    para(c, txt, bx + 6, by + 6, bw - 12, { big: true, color: C.chalk });
    // apprapporten 17 dec (u7): Nästa är stor och grön, Hoppa över en liten textlänk
    text(c, `${g.i + 1}/${STEPS.length}`, bx + 6, by + bh - 14, { color: C.chalkDim });
    const sl = t('Hoppa över'), sx = bx + 24, sw = tw(sl), sy = by + bh - 14;
    text(c, sl, sx, sy, { color: C.chalkDim }); c.fillStyle = C.chalkDim; c.fillRect(sx, sy + 6, sw, 1);
    ui.hit(sx - 4, by + bh - 24, sw + 8, 22, g.skip, { sound: 'click' });
    const nw = 86, nx = bx + bw - nw - 6, ny = by + bh - 28;
    g.rects = { skip: [sx - 4, by + bh - 24, sw + 8, 22], next: s.next ? [nx, ny, nw, 24] : null, mal: r };
    if (s.next) button(c, nx, ny, nw, 24, g.i + 1 >= STEPS.length ? t('Klar') : t('Nästa'), next, { color: 'green', icon: g.i + 1 >= STEPS.length ? 'check' : 'play', sound: false });
  };
  return g;
}

// pil i pixelstil (guld med mörk kant) som pekar uppåt (mot en knapp ovanför) eller nedåt
function arrow(c, x, y, up) {
  const rows = ['......#......', '.....#o#.....', '....#ooo#....', '...#ooooo#...', '..#oohoooo#..', '.#oohoooooo#.', '#####ooo#####', '....#ooo#....', '....#ooo#....', '....#ooo#....', '....#####....'];
  const col = { '#': C.ink, o: C.gold, h: '#fffdf6' };
  rows.forEach((row, j) => [...row].forEach((ch, i) => {
    if (ch === '.') return;
    c.fillStyle = col[ch];
    c.fillRect(x - 6 + i, up ? y + j : y - j - 1, 1, 1);
  }));
}
