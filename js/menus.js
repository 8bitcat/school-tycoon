// Startskärmen, skolkartan (progressionen) och rutorna ovanpå: paus, inställningar, dagens belöning, butiken,
// «Fler spel från 8bitcat», skolans egen notisfråga och belöningsrutan. Allt i skolmaterialets formspråk.
import { ui, text, tw, para, fit, button, iconButton, paperPanel, chalkPanel, notePanel, stars, icon, fmt, C, nine, box, bar, isDown, wrap, popIn } from './ui.js';
import { t, LANG, LANGS, setLang, langName } from './i18n.js';
import { play, miljo, isMuted, setMuted, isMusicOff, setMusicOff, harMiljo, isMiljoOff, setMiljoOff } from './sound.js';
import { LEVELS, GOAL_TEXT, WORLDS } from './data.js';
import { meta, saveMeta, isNew, seen } from './meta.js';
import { EVENT, GAVOR, eventActive, eventDay, eventDaysLeft, giftOpen, takeGift, mission, takeMission, MISSION_KR } from './handelse.js';
import { CARDS, preview, giftReady, claim, gv, streakNow } from './gavor.js';
import { notisOn, setNotis, askOnce, declineAsk } from './notify.js';
import { PRODUCTS, ORDER, owns, kop } from './kop.js';
import { buy, restore, priceText, canBuy, forSale, setKopFran } from './shop.js';
import { APP_STORE_ID, VERSION } from './config.js';
import { uiImg } from './assets.js';
import { drawWorld } from './render.js';
import { appinfo, vidAppinfo } from './appupdate.js';
import { julAktiv } from './jul.js';
import { vinterAktiv } from './vinter.js';

// versionsraden: spelets version, appens bygge och om en uppdatering väntar på omstart
const APP = { spel: VERSION, app: null, paket: null, vantar: null };
const hamtaInfo = () => appinfo().then((i) => Object.assign(APP, i)).catch(() => {});
hamtaInfo(); vidAppinfo(hamtaInfo);
export function versionText() {
  let s = t('Version {0}', APP.spel);
  if (APP.app) s += ` · ${t('app {0}', APP.app)}`;
  return s;
}

// «Fler spel från 8bitcat»: listan kommer från https://appar.8bitcat.io/flerspel via flerspel8.hamta (App Store direkt,
// bara våra spel som är ute, på spelarens land, utan appen själv, Apples ikoner). MORE nedan är bara reserven utan nät:
// namnen på svenska och engelska och ikonerna i img/more/<id>.jpg (ligger i appen). bara = visas bara på det språket.
export const BUNDLE = 'io.eightbitcat.schooltycoon';
export const MORE = [
  { id: '6818844405', sv: 'Pixelcity: Familj & husdjur', en: 'Pixelcity: Life Sim' },
  { id: '6844266864', sv: 'Add & Conquer', en: 'Add & Conquer' },
  { id: '6845627013', sv: 'Kurvkungen', en: 'Kurvkungen' },
  { id: '6845551031', sv: 'Survive the Sea', en: 'Survive the Sea' },
  { id: '6843474604', sv: 'Moon Dust Inc', en: 'Moon Dust Inc' },
  { id: '6843512242', sv: 'Last Fire: Survive the Night', en: 'Last Fire: Survive the Night' },
  { id: '6839119728', sv: 'Mobilfabriken: Tycoon', en: 'Smartphone Empire: Tycoon' },
  { id: '6840295031', sv: 'Imperium: Lagar & Nationer', en: 'Imperium: Laws & Nations' },
  { id: '6843678986', sv: '2011 Jupiter Incident Lite', en: '2011 Jupiter Incident Lite' },
].filter((g) => g.id !== APP_STORE_ID);
export const storeUrl = (id) => `https://apps.apple.com/app/id${id}?pt=129555837&ct=schooltycoon-flerspel&mt=8`;
const RESERV = () => MORE.filter((g) => !g.bara || g.bara === LANG)
  .map((g) => ({ id: g.id, bundle: '', namn: LANG === 'sv' ? g.sv : (g.en || g.sv), ikon: null, url: storeUrl(g.id) }));
// listan som rutan visar: reserven tills hämtningen är klar
export const FLER = { appar: RESERV(), hamtad: false };
export function hamtaFler() {
  const F = window.flerspel8;
  if (!F?.hamta) return Promise.resolve(FLER.appar);
  return F.hamta({ app: 'schooltycoon', bundle: BUNDLE, reserv: RESERV() })
    .then((a) => { if (Array.isArray(a) && a.length) { FLER.appar = a.filter((g) => g.id !== APP_STORE_ID); FLER.hamtad = true; } return FLER.appar; })
    .catch(() => FLER.appar);
}
hamtaFler();
const iconCache = {};
// Apples ikon (mzstatic, CORS öppet) när den finns, annars appens egen img/more/<id>.jpg; inget alls → bara namnet
function moreIcon(g) {
  const k = g.ikon || g.id;
  if (iconCache[k] !== undefined) return iconCache[k];
  iconCache[k] = null;
  const ladda = (src, igen) => {
    const img = new Image();
    if (/^https?:/.test(src)) img.crossOrigin = 'anonymous';
    img.onload = () => { const c = document.createElement('canvas'); c.width = 24; c.height = 24; const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(img, 0, 0, 24, 24); iconCache[k] = c; };
    img.onerror = () => { if (igen) ladda(igen, null); };
    img.src = src;
  };
  const egen = `img/more/${g.id}.jpg`;
  if (g.ikon) ladda(g.ikon, egen); else ladda(egen, null);
  return null;
}
function openUrl(u) {
  try { const B = window.Capacitor?.Plugins?.Browser; if (B?.open) { B.open({ url: u }); return; } } catch { /* ok */ }
  window.open(u, '_blank');
}

// ---------- rutorna ovanpå (modal) ----------
export function makeMenus(G) {
  const M = { open: null, data: null };
  M.show = (kind, data = null) => { M.shopScrollFor = null; if (kind === 'tavla') { G.tavla.open(); G.st8('tavla'); } M.open = kind; M.data = data; ui.resetScroll('m:' + kind); play('open'); if (kind === 'more') { G.st8('fler_spel'); if (!FLER.hamtad) hamtaFler(); } };
  M.hide = () => { M.shopFlik = null; M.t0Kind = null; M.open = null; M.data = null; M.shopOpened = false; };

  M.draw = (c) => {
    if (!M.open) return;
    ui.block(0, 0, ui.W, ui.H, M.open === 'reward' ? M.hide : null);
    c.fillStyle = 'rgba(38,22,30,0.6)'; c.fillRect(0, 0, ui.W, ui.H);
    if (M.t0Kind !== M.open) { M.t0Kind = M.open; M.t0 = performance.now(); }
    const pp = popIn(c, M.t0);
    ({ pause: drawPause, settings: drawSettings, gift: drawGift, shop: drawShop, more: drawMore, notis: drawNotis, reward: drawReward, event: drawEvent, offer: drawOffer, langs: drawLangs, tavla: (cc) => G.tavla.draw(cc, panel) })[M.open]?.(c);
    if (pp) c.restore();
  };
  const panel = (w, h, title, close = true) => { const W = ui.W, H = ui.H; w = Math.min(w, W - ui.safeL - ui.safeR - 8); h = Math.min(h, H - 20); return paperPanel(ui.ctx, (W - w) >> 1, Math.max(12, (H - h) >> 1), w, h, title, close ? M.hide : null); };

  function drawPause(c) {
    const r = panel(200, 194, t('Paus'));
    const bw = r.w, bh = 20; let y = r.y + 2;
    const b = (label, ic, f, color = 'yellow') => { button(c, r.x, y, bw, bh, label, f, { icon: ic, color }); y += bh + 4; };
    b(t('Fortsätt'), 'play', M.hide, 'green');
    b(t('Alla skolor'), 'trophy', () => { M.hide(); G.goto('map'); });
    b(t('Tävla med kompisar'), 'friends', () => M.show('tavla'));
    b(t('Inställningar'), 'gear', () => M.show('settings'));
    b(t('Fler spel'), 'games', () => M.show('more'));
    b(t('Till start'), 'arrow_up', () => { M.hide(); G.goto('start'); }, 'blue');
  }
  function drawSettings(c) {
    const r = panel(240, 218 + (harMiljo() ? 22 : 0) + (owns('lyx') ? 22 : 0), t('Inställningar'));
    let y = r.y + 2;
    const row = (label, on, f) => { text(c, label, r.x, y + 6, { big: true }); button(c, r.x + r.w - 64, y, 64, 18, on ? t('På') : t('Av'), f, { color: on ? 'green' : 'red', big: false }); y += 22; };
    row(t('Musik'), !isMusicOff(), () => setMusicOff(!isMusicOff()));
    if (harMiljo()) row(t('Miljöljud'), !isMiljoOff(), () => setMiljoOff(!isMiljoOff()));   // bara när en slinga är godkänd
    row(t('Ljud'), !isMuted(), () => setMuted(!isMuted()));
    row(t('Påminnelser'), notisOn(), () => setNotis(!notisOn()));
    if (owns('lyx')) row(t('Skoluniformer'), meta.uniform !== false, () => { meta.uniform = meta.uniform === false; saveMeta(); });   // Lyxpaketet
    text(c, t('Språk'), r.x, y + 6, { big: true });
    button(c, r.x + r.w - 96, y, 96, 18, langName(), () => M.show('langs'), { color: 'yellow', big: false });
    y += 24;
    button(c, r.x, y, (r.w >> 1) - 2, 18, t('Återställ köp'), async () => { const n = await restore(); G.toast(n === 'web' ? t('Köpen finns i appen') : n === 'error' ? t('Gick inte just nu') : t('Återställt: {0}', n)); }, { color: 'blue', big: false });
    button(c, r.x + (r.w >> 1) + 2, y, (r.w >> 1) - 2, 18, t('Betygsätt'), () => openUrl(`https://apps.apple.com/app/id${APP_STORE_ID}?action=write-review`), { color: 'blue', big: false, icon: 'star' });
    y += 22;
    button(c, r.x, y, (r.w >> 1) - 2, 18, t('Integritet'), () => openUrl('https://8bitcat.github.io/school-tycoon/privacy.html'), { color: 'yellow', big: false });
    button(c, r.x + (r.w >> 1) + 2, y, (r.w >> 1) - 2, 18, t('Fler spel'), () => M.show('more'), { color: 'yellow', big: false, icon: 'games' });
    y += 22;
    button(c, r.x, y, r.w, 18, t('Visa guiden'), () => G.showGuide(), { color: 'green', big: false });
    text(c, `School Tycoon · ${versionText()}`, r.x + (r.w >> 1), r.y + r.h - 6, { align: 'center', color: C.ink2 });
    if (APP.vantar) text(c, t('Version {0} är hämtad – starta om appen', APP.vantar), r.x + (r.w >> 1), r.y + r.h - 15, { align: 'center', color: C.green });
  }
  // språktavlan: alla 15 språk på sina egna namn, tre spalter. Ett tryck byter och laddar om.
  function drawLangs(c) {
    const r = panel(300, 150, t('Språk'));
    const cw = Math.floor((r.w - 8) / 3);
    LANGS.forEach(([id, namn], i) => {
      const col = i % 3, row = (i / 3) | 0;
      button(c, r.x + col * (cw + 4), r.y + 2 + row * 24, cw, 20, namn, () => {
        if (id === LANG) { M.show('settings'); return; }
        G.st8?.('sprak_' + id); setLang(id);
      }, { color: id === LANG ? 'green' : 'yellow', big: false });
    });
  }
  function drawGift(c) {
    const r = panel(330, 176, t('Dagens belöning'));
    const now = Date.now(), ready = giftReady(now), pv = preview(now);
    const streak = ready ? streakNow(now) : gv.streak;
    // «Dag 1 av 7» och vad som väntar i morgon i stället för «0 dagar i rad» (apprapporten 21 dec, u105)
    const dag = ready ? pv.ix + 1 : ((gv.ix + 6) % 7) + 1, morgon = CARDS[ready ? (pv.ix + 1) % 7 : gv.ix % 7];
    icon(c, 'fire', r.x, r.y);
    const rubrik = t('Dag {0} av 7', dag) + (streak >= 2 ? ' · ' + t('{0} dagar i rad', streak) : '');
    text(c, rubrik, r.x + 18, r.y + 4, { big: true, color: C.ink });
    const mtxt = morgon.kind === 'mystery' ? t('I morgon: en överraskning') : t('I morgon: {0} kr', fmt(morgon.kr));
    text(c, fit(mtxt + (pv.bonus > 0 ? ' · ' + t('Bonus +{0} %', Math.round(pv.bonus * 100)) : ''), r.w - tw(rubrik, true) - 26), r.x + r.w, r.y + 4, { align: 'right', color: C.green });
    const cw = Math.floor((r.w - 6 * 3) / 7), y = r.y + 20;
    CARDS.forEach((card, i) => {
      const x = r.x + i * (cw + 3), cur = i === pv.ix, past = i < (gv.ix % 7) || (!ready && i === ((gv.ix + 6) % 7) && false);
      nine(c, cur && ready ? 'panel_note' : 'panel_paper', x, y, cw, 54, (cc, X, Y, W, H) => box(cc, X, Y, W, H, cur ? C.note : C.paper, C.ink));
      text(c, t('Dag {0}', i + 1), x + (cw >> 1), y + 4, { align: 'center', color: C.ink2 });
      icon(c, card.kind === 'mystery' ? 'gift' : card.kind === 'big' ? 'trophy' : 'coin', x + ((cw - 16) >> 1), y + 13);
      text(c, card.kind === 'mystery' ? '?' : fmt(card.kr), x + (cw >> 1), y + 33, { align: 'center' });
      if (card.rep) text(c, `+${card.rep}★`, x + (cw >> 1), y + 42, { align: 'center', color: C.ink2 });
      if (past) icon(c, 'check', x + cw - 14, y + 38);
    });
    if (ready) {
      button(c, r.x + (r.w >> 1) - 60, r.y + r.h - 24, 120, 22, t('Ta emot {0} kr', fmt(pv.kr)), () => {
        const save = G.activeSave();
        const got = claim(save);
        if (got) { play('gift'); G.persist(); M.show('reward', { title: t('Dagens belöning'), lines: [t('+{0} kr', fmt(got.kr)), got.rep ? t('+{0} rykte', got.rep) : null, got.happy ? t('Alla elever blir gladare!') : null].filter(Boolean), icon: 'gift' }); }
      }, { color: 'green', icon: 'gift', sound: false });
    } else text(c, t('Kom tillbaka i morgon för nästa kort!'), r.x + (r.w >> 1), r.y + r.h - 14, { big: true, align: 'center', color: C.ink2 });
  }
  // p102 (apprapporten 21 dec): butiken i flikar. «Förslag» överst visar det som passar läget just nu.
  const SHOP_FLIKAR = [
    { id: 'forslag', name: 'Förslag', icon: 'star' },
    { id: 'pengar', name: 'Pengar', icon: 'coin', keys: ['kassa1', 'kassa2', 'kassa3', 'kassa4'] },
    { id: 'varldar', name: 'Världar', icon: 'island', keys: ['kunskapson', 'idrottson'] },
    { id: 'paket', name: 'Paket', icon: 'gift', keys: ['valkommen', 'allt', 'starter', 'djurpaket', 'lyx', 'research', 'recruit'] },
  ];
  function shopForslag() {
    const ut = [], fran = G.shopFran || '';
    const add = (k) => { if (k && PRODUCTS[k] && !ut.includes(k) && !(PRODUCTS[k].once && owns(k)) && forSale(k)) ut.push(k); };
    if (M.data) add(M.data);                                   // öppnad på ett visst köp: det först
    if (G.offerOn?.()) add('valkommen');                       // välkomstpaketet när det gäller
    const S = G.activeSave?.();
    if ((S && S.cash < 2000) || /pengar|kassa|tomt|betyg/.test(fran)) add('kassa1');   // pengarna tar slut
    for (const w of WORLDS) if (w.iap && !G.levelOpen(w.levels[0])) { add(w.iap); break; }   // första låsta ön
    ['allt', 'djurpaket', 'lyx', 'kassa1', 'kassa2'].forEach(add);
    return ut.slice(0, 5);
  }
  function drawShop(c) {
    const r = panel(330, 210, t('Skolbutiken'));
    const tabH = 16, rowH = 32, ly = r.y + tabH + 3, lh = r.h - 26 - tabH - 3;   // apprapporten 17 dec (u6): två rader text per köp och «Återställ köp» längst ner i rutan
    const flik = M.shopFlik || 'forslag';
    const tabW = Math.floor((r.w + 4) / SHOP_FLIKAR.length) - 2;
    SHOP_FLIKAR.forEach((F, i) => {
      const x = r.x - 2 + i * (tabW + 2), on = flik === F.id;
      nine(c, on ? 'tab_on' : 'tab', x, r.y, tabW, tabH, (cc, X, Y, Ww, Hh) => box(cc, X, Y, Ww, Hh, on ? C.gold : C.paper2, C.ink));
      icon(c, F.icon, x + 4, r.y);
      text(c, fit(t(F.name), tabW - 25), x + 22, r.y + 6, { color: C.ink });
      ui.hit(x, r.y, tabW, tabH, () => { if (M.shopFlik === F.id) return; M.shopFlik = F.id; ui.resetScroll('m:shop'); play('tap'); G.st8('butik_flik:' + F.id); });
    });
    // Välkomstpaketet står alltid i butiken (granskaren ska hitta köpet); rutan och «{0} h kvar» bara i 72 h efter första stjärnan
    const F0 = SHOP_FLIKAR.find((F) => F.id === flik) || SHOP_FLIKAR[0];
    const keys = (F0.keys || shopForslag()).filter((k) => owns(k) || forSale(k));
    const s = ui.scroll('m:shop', r.x, ly, r.w, lh, keys.length * rowH); ui.liveScroll('m:shop');
    // öppnad på ett visst köp (kassans «+», ett låst föremål): rulla dit en gång så att det syns
    if (M.data && M.shopScrollFor !== M.data) { M.shopScrollFor = M.data; const i = keys.indexOf(M.data); if (i > 1) s.y = Math.min(s.max, (i - 1) * rowH); }
    if (!M.shopSeenT) M.shopSeenT = setTimeout(() => { for (const k of keys) if (PRODUCTS[k].isNew) seen('kop_' + k); M.shopSeenT = null; }, 2500);
    // p103: platsen följer med butik_oppnad så att tornet ser varifrån spelaren kom
    if (!M.shopOpened) { M.shopOpened = true; G.st8('butik_oppnad'); G.st8(('butik_oppnad:' + (G.shopFran || 'okand')).slice(0, 40)); }
    ui.clip(c, r.x - 2, ly, r.w + 4, lh);
    keys.forEach((k, i) => {
      const p = PRODUCTS[k], y = ly + i * rowH - s.y;
      const hl = M.data === k;
      if (k === 'allt' || hl) { c.fillStyle = hl ? '#fff3a8' : '#ffe9a0'; c.fillRect(r.x - 2, y, r.w + 4, rowH - 2); }
      icon(c, p.icon, r.x, y + 6);
      text(c, t(p.name), r.x + 18, y + 4, { big: true });
      // märken (G3): Populärast på Allt, Bäst värde på den största kassan, NY på de nya köpen, och erbjudandets tid
      const tag = k === 'allt' ? t('Populärast') : p.best ? t('Bäst värde') : p.offer && G.offerOn() ? t('{0} h kvar', Math.max(1, Math.ceil((72 * 3600e3 - (Date.now() - meta.offer)) / 3600e3))) : p.isNew && isNew('kop_' + k) ? t('NY') : null;
      if (tag) { const tx = r.x + 22 + tw(t(p.name), true), bw0 = tw(tag) + 6; c.fillStyle = C.ink; c.fillRect(tx - 1, y + 3, bw0 + 2, 9); c.fillStyle = p.offer || p.isNew && !p.best ? C.red : C.green; c.fillRect(tx, y + 4, bw0, 7); text(c, tag, tx + 3, y + 5, { color: '#fff' }); }
      { const dl = wrap(t(p.desc), r.w - 100); text(c, dl[0] || '', r.x + 18, y + 14, { color: C.ink2 }); if (dl[1]) text(c, fit(dl.slice(1).join(' '), r.w - 100), r.x + 18, y + 21, { color: C.ink2 }); }
      const own = p.once && owns(k);
      button(c, r.x + r.w - 74, y + 3, 72, 24, own ? '✓ ' + t('Upplåst') : priceText(k), async () => {
        if (own) return;
        G.st8('butik_tryck:' + k);
        const res = await buy(k);
        if (res === 'ok') { play('buy'); G.persist(); G.sim?.spawnPets(); G.metaCheck?.(); M.show('reward', { title: t('Tack för köpet!'), lines: [t(p.name), t(p.desc)], icon: p.icon }); }
        else if (res === 'web') G.toast(t('Köpen finns i appen'));
        else if (res === 'error') G.toast(t('Köpet gick inte igenom'));
      }, { color: own ? 'yellow' : 'green', disabled: own, big: false, sound: false });
    });
    ui.unclip(c);
    c.fillStyle = C.line; c.fillRect(r.x, ly + lh + 1, r.w, 1);
    { const ls = wrap(t('Engångsköp – inga prenumerationer. Köpen följer ditt Apple-konto.'), r.w - 110); ls.slice(0, 2).forEach((l, i) => text(c, l, r.x + 106, ly + lh + 6 + i * 8, { color: C.ink2 })); }
    button(c, r.x, ly + lh + 3, 100, 22, t('Återställ köp'), async () => { const n = await restore(); G.toast(n === 'web' ? t('Köpen finns i appen') : n === 'error' ? t('Gick inte just nu') : t('Återställt: {0}', n)); }, { color: 'blue', big: false });
  }
  // ---- händelsen «Kunskapsön öppnar» (1.4): dagens gåva och dagens uppdrag ----
  function drawEvent(c) {
    seen('event');
    const r = panel(330, 196, t(meta.ev?.namn || EVENT.name));
    const now = Date.now(), d = eventDay(now), left = eventDaysLeft(now);
    if (!eventActive(now)) { para(c, t('Händelsen är slut. Tack för att du var med!'), r.x, r.y + 4, r.w, { big: true }); return; }
    para(c, t('Kunskapsön har öppnat! Varje dag under händelsen finns en gåva och ett uppdrag. Konstskolan och Rymdakademin väntar.'), r.x, r.y, r.w, { color: C.ink2 });
    text(c, t('Dag {0} av {1} · {2} dagar kvar', d + 1, meta.ev?.dagar || EVENT.dagar, left), r.x, r.y + 24, { big: true, color: C.red });
    // gåvorna i rad
    const n = GAVOR.length, cw = Math.floor((r.w - (n - 1) * 3) / n), y = r.y + 36;
    GAVOR.forEach((kr, i) => {
      const x = r.x + i * (cw + 3), cur = i === d, got = !!meta.ev?.tog?.[i];
      nine(c, cur ? 'panel_note' : 'panel_paper', x, y, cw, 40, (cc, X, Y, W, H) => box(cc, X, Y, W, H, cur ? C.note : C.paper, C.ink));
      text(c, t('Dag {0}', i + 1), x + (cw >> 1), y + 3, { align: 'center', color: C.ink2 });
      icon(c, i === n - 1 ? 'trophy' : 'gift', x + ((cw - 16) >> 1), y + 11);
      text(c, fmt(kr), x + (cw >> 1), y + 30, { align: 'center' });
      if (got) icon(c, 'check', x + cw - 14, y + 26);
    });
    const save = G.activeSave();
    if (giftOpen(now)) button(c, r.x, y + 44, 130, 20, t('Ta emot {0} kr', fmt(GAVOR[Math.min(d, n - 1)])), () => {
      const kr = takeGift(); if (!kr || !save) return;
      save.cash += kr; play('gift'); G.persist(); G.st8('handelse_gava');
      M.show('reward', { title: t(EVENT.name), lines: [t('+{0} kr', fmt(kr))], icon: 'gift' });
    }, { color: 'green', icon: 'gift', sound: false });
    else text(c, t('Dagens gåva är hämtad'), r.x, y + 50, { color: C.green });
    // dagens uppdrag
    const has = (type) => !!G.sim && [...G.sim.w.rooms.values()].some((q) => q.type === type);
    const m = mission(G.sim?.S, has, (G.sim?.petIds?.() || []).length > 0, now);
    const my = y + 70;
    text(c, t('Dagens uppdrag'), r.x, my, { big: true });
    if (!m) { text(c, t('Starta en skola för att få dagens uppdrag'), r.x, my + 12, { color: C.ink2 }); return; }
    text(c, fit(t(m.u.txt, fmt(m.u.n)), r.w - 90), r.x, my + 12, { color: C.ink2 });
    bar(c, r.x, my + 22, Math.min(160, r.w - 100), m.have / m.u.n, m.klar ? C.green2 : C.gold, 5);
    text(c, `${fmt(m.have)}/${fmt(m.u.n)}`, r.x + Math.min(160, r.w - 100) + 4, my + 21, { color: C.ink2 });
    if (m.klar && !m.tagen) button(c, r.x + r.w - 84, my + 6, 84, 20, t('+{0} kr', fmt(MISSION_KR)), () => {
      const kr = takeMission(); if (!kr || !save) return;
      save.cash += kr; save.rep = Math.min(100, (save.rep || 0) + 1); play('star'); G.persist(); G.happy('uppdrag'); G.st8('handelse_uppdrag');
      M.show('reward', { title: t('Uppdraget klart!'), lines: [t('+{0} kr', fmt(kr)), t('+{0} rykte', 1)], icon: 'trophy' });
    }, { color: 'green', big: false, sound: false });
    else if (m.tagen) text(c, t('Klart! Nytt uppdrag i morgon.'), r.x + r.w, my + 12, { align: 'right', color: C.green });
  }
  G.missionReady = () => { const e = meta.ev; return !!(e?.upp && e.upp.klar && !e.upp.tagen); };
  // ---- Välkomstpaketet (G2): visas en gång när erbjudandet startar ----
  function drawOffer(c) {
    const r = panel(260, 130, t('Välkomstpaketet'));
    icon(c, 'gift', r.x, r.y);
    para(c, t('Tack för att du spelar! Ett erbjudande bara för dig: 8 000 kr och katten Smulan, som går runt i alla dina skolor.'), r.x + 20, r.y, r.w - 20, { color: C.ink });
    text(c, t('Gäller i 72 timmar'), r.x + 20, r.y + 40, { color: C.red });
    button(c, r.x, r.y + r.h - 22, (r.w >> 1) - 2, 20, priceText('valkommen'), async () => {
      setKopFran('erbjudande'); const res = await buy('valkommen');
      if (res === 'ok') { play('buy'); G.persist(); G.sim?.spawnPets(); G.metaCheck?.(); M.show('reward', { title: t('Tack för köpet!'), lines: [t('Välkomstpaketet'), t('+{0} kr', fmt(8000))], icon: 'gift' }); }
      else if (res === 'web') G.toast(t('Köpen finns i appen'));
    }, { color: 'green', sound: false });
    button(c, r.x + (r.w >> 1) + 2, r.y + r.h - 22, (r.w >> 1) - 2, 20, t('Inte nu'), M.hide, { color: 'yellow' });
  }
  function drawMore(c) {
    const r = panel(320, 210, t('Fler spel från 8bitcat'));
    const list = FLER.appar;
    const cols = 2, cw = Math.floor((r.w - 4) / cols), rowH = 30;
    const rows = Math.ceil(list.length / cols);
    const s = ui.scroll('m:more', r.x, r.y, r.w, r.h, rows * rowH); ui.liveScroll('m:more');
    ui.clip(c, r.x - 2, r.y, r.w + 4, r.h);
    list.forEach((g, i) => {
      const x = r.x + (i % cols) * (cw + 4), y = r.y + Math.floor(i / cols) * rowH - s.y;
      const ic = moreIcon(g);
      c.fillStyle = C.ink; c.fillRect(x, y + 1, 26, 26);
      if (ic) c.drawImage(ic, x + 1, y + 2);
      para(c, g.namn, x + 30, y + 6, cw - 34, { color: C.ink });
      ui.hit(x, y, cw, rowH - 2, () => { G.st8('fler_spel_tryck'); openUrl(g.url || storeUrl(g.id)); });
    });
    ui.unclip(c);
  }
  function drawNotis(c) {
    // frågan kommer efter första stjärnan och lovar något konkret; «Inte nu» är en grå länk (apprapporten 21 dec, m102)
    const r = panel(260, 96, t('Påminnelser?'), false);
    const now = Date.now(), ready = giftReady(now), pv = preview(now);
    const morgon = CARDS[ready ? (pv.ix + 1) % 7 : gv.ix % 7];
    const vad = morgon.kind === 'mystery' ? t('en överraskning') : t('{0} kr', fmt(morgon.kr));
    text(c, fit(t('I morgon väntar {0}', vad), r.w), r.x, r.y + 4, { big: true, color: C.ink });
    para(c, t('Vill du få en påminnelse när den är klar och när eleverna behöver hjälp? Högst en gång om dagen.'), r.x, r.y + 20, r.w, { big: false, color: C.ink2 });
    const bw = r.w - 74;
    button(c, r.x, r.y + r.h - 24, bw, 22, t('Ja, påminn mig'), () => { M.hide(); askOnce(); }, { color: 'green', icon: 'bell' });
    const nx = r.x + bw + 4, nw = r.w - bw - 4, ny = r.y + r.h - 24;
    text(c, t('Inte nu'), nx + (nw >> 1), ny + 8, { align: 'center', color: C.grey });
    c.fillStyle = C.grey; c.fillRect(nx + (nw >> 1) - (tw(t('Inte nu')) >> 1), ny + 15, tw(t('Inte nu')), 1);
    ui.hit(nx, ny, nw, 22, () => { M.hide(); declineAsk(); });
  }
  function drawReward(c) {
    const d = M.data || {}, W = ui.W, H = ui.H;
    const pw = 220, ph = 40 + (d.lines?.length || 0) * 11 + 24, px = (W - pw) >> 1, py = (H - ph) >> 1;
    chalkPanel(c, px, py, pw, ph);
    if (d.icon) icon(c, d.icon, (W >> 1) - 8, py + 6);
    text(c, d.title || '', W >> 1, py + 26, { big: true, align: 'center', color: C.gold });
    (d.lines || []).forEach((l, i) => text(c, fit(l, pw - 12), W >> 1, py + 40 + i * 11, { align: 'center', color: C.chalk }));
    const tt = performance.now() / 1000;
    for (let i = 0; i < 24; i++) { const a = i * 2.6 + tt * 1.5, rr = 30 + (tt * 50 + i * 9) % 90; c.fillStyle = ['#ffe272', '#dc4c44', '#58a2e4', '#6cc04e', '#f08eaa'][i % 5]; c.fillRect(Math.round((W >> 1) + Math.cos(a) * rr * 1.5), Math.round((H >> 1) + Math.sin(a) * rr * 0.6), 2, 2); }
    text(c, t('Tryck för att fortsätta'), W >> 1, py + ph - 9, { align: 'center', color: C.chalkDim });
  }
  return M;
}

// ---------- startskärmen ----------
export function makeStart(G) {
  const sc = { demo: G.makeDemo() };
  miljo('meny');
  // dagens belöning öppnas av sig själv första gången varje dag (apprapporten 17 dec, m18) – inte innan man har en skola
  try {
    const idag = new Date().toDateString();
    if (giftReady() && G.lastLevel() !== null && localStorage.getItem('schooltycoon.gavaAuto') !== idag) {
      localStorage.setItem('schooltycoon.gavaAuto', idag);
      setTimeout(() => { if (!G.menus.open && G.scene === sc) G.menus.show('gift'); }, 900);
    }
  } catch { /* privat läge */ }
  sc.draw = (c, dt, layers) => {
    const W = ui.W, H = ui.H;
    if (sc.demo) {
      sc.demo.sim.update(dt);
      layers.world(sc.demo.cam, (wc) => drawWorld(wc, sc.demo.sim, sc.demo.cam, { w: W / sc.demo.cam.z, h: H / sc.demo.cam.z }));
    }
    layers.ui((c2) => {
      c2.fillStyle = 'rgba(38,22,30,0.25)'; c2.fillRect(0, 0, W, H);
      const L0 = ui.safeL + 8;
      // loggan
      const logo = uiImg('logo');
      const pw = Math.min(170, W * 0.42);
      chalkPanel(c2, L0, 8, pw, H - 16);
      if (logo) { const sc2 = Math.max(1, Math.floor((pw - 12) / logo.width)); const lw = logo.width * sc2; c2.drawImage(logo, L0 + ((pw - lw) >> 1), 16, lw, logo.height * sc2); }
      else text(c2, 'SCHOOL TYCOON', L0 + (pw >> 1), 24, { big: true, align: 'center', color: C.gold });
      let y = 16 + (logo ? logo.height * Math.max(1, Math.floor((pw - 12) / logo.width)) : 20) + 8;
      const bw = pw - 16, x = L0 + 8;
      const has = G.lastLevel() !== null;
      button(c2, x, y, bw, 26, has ? t('Fortsätt') : t('Spela'), () => G.play(), { color: 'green', icon: 'play' }); y += 30;
      button(c2, x, y, bw, 24, t('Skolor'), () => G.goto('map'), { icon: 'trophy' }); y += 27;
      button(c2, x, y, bw, 24, t('Tävla med kompisar'), () => G.menus.show('tavla'), { icon: 'friends', color: 'blue' });
      if (G.V.state.fragor.length) { c2.fillStyle = C.ink; c2.fillRect(x + bw - 7, y - 1, 7, 7); c2.fillStyle = C.red; c2.fillRect(x + bw - 6, y, 5, 5); }
      y += 28;
      // fyra knappar med text under (apprapporten 17 dec, u2): hela rutan med texten är träffytan, ≈ 44 pt eller mer
      const gr = giftReady();
      const ib = Math.floor((bw - 9) / 4);
      [['gift', t('Gåva'), () => G.menus.show('gift'), gr], ['bag', t('Butik'), () => G.openShop(null, 'start')], ['games', t('Fler spel'), () => G.menus.show('more')], ['gear', t('Inställn.'), () => G.menus.show('settings')]].forEach(([ic, lab, f, dot], i) => {
        const bx = x + i * (ib + 3), pr = isDown(bx, y, ib, 34) ? 1 : 0;
        nine(c2, 'btn_yellow' + (pr ? '_down' : ''), bx, y + pr, ib, 24);
        icon(c2, ic, bx + ((ib - 16) >> 1), y + 4 + pr);
        if (dot) { c2.fillStyle = C.ink; c2.fillRect(bx + ib - 7, y - 1, 7, 7); c2.fillStyle = C.red; c2.fillRect(bx + ib - 6, y, 5, 5); }
        text(c2, fit(lab, ib + 2), bx + (ib >> 1), y + 27, { align: 'center', color: C.chalk });
        ui.hit(bx, y, ib, 34, f);
      });
      y += 38;
      // sviten syns alltid: dagar i rad, eller en påminnelse om att gåvan kommer varje dag
      const sn = gr ? streakNow() : gv.streak;
      icon(c2, 'fire', x, y - 4);
      text(c2, fit(sn > 0 ? t('{0} dagar i rad', sn) : t('Ny gåva varje dag'), bw - 20), x + 18, y + 2, { color: C.gold });
      if (julAktiv() && !APP.vantar) text(c2, t('God jul!'), L0 + (pw >> 1), H - 30, { big: true, align: 'center', color: C.gold });
      else if (vinterAktiv() && !APP.vantar) text(c2, t('Vintersportvecka!'), L0 + (pw >> 1), H - 30, { big: true, align: 'center', color: C.gold });
      text(c2, versionText(), L0 + (pw >> 1), H - 16, { align: 'center', color: C.chalk });
      if (APP.vantar) text(c2, t('Version {0} är hämtad – starta om appen', APP.vantar), L0 + (pw >> 1), H - 26, { align: 'center', color: C.gold });
    });
  };
  return sc;
}

// ---------- skolkartan (progressionen) ----------
export function makeMap(G) {
  const sc = { world: LEVELS[G.lastLevel() ?? 0]?.world || 'stad' };
  miljo('meny');
  sc.draw = (c, dt, layers) => {
    layers.ui((c2) => {
      const W = ui.W, H = ui.H;
      // bakgrund: griffeltavla med kritlinjer
      c2.fillStyle = '#233c38'; c2.fillRect(0, 0, W, H);
      c2.fillStyle = '#2f4f46'; for (let y = 0; y < H; y += 2) c2.fillRect(0, y, W, 1);
      const r0 = paperPanel(c2, ui.safeL + 8, 18, W - ui.safeL - ui.safeR - 16, H - 26, t('Skolorna'), () => G.goto(G.prevScene || 'start'));
      // världarna (1.4): Skolstaden och Kunskapsön som flikar
      // fritt bygge (apprapporten 17 dec, s3): en egen flik när första stjärnan är tagen
      const flikar = G.frittOpen() ? [...WORLDS, { id: 'fritt', name: 'Fritt bygge', icon: 'hammer', isNew: true }] : WORLDS;
      const tabW = Math.min(150, Math.floor((r0.w + 8) / flikar.length) - 2);
      flikar.forEach((Wd, i) => {
        const x = r0.x - 4 + i * (tabW + 2), on = sc.world === Wd.id;
        nine(c2, on ? 'tab_on' : 'tab', x, r0.y, tabW, 16, (cc, X, Y, Ww, Hh) => box(cc, X, Y, Ww, Hh, on ? C.gold : C.paper2, C.ink));
        icon(c2, Wd.icon, x + 4, r0.y);
        text(c2, t(Wd.name), x + 23, r0.y + 6, { color: C.ink });
        // röd prick i stället för «NY», som i Mål-rutan (apprapporten 21 dec, u104)
        if (Wd.isNew && isNew('varld_' + Wd.id)) { c2.fillStyle = C.ink; c2.fillRect(x + tabW - 8, r0.y - 1, 8, 8); c2.fillStyle = C.red; c2.fillRect(x + tabW - 7, r0.y, 6, 6); }
        ui.hit(x, r0.y, tabW, 16, () => { sc.world = Wd.id; if (Wd.isNew) seen('varld_' + Wd.id); play('tap'); });
      });
      const r = { x: r0.x, y: r0.y + 18, w: r0.w, h: r0.h - 18 };
      if (sc.world === 'fritt' && G.frittOpen()) { ritaFritt(c2, r); return; }
      const world = WORLDS.find((x) => x.id === sc.world) || WORLDS[0];
      const idxs = world.levels;
      const n = Math.max(idxs.length, 3), cw = Math.floor((r.w - (n - 1) * 4) / n);
      // Kunskapsön låst: hur man öppnar den
      if (world.iap && !G.levelOpen(idxs[0])) {
        const ix = r.x + idxs.length * (cw + 4);
        // u104: köpknappen säger pris och innehåll, och vägen utan köp står med hur långt man har kvar
        const iw = r.x + r.w - ix, prev = idxs[0] - 1, harSt = G.levelStars(prev).filter(Boolean).length;
        text(c2, fit(t(world.name), iw), ix, r.y + 6, { big: true, color: C.ink });
        button(c2, ix, r.y + 20, Math.min(160, iw), 30, t('Öppna nu · {0}', priceText(world.iap)), () => G.openShop(world.iap, 'varld'), { color: 'blue', icon: world.icon, big: true, sub: t('Båda skolorna + {0} kr', fmt(PRODUCTS[world.iap]?.cash || 0)) });
        para(c2, t('Eller gratis: en stjärna i {0}.', t(LEVELS[prev].name)), ix, r.y + 60, iw, { color: C.ink2, lh: 7 });
        text(c2, G.levelOpen(prev) ? t('Du har {0} av 1', harSt) : t('Den skolan är inte öppen än'), ix, r.y + 76 + (tw(t('Eller gratis: en stjärna i {0}.', t(LEVELS[prev].name))) > iw ? 7 : 0), { color: harSt ? C.green : C.red });
      }
      idxs.forEach((i, col) => {
        const L = LEVELS[i];
        const x = r.x + col * (cw + 4), y = r.y + 4, h = r.h - 8;
        const open = G.levelOpen(i), st = G.levelStars(i), save = G.hasSave(i);
        nine(c2, open ? 'panel_note' : 'panel_paper', x, y, cw, h, (cc, X, Y, Wd, Hd) => box(cc, X, Y, Wd, Hd, open ? C.note : C.paper2, C.ink));
        text(c2, String(i + 1), x + 4, y + 4, { big: true, color: C.ink2 });
        para(c2, t(L.name), x + 4, y + 16, cw - 8, { big: true, lh: 10, color: open ? C.ink : C.grey });
        stars(c2, x + ((cw - 38) >> 1), y + 44, st.filter(Boolean).length, 3, 12);
        let yy = y + 60;
        L.goals.forEach((g, k) => { icon(c2, st[k] ? 'star' : 'star_empty', x + 3, yy - 2, 8); para(c2, t(GOAL_TEXT[g.t], fmt(g.n)), x + 13, yy, cw - 16, { color: C.ink2, lh: 6 }); yy += 15; });
        if (!open) { icon(c2, 'lock', x + ((cw - 16) >> 1), y + h - 40); para(c2, t('Klara en stjärna i föregående skola'), x + 4, y + h - 22, cw - 8, { color: C.grey, lh: 6 }); return; }
        button(c2, x + 3, y + h - 22, cw - 6, 19, save ? t('Fortsätt') : t('Starta'), () => G.playLevel(i), { color: 'green', big: false });
        if (save) button(c2, x + 3, y + h - 40, cw - 6, 15, t('Börja om'), () => { if (sc.confirm === i) { G.playLevel(i, true); } else { sc.confirm = i; G.toast(t('Tryck igen för att börja om skolan')); } }, { color: 'red', big: false });
      });
    });
  };
  // fritt bygge: varje öppen skola som en rad, med en miljon i kassan och utan mål
  function ritaFritt(c2, r) {
    para(c2, t('Bygg drömskolan utan mål och utan stress: {0} kr i kassan. Din vanliga skola och dina stjärnor påverkas inte.', fmt(1000000)), r.x + 4, r.y + 6, r.w - 8, { color: C.ink2, lh: 7 });
    const oppna = LEVELS.map((L, i) => i).filter((i) => G.levelOpen(i));
    const kol = oppna.length > 4 ? 2 : 1, rw = Math.floor((r.w - 8 - (kol - 1) * 6) / kol), rh = 24;
    oppna.forEach((i, k) => {
      const x = r.x + 4 + (k % kol) * (rw + 6), y = r.y + 30 + Math.floor(k / kol) * (rh + 4);
      const har = G.hasFritt(i);
      nine(c2, 'panel_note', x, y, rw, rh, (cc, X, Y, Wd, Hd) => box(cc, X, Y, Wd, Hd, C.note, C.ink));
      const bw = Math.min(90, Math.floor(rw * 0.42));
      para(c2, t(LEVELS[i].name), x + 5, y + 4, rw - bw - 12, { color: C.ink, lh: 7 });
      stars(c2, x + 5, y + rh - 10, G.levelStars(i).filter(Boolean).length, 3, 8);   // u104: skolans stjärnor på raden
      button(c2, x + rw - bw - 3, y + 3, bw, rh - 6, har ? t('Fortsätt') : t('Bygg fritt'), () => G.playLevel(i, false, true), { color: har ? 'green' : 'blue', icon: 'hammer' });
    });
  }
  return sc;
}
