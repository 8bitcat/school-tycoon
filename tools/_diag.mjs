import { chromium } from 'playwright';
import { startServer } from 'file:///D:/GamesProjects/school-tycoon/tools/serve.mjs';
const srv = await startServer(8976);
const b = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 874, height: 402 } });
p.on('response', (r) => { if (r.status() === 404) console.log('404', r.url()); });
p.on('pageerror', (e) => console.log('ERR', e.message));
await p.goto('http://127.0.0.1:8976/?lang=sv'); await p.waitForFunction(() => window.__st?.scene === 'start');
const out = await p.evaluate(async () => {
  const { G } = window.__st; G.playLevel(0, true); const sim = G.sim, w = sim.w; sim.S.cash = 1e6;
  const W = await import('/js/world.js');
  W.buildRoom(w, 'class', w.bx + 1, w.by, 7, 6); W.buildRoom(w, 'toilet', w.bx + 1, w.by + 8, 4, 4); W.buildRoom(w, 'staff', w.bx + 17, w.by + 9, 4, 4); sim.afterBuild();
  const c = sim.candidates('teacher'); sim.hire(c[c.length - 1]);
  const stats = {}; let lessonTicks = 0;
  sim.speed = 1;
  for (let i = 0; i < 20000 && sim.S.day < 3; i++) {
    sim.update(0.05);
    const per = sim.periodNow();
    if (per.kind === 'lesson' && sim.S.phase === 'day') {
      lessonTicks++;
      for (const a of sim.agents.values()) { const k = a.kind + ':' + (a.path ? 'walk-' : '') + (a.goal || 'none'); stats[k] = (stats[k] || 0) + 1; }
    }
  }
  return { stats, lessonTicks, know: sim.S.students.map((s) => s.know.toFixed(1)), n: sim.S.students.length };
});
console.log(JSON.stringify(out, null, 1));
await b.close(); srv.close();
