// Händelsen som lanserar Kunskapsön (1.4, bonus 11 + E5): «Kunskapsön öppnar» pågår i 7 dagar från första starten
// med den här versionen. Varje dag finns en gåva (kr till skolan som spelas) och ett dagsuppdrag. Samma händelse
// finns som In-App Event i App Store (app/tools/asc-event.mjs, bilderna i app/store/event/kunskapson/).
// Styrbart utan bygge (G4): WEB/event.json kan sätta { id, start: 'YYYY-MM-DD', dagar } för en ny händelse.
import { meta, saveMeta } from './meta.js';
import { WEB } from './config.js';

export const EVENT = { id: 'kunskapson', name: 'Kunskapsön öppnar', dagar: 7 };
export const GAVOR = [500, 800, 1200, 1500, 2000, 2500, 4000];
const DAG = 864e5;
const dagNr = (ms) => Math.floor((ms - new Date(ms).getTimezoneOffset() * 6e4) / DAG);

// uppdragen: mäts som skillnad i skolans siffror sedan uppdraget började (S = sparfilen som spelas)
export const UPPDRAG = [
  { id: 'bota', txt: 'Hjälp {0} elever med krämpor', n: 3, v: (S) => S.stats?.cured || 0 },
  { id: 'kultur', txt: '{0} besök i Musik- eller Bildsalen', n: 8, v: (S) => S.stats?.culture || 0, kravRum: ['music', 'art'] },
  { id: 'klappa', txt: 'Klappa skoldjuren {0} gånger', n: 5, v: (S) => S.stats?.petted || 0, kravDjur: true },
  { id: 'automat', txt: 'Sälj snacks för {0} kr', n: 150, v: (S) => S.stats?.vend || 0 },
  { id: 'dagar', txt: 'Spela {0} skoldagar', n: 2, v: (S) => S.day || 0 },
];

export function startEvent(now = Date.now()) {
  if (!meta.ev || meta.ev.id !== EVENT.id) { meta.ev = { id: EVENT.id, start: dagNr(now), tog: {}, upp: null }; saveMeta(); }
  // servern kan flytta händelsen (G4): event.json på webben
  try {
    fetch(WEB + 'event.json', { cache: 'no-cache' }).then((r) => (r.ok ? r.json() : null)).then((j) => {
      if (j && 'jul' in j) { meta.jul = j.jul; saveMeta(); }   // julavslutningen (js/jul.js): false = av, { fran, till }
      if (j && 'vinter' in j) { meta.vinter = j.vinter; saveMeta(); }   // Vintersportveckan (js/vinter.js): false = av, { fran, till }
      if (!j?.id || !j.start) return;
      const s = dagNr(Date.parse(j.start + 'T12:00:00'));
      if (j.id !== meta.ev.id) { meta.ev = { id: j.id, start: s, tog: {}, upp: null, namn: j.namn || null }; }
      else meta.ev.start = s;
      if (j.dagar) meta.ev.dagar = j.dagar;
      saveMeta();
    }).catch(() => {});
  } catch { /* ingen fetch */ }
}
const ev = () => meta.ev;
export function eventDay(now = Date.now()) { const e = ev(); return e ? dagNr(now) - e.start : -1; }   // 0 = första dagen
export const eventActive = (now = Date.now()) => { const d = eventDay(now); return d >= 0 && d < (ev()?.dagar || EVENT.dagar); };
export const eventDaysLeft = (now = Date.now()) => (ev()?.dagar || EVENT.dagar) - eventDay(now);
export const giftOpen = (now = Date.now()) => eventActive(now) && !ev().tog[eventDay(now)];
export function takeGift(now = Date.now()) {
  if (!giftOpen(now)) return 0;
  const d = eventDay(now);
  ev().tog[d] = true; saveMeta();
  return GAVOR[Math.min(d, GAVOR.length - 1)];
}

// dagens uppdrag: ett nytt varje dag (det första som passar skolan, roterat efter dagen)
export function mission(S, hasRoom, hasPets, now = Date.now()) {
  if (!eventActive(now) || !S) return null;
  const d = eventDay(now), e = ev();
  if (!e.upp || e.upp.d !== d || (e.upp.lvl !== S.level && !e.upp.klar)) {
    const ok = UPPDRAG.filter((u) => (!u.kravRum || u.kravRum.some(hasRoom)) && (!u.kravDjur || hasPets));
    const u = ok[d % ok.length];
    e.upp = { d, id: u.id, lvl: S.level, bas: u.v(S), klar: false, tagen: false }; saveMeta();
  }
  const u = UPPDRAG.find((x) => x.id === e.upp.id);
  const have = Math.max(0, u.v(S) - e.upp.bas);
  if (!e.upp.klar && have >= u.n && e.upp.lvl === S.level) { e.upp.klar = true; saveMeta(); }
  return { u, have: Math.min(have, u.n), klar: e.upp.klar, tagen: e.upp.tagen };
}
export const MISSION_KR = 1000;
export function takeMission() { const e = ev(); if (!e?.upp?.klar || e.upp.tagen) return 0; e.upp.tagen = true; saveMeta(); return MISSION_KR; }
