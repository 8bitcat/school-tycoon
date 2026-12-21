// TÄVLA MED KOMPISAR (1.3, Carl 13 dec: «man ska kunna tävla med sina kompisar … så det blir flera skolor, man ser
// vem som har bäst betyg»). En ruta ovanpå (menus.js: M.show('tavla')):
//   – första gången: ett rektorsnamn (slumpat, inget fritt namn: Apple 1.2) och «Kom igång» → en vänkod (ABCD-EFGH).
//   – sedan: min kod, «Ange kod» och «Dela», flikarna «Kompisar» (jag + vännerna, bäst snittbetyg först, och
//     vänförfrågningar överst) och «Hela världen» (topp 50, med «Bli vän»). Tryck på ett namn: ta bort, blockera, anmäl.
// Betyget = snittbetyget för den bästa terminen i någon av ens skolor (A = 20 … F = 0, som meritvärdet), se G.basta()
// i main.js. Servern: server/src/skolor.js (ovanpå vänmodulen från tycoon-samspel). Push när en vän går om en.
import { ui, text, fit, button, icon, C } from './ui.js';
import { meta } from './meta.js';
import { t, LANG } from './i18n.js';
import { play } from './sound.js';
import { LEVELS, FIRST } from './data.js';
import { visaKod } from './vanner.js';
import { APP_STORE_ID, DEMO_KOD } from './config.js';

const ORD = ['Atlas', 'Globus', 'Pixel', 'Komet', 'Nova', 'Lexikon', 'Penna', 'Krita', 'Linjal', 'Uggla', 'Kompass', 'Raket'];
export function genNamn(rnd = Math.random) {
  const f = FIRST.filter((n) => n.length <= 6);
  return `${f[(rnd() * f.length) | 0]} ${ORD[(rnd() * ORD.length) | 0]} ${10 + ((rnd() * 90) | 0)}`;
}
// snittbetyg × 10 → bokstaven närmast (A 20, B 17,5, C 15, D 12,5, E 10, F 0)
export const bokstav = (b) => (b >= 187.5 ? 'A' : b >= 162.5 ? 'B' : b >= 137.5 ? 'C' : b >= 112.5 ? 'D' : b >= 50 ? 'E' : 'F');
const snitt = (b) => (b / 10).toFixed(1).replace('.', LANG === 'en' ? '.' : ',');
const FEL = {
  natet: 'Ingen kontakt med servern', okand: 'Ingen spelare har den koden', kod: 'Koden ser inte rätt ut', full: 'Vänlistan är full',
  sig: 'Det är din egen kod', manga: 'För många försök, vänta en stund', fulla: 'Den spelaren har för många förfrågningar',
};
const felText = (f) => t(FEL[f] || 'Något gick fel');

export function makeTavla(G) {
  const V = G.V;
  const T = { flik: 'van', namn: genNamn(), busy: false, kod: '', edit: false, meny: null, skickade: new Set(), msg: '', msgT: 0, refresh: 0 };
  const say = (m) => { T.msg = m; T.msgT = 3.5; };
  T.open = () => { T.meny = null; T.edit = false; T.refresh = 0; if (V.me()) V.nu(); };
  const vanner = () => {
    const me = V.me(), mig = { kod: me.kod, namn: me.namn, skola: V.extra?.()?.skola || V.rad?.jag?.skola || null, jag: true };
    return [mig, ...V.state.vanner].sort((a, b) => ((b.skola?.b ?? -1) - (a.skola?.b ?? -1)) || ((b.skola?.e ?? 0) - (a.skola?.e ?? 0)));
  };

  // veckoligan (apprapporten 17 dec, s5): jag och kompisarna, veckans bästa termin
  // världsligan (apprapporten 21 dec, s101): tio rektorer från hela världen, datorrektorer på de tomma platserna
  const liga = () => {
    const me = V.me(), mig = { kod: me.kod, namn: me.namn, skola: G.veckaBasta?.() || V.rad?.liga?.jag || null, jag: true };
    const grupp = V.rad?.liga?.grupp;
    const lista = grupp?.length ? grupp.map((p) => (p.jag ? { ...p, ...mig } : p)) : [mig, ...V.state.vanner.map((v) => ({ ...v, skola: v.vecka || null }))];
    return lista.sort((a, b) => ((b.skola?.b ?? -1) - (a.skola?.b ?? -1)) || ((b.skola?.e ?? 0) - (a.skola?.e ?? 0)));
  };
  const kvar = () => {
    const ms = V.rad?.liga?.slut ?? (G.veckaStart() + 7 * 864e5 - Date.now()), d = Math.floor(ms / 864e5), h = Math.floor((ms % 864e5) / 3600e3);
    return d > 0 ? t('{0} d {1} h', d, h) : t('{0} h', Math.max(1, h));
  };
  function rad(c, r, y, p, plats, h) {
    if (p.jag) { c.fillStyle = '#fff3a8'; c.fillRect(r.x - 2, y, r.w + 4, h - 2); }
    text(c, plats ? `${plats}.` : '-', r.x + 10, y + 4, { big: true, align: 'right', color: plats === 1 ? C.red : C.ink });
    icon(c, 'student', r.x + 13, y + 1);
    const nw = r.w - 150;
    text(c, fit(p.jag ? `${p.namn} (${t('du')})` : p.namn, nw), r.x + 31, y + 3, { big: true, color: C.ink });
    const sk = p.skola;
    const under = sk ? `${t(LEVELS[sk.s]?.name || '')} · ${t('termin {0}', sk.t)}` : T.flik === 'liga' ? t('Ingen termin klar den här veckan') : t('Ingen termin klar än');
    text(c, fit(p.bot ? t('Datorrektor') + ' · ' + under : under, nw), r.x + 31, y + 13, { color: C.ink2 });
    if (sk) {
      icon(c, 'grade_' + bokstav(sk.b), r.x + r.w - 116, y + 1);
      text(c, snitt(sk.b), r.x + r.w - 98, y + 4, { big: true });
      text(c, t('{0} elever', sk.e), r.x + r.w - 98, y + 14, { color: C.ink2 });
    }
    if (!p.jag && p.kod !== DEMO_KOD) ui.hit(r.x, y, r.w - 60, h - 2, () => { T.meny = { p }; });
  }

  T.draw = (c, panel) => {
    if (T.msgT > 0) T.msgT -= 1 / 60;
    T.refresh -= 1 / 60;
    if (T.refresh <= 0 && V.me()) { T.refresh = 10; V.nu(); }
    const r = panel(360, 228, t('Tävla med kompisar'));
    const me = V.me();
    if (!me) {
      const cx = r.x + (r.w >> 1);
      text(c, t('Tävla med dina kompisar: vems skola får bäst betyg?'), cx, r.y + 8, { big: true, align: 'center' });
      text(c, t('Ditt rektorsnamn'), cx, r.y + 32, { align: 'center', color: C.ink2 });
      text(c, T.namn, cx, r.y + 44, { big: true, align: 'center', color: C.blue });
      button(c, cx + 70, r.y + 38, 64, 18, t('Nytt namn'), () => { T.namn = genNamn(); }, { color: 'yellow', big: false });
      button(c, cx - 60, r.y + 66, 120, 24, T.busy ? t('Ett ögonblick ...') : t('Kom igång'), () => {
        if (T.busy) return;
        T.busy = true;
        V.registrera(T.namn).then((kod) => { T.busy = false; if (!kod) { say(felText(V.fel)); return; } G.st8('van_kod'); V.nu(); });
      }, { color: 'green', icon: 'friends', disabled: T.busy });
      text(c, t('Inget konto och ingen e-post. Kompisarna hittar dig med din vänkod.'), cx, r.y + 100, { align: 'center', color: C.ink2 });
      text(c, t('Betyget är snittet för din bästa termin, A = 20 och F = 0.'), cx, r.y + 110, { align: 'center', color: C.ink2 });
    } else {
      // överst: min kod, ange kod, dela
      text(c, t('Din vänkod'), r.x, r.y + 1, { color: C.ink2 });
      text(c, visaKod(me.kod), r.x, r.y + 9, { big: true, color: C.blue });
      const kx = r.x + 74;
      const blink = ((performance.now() / 500) | 0) % 2 ? '-' : '';
      button(c, kx, r.y, 86, 18, T.edit ? (T.kod + blink) || '--------' : t('Ange kod'), () => {
        T.edit = true; T.kod = '';
        G.editText('', 9, (v) => { T.kod = v.toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 8); }, () => { if (T.kod.length < 8) T.edit = false; });
      }, { color: T.edit ? 'yellow' : 'blue', big: false });
      if (T.edit) button(c, kx + 89, r.y, 30, 18, 'OK', () => {
        const k = T.kod; T.edit = false; G.editDone?.();
        V.lagg(k).then((j) => { if (j.ok) { say(t('Ni är kompisar nu: {0}', j.van?.namn || '')); play('star'); G.st8('van_lagg'); G.pushTill?.(); } else say(felText(j.fel)); });
      }, { color: 'green', big: false, disabled: T.kod.length < 8 });
      else button(c, kx + 89, r.y, 52, 18, t('Dela'), () => dela(me.kod), { color: 'yellow', big: false });
      // flikarna
      const fy = r.y + 22, fw = 84;
      button(c, r.x, fy, fw, 16, t('Kompisar'), () => { T.flik = 'van'; ui.resetScroll('m:tavla'); }, { color: T.flik === 'van' ? 'green' : 'yellow', big: false, icon: 'friends' });
      button(c, r.x + fw + 3, fy, fw, 16, t('Veckoligan'), () => { T.flik = 'liga'; ui.resetScroll('m:tavla'); G.st8('liga_flik'); }, { color: T.flik === 'liga' ? 'green' : 'yellow', big: false, icon: 'calendar' });
      button(c, r.x + 2 * (fw + 3), fy, fw, 16, t('Hela världen'), () => { T.flik = 'varld'; ui.resetScroll('m:tavla'); }, { color: T.flik === 'varld' ? 'green' : 'yellow', big: false, icon: 'trophy' });
      // förklaringen på en egen rad under flikarna (apprapporten 21 dec, u106)
      const plats = V.rad?.jag?.plats;
      const forkl = T.flik === 'liga' ? t('Nollas om {0}', kvar()) + ' · ' + t('Pokaler: {0}', meta.pokaler || 0)
        : plats ? t('Din plats i världen: {0}', plats) : t('Minst {0} elever för världslistan', 10);
      text(c, fit(forkl, r.w), r.x, fy + 19, { color: C.ink2 });
      // listan
      const ly = fy + 29, lh = r.y + r.h - ly - 27, h = 24;
      const fragor = T.flik === 'van' ? V.state.fragor : [];
      const lista = T.flik === 'van' ? vanner() : T.flik === 'liga' ? liga() : (V.rad?.topp || []);
      const n = fragor.length + lista.length + (T.flik !== 'varld' ? 1 : 0);
      const s = ui.scroll('m:tavla', r.x, ly, r.w, lh, n * h); ui.liveScroll('m:tavla');
      ui.clip(c, r.x - 2, ly, r.w + 4, lh);
      let y = ly - s.y;
      for (const f of fragor) {
        c.fillStyle = '#d8f0c8'; c.fillRect(r.x - 2, y, r.w + 4, h - 2);
        icon(c, 'friends', r.x + 2, y + 2);
        text(c, fit(t('{0} vill bli din kompis', f.namn), r.w - 90), r.x + 22, y + 7, { big: true });
        button(c, r.x + r.w - 62, y + 2, 30, 18, '', () => V.fraga(f.kod).then((j) => { if (j.ok) { say(t('Ni är kompisar nu: {0}', f.namn)); play('star'); G.pushTill?.(); } else say(felText(j.fel)); }), { color: 'green', icon: 'check' });
        button(c, r.x + r.w - 30, y + 2, 30, 18, '', () => V.neka(f.kod), { color: 'red', icon: 'close' });
        y += h;
      }
      lista.forEach((p, i) => {
        const pl = p.skola ? i + 1 : 0;
        rad(c, r, y, p, pl, h);
        if ((T.flik === 'varld' || T.flik === 'liga') && !p.jag && !p.van && !p.bot && p.kod) {
          if (T.skickade.has(p.kod)) text(c, t('Skickad'), r.x + r.w - 4, y + 8, { align: 'right', color: C.ink2 });
          else button(c, r.x + r.w - 52, y + 3, 52, 16, t('Bli vän'), () => {
            T.skickade.add(p.kod);
            V.fraga(p.kod).then((j) => { if (!j.ok) { T.skickade.delete(p.kod); say(felText(j.fel)); return; } G.st8('van_fraga'); say(j.vanner ? t('Ni är kompisar nu: {0}', p.namn) : t('Förfrågan skickad till {0}', p.namn)); if (j.vanner) G.pushTill?.(); });
          }, { color: 'blue', big: false });
        }
        y += h;
      });
      if (T.flik === 'liga') {
        text(c, fit(V.rad?.liga?.grupp?.length ? t('Tio rektorer från hela världen. Vinnaren får en pokal och 2 000 kr!') : V.state.vanner.length ? t('Bästa terminen i veckan räknas. Vinnaren får en pokal på måndag!') : t('Lägg till kompisar för att tävla i veckoligan.'), r.w), r.x + (r.w >> 1), y + 8, { align: 'center', color: C.ink2 });
      } else if (T.flik === 'van') {
        text(c, V.state.vanner.length ? t('Fler kompisar? Dela din kod!') : t('Ge din kod till en kompis, eller tryck "Bli vän" i Hela världen.'), r.x + (r.w >> 1), y + 8, { align: 'center', color: C.ink2 });
      } else if (!lista.length) text(c, t('Ingen skola i listan än.'), r.x + (r.w >> 1), y + 8, { align: 'center', color: C.ink2 });
      ui.unclip(c);
      // nederst: syns för alla / bara vänner, blockerade och kontakten (Apple 1.2) som knappar på 33 punkter (u106)
      const by = r.y + r.h - 22, bh = 22;
      button(c, r.x, by, 132, bh, V.state.dold ? t('Syns bara för kompisar') : t('Syns för alla'), () => V.dold(!V.state.dold).then((j) => { if (!j.ok) say(felText(j.fel)); }), { color: 'yellow', big: false, icon: V.state.dold ? 'friends' : 'check' });
      if (V.state.blockerade.length) button(c, r.x + 136, by, 96, bh, t('Blockerade ({0})', V.state.blockerade.length), () => { T.meny = { lista: true }; }, { color: 'yellow', big: false });
      // kontakten: typsnittet saknar @, så knappen öppnar ett mejl till hello@8bitcat.io
      button(c, r.x + r.w - 96, by, 96, bh, t('Kontakta oss'), () => { try { window.open('mailto:hello@8bitcat.io?subject=School%20Tycoon', '_blank'); } catch { /* ok */ } }, { color: 'blue', big: false });
      if (T.meny) drawMeny(c);
    }
    if (T.msgT > 0 && T.msg) {
      const W = ui.W, w = Math.min(W - 20, Math.max(120, T.msg.length * 5 + 16));
      c.fillStyle = 'rgba(29,21,32,0.92)'; c.fillRect((W - w) >> 1, ui.H - 26, w, 14);
      text(c, T.msg, W >> 1, ui.H - 22, { align: 'center', color: C.gold });
    }
  };

  function drawMeny(c) {
    const W = ui.W, H = ui.H;
    ui.block(0, 0, W, H, () => { T.meny = null; });
    c.fillStyle = 'rgba(29,21,32,0.5)'; c.fillRect(0, 0, W, H);
    const w = 200, x = (W - w) >> 1;
    if (T.meny.lista) {
      const bl = V.state.blockerade.slice(0, 6), h = 24 + bl.length * 20, y = (H - h) >> 1;
      c.fillStyle = C.ink; c.fillRect(x, y, w, h); c.fillStyle = C.paper; c.fillRect(x + 1, y + 1, w - 2, h - 2);
      ui.block(x, y, w, h);
      text(c, t('Blockerade'), x + 8, y + 7, { big: true });
      bl.forEach((b, i) => {
        text(c, fit(b.namn, 100), x + 8, y + 26 + i * 20, {});
        button(c, x + w - 84, y + 21 + i * 20, 76, 16, t('Avblockera'), () => V.avblockera(b.kod).then((j) => { say(j.ok ? t('{0} är inte blockerad längre', b.namn) : felText(j.fel)); if (!V.state.blockerade.length) T.meny = null; }), { color: 'yellow', big: false });
      });
      return;
    }
    const p = T.meny.p, arVan = V.arVan(p.kod), h = arVan ? 92 : 70, y = (H - h) >> 1;
    c.fillStyle = C.ink; c.fillRect(x, y, w, h); c.fillStyle = C.paper; c.fillRect(x + 1, y + 1, w - 2, h - 2);
    ui.block(x, y, w, h);
    text(c, fit(p.namn, w - 16), x + 8, y + 7, { big: true });
    let by = y + 22;
    const b = (label, f, color = 'yellow') => { button(c, x + 8, by, w - 16, 18, label, () => { T.meny = null; f(); }, { color, big: false }); by += 22; };
    if (arVan) b(t('Ta bort som kompis'), () => V.ta(p.kod).then((j) => say(j.ok ? t('{0} är inte din kompis längre', p.namn) : felText(j.fel))));
    b(t('Blockera'), () => V.blockera(p.kod).then((j) => say(j.ok ? t('{0} är blockerad', p.namn) : felText(j.fel))));
    b(t('Anmäl och blockera'), () => { G.st8('anmal'); V.anmal(p.kod, 'anmäld i spelet').then((j) => say(j.ok ? t('Tack! {0} är anmäld och blockerad', p.namn) : felText(j.fel))); }, 'red');
  }

  async function dela(kod) {
    // flerspel8.dela delar appens riktiga App Store-länk (apps.apple.com/app/id…), koden står i texten
    const text = t('Tävla mot min skola i School Tycoon! Min vänkod: {0}', visaKod(kod));
    const F = window.flerspel8;
    const res = F?.dela ? await F.dela({ id: APP_STORE_ID, text, titel: 'School Tycoon' }) : 'avbruten';
    if (res === 'delad') G.st8('van_dela');
    else if (res === 'kopierad') say(t('Koden är kopierad'));
    else if (!F) say(visaKod(kod));
  }
  T.dela = dela;   // för tools/dela-prov.mjs
  return T;
}
