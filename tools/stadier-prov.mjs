// Provkör skolstadierna (1.2): högstadiet och gymnasiet med tonåringar, universitetet med föreläsningssal och professorer.
// node tools/stadier-prov.mjs [utmapp]
import { chromium } from 'playwright';
import fs from 'fs';
import { startServer } from './serve.mjs';
const OUT = process.argv[2] || 'shots/stadier';
fs.mkdirSync(OUT, { recursive: true });
const PORT = +(process.env.PROV_PORT || 8992);
const srv = await startServer(PORT);
const browser = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 874, height: 402 }, deviceScaleFactor: 3 })).newPage();
const errors = [];
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e.stack || e)));
await page.route('https://stats.8bitcat.io/**', (r) => r.fulfill({ status: 204, body: '' }));
// guiden (1.4.0) pausar en ny Ekbacka – de här proven gäller spelet, inte guiden (tools/guide-prov.mjs)
await page.addInitScript(() => { try { localStorage.setItem('schooltycoon.guide', 'hoppad'); } catch { /* */ } });
await page.goto(`http://127.0.0.1:${PORT}/?lang=sv`);
await page.waitForFunction(() => window.__st?.scene === 'start', null, { timeout: 15000 });
await page.waitForTimeout(800);
const shot = async (n, ms = 300) => { await page.waitForTimeout(ms); await page.screenshot({ path: `${OUT}/${n}.png` }); };
const fail = []; const check = (ok, m) => { if (!ok) fail.push(m); console.log((ok ? 'OK  ' : 'FEL ') + m); };

async function school(level, label) {
  await page.evaluate((i) => { const G = window.__st.G; G.levelOpen = () => true; window.__st.newGame(i); }, level);
  await page.waitForTimeout(400);
  const r = await page.evaluate(async () => {
    const { G } = window.__st, sim = G.sim, w = sim.w, S = sim.S; S.cash = 999999; G.game.st.intro = null;
    const W = await import('/js/world.js'), D = await import('/js/data.js');
    const size = D.ROOMS.class.start;
    const ok1 = W.buildRoom(w, 'class', w.bx + 1, w.by, size[0] + 1, size[1] + 1);
    const ok2 = W.buildRoom(w, 'class', w.bx + size[0] + 3, w.by, size[0], size[1]);
    sim.afterBuild();
    const hire = (role) => { const cs = sim.candidates(role); return sim.hire(cs[cs.length - 1]); };
    hire('teacher'); hire('teacher'); S.rep = 70; sim.afterBuild();
    sim.agents.clear(); S.min = 7 * 60 + 40; S.evAt = 0; sim.paused = false; sim.speed = 1; sim.street.B.done.am = -1; sim.street.B.phase = 'gone';
    for (let i = 0; i < 1400 && S.min < 8 * 60 + 40; i++) { if (sim.events.card) sim.events.choose(0); sim.update(0.05); }
    const rooms = [...w.rooms.values()].filter((r) => r.type === 'class');
    const r0 = rooms[0];
    const seats = r0 ? sim.deskCount(r0) : 0;
    const teachers = S.staff.filter((p) => p.role === 'teacher');
    const ks = [...sim.agents.values()].filter((a) => a.kind === 's');
    const prof = [...sim.agents.values()].find((a) => a.kind === 'p' && a.goal === 'teach');
    if (r0) { G.game.cam.z = 2.4; G.game.centerOn(r0.x + r0.w / 2, r0.y + r0.h / 2); }
    return {
      stage: sim.stage.name, roomName: D.ROOMS.class.name, roleName: D.ROLES.teacher.name, rooms: rooms.length, seats,
      studentSprites: [...new Set(S.students.map((s) => s.sprite.split('_')[0]))], teacherSprites: [...new Set(teachers.map((p) => p.sprite.split('_')[0]))],
      seated: ks.filter((a) => a.goal === 'desk' && !a.path).length, students: ks.length, teaching: !!prof, min: Math.round(S.min),
      boards: [...w.objs.values()].filter((o) => o.key === 'lecture_board').length, rows: [...w.objs.values()].filter((o) => o.key === 'lecture_row').length,
    };
  });
  console.log(label + ':', JSON.stringify(r));
  return r;
}

let r = await school(2, 'högstadiet');
check(r.studentSprites.length === 1 && r.studentSprites[0] === 'teen', 'högstadiet har tonåringar');
check(r.roomName === 'Klassrum' && r.roleName === 'Lärare', 'högstadiet har klassrum och lärare');
check(r.seated >= r.students - 3, `tonåringarna sitter i bänkarna (${r.seated} av ${r.students})`);
await shot('01-hogstadiet');
r = await school(3, 'gymnasiet');
check(r.studentSprites[0] === 'teen', 'gymnasiet har tonåringar');
await shot('02-gymnasiet');
r = await school(4, 'universitetet');
check(r.studentSprites.length === 1 && r.studentSprites[0] === 'uni', 'universitetet har studenter');
check(r.teacherSprites.length === 1 && r.teacherSprites[0] === 'professor', 'universitetet har professorer');
check(r.roomName === 'Föreläsningssal' && r.roleName === 'Professor', 'föreläsningssal och professor');
check(r.boards >= 1 && r.rows >= 4 && r.seats >= 12, `salen har tavla och bänkrader (${r.rows} rader, ${r.seats} platser)`);
check(r.seated >= r.students - 3 && r.students > 0, `studenterna sitter (${r.seated} av ${r.students})`);
check(r.teaching, 'professorn föreläser');
await shot('03-universitetet');
await page.evaluate(() => { const { G } = window.__st, sim = G.sim; for (let i = 0; i < 400 && ![...sim.agents.values()].some((x) => x.kind === 'p' && x.goal === 'teach' && !x.path); i++) sim.update(0.05); const a = [...sim.agents.values()].find((x) => x.kind === 'p' && x.goal === 'teach' && !x.path); sim.S.min = 8 * 60 + 30; sim.paused = true; sim.t = (10 - ((a?.ref.id || 0) * 1.7) % 10) / 0.6 + 1; if (a) { G.game.cam.z = 3.5; G.game.centerOn(a.x, a.y + 1); } });
await shot('04-professorn-skriver');
// tillbaka till lågstadiet: namnen återställs
r = await page.evaluate(async () => { window.__st.newGame(0); const D = await import('/js/data.js'); return { room: D.ROOMS.class.name, role: D.ROLES.teacher.name, sprites: D.ROLES.teacher.sprites[0] }; });
check(r.room === 'Klassrum' && r.role === 'Lärare' && r.sprites === 'teacher_01', 'lågstadiet återställs (klassrum, lärare)');
console.log(errors.length ? 'KONSOLFEL:\n' + errors.slice(0, 5).join('\n') : 'inga konsolfel');
console.log(fail.length ? `\n${fail.length} KONTROLLER FALLERADE` : '\nalla kontroller ok');
await browser.close(); srv.close();
process.exit(fail.length || errors.length ? 1 : 0);
