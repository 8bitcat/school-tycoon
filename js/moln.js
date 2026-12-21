// Molnsparning (1.2, apprapporten 21 dec, s107): skolorna, framstegen och köpen sparas i iCloud (nyckel-värde-lagret,
// via Game Center-pluginens icloudGet/icloudSet), så att de följer med till en ny telefon eller iPad med samma Apple-ID.
// - Allt under «schooltycoon.» utom enhetens egna inställningar (språk, ljud, notiser m.m.) läggs i ett paket, «spar».
// - Varje sparning laddar upp paketet, högst var 15:e sekund, och direkt när appen läggs undan.
// - Vid start: finns ett nyare paket från en annan enhet hämtas det direkt om den här enheten inte har någon skola,
//   annars frågar spelet först. Nej behåller skolan här, och den laddas upp i stället.
// - Äldre appbyggen saknar metoderna: då händer ingenting (självuppdateringen når även dem).
import { VERSION } from './config.js';

const KEY = 'schooltycoon.moln', MOLN = 'spar';
const UTAN = new Set(['schooltycoon.seeded', 'schooltycoon.lang', 'schooltycoon.ljud', 'schooltycoon.musik', 'schooltycoon.miljo',
  'schooltycoon.rate', 'schooltycoon.notis', 'schooltycoon.gc', 'schooltycoon.gavaAuto', KEY]);
const plug = () => {
  try {
    if (window.__molnTest) return window.__molnTest;   // låtsaspluginen i provet
    const C = window.Capacitor;
    return C?.isNativePlatform?.() ? C.Plugins?.GameCenter || null : null;
  } catch { return null; }
};
const las = () => { try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch { return {}; } };
const skriv = (v) => { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch { /* ok */ } };
function samla() {
  const d = {};
  for (let i = 0; i < localStorage.length; i++) {
    const k = localStorage.key(i);
    if (k && k.startsWith('schooltycoon.') && !UTAN.has(k)) d[k] = localStorage.getItem(k);
  }
  return d;
}
const harSkola = (d) => Object.keys(d).some((k) => k.startsWith('schooltycoon.save.'));

let igang = false, timer = 0, senast = 0;
export const molnLage = () => ({ igang, senast });

// fraga(paket) → Promise<boolean>: ska skolan från iCloud ersätta den här?
export async function startMoln(fraga) {
  const p = plug();
  if (!p?.icloudGet) return null;
  const m = las();
  if (!m.enhet) { m.enhet = Math.random().toString(36).slice(2, 10); skriv(m); }
  let r;
  try { r = await p.icloudGet({ key: MOLN }); } catch { return null; }   // äldre bygge utan metoden
  if (!r?.ok) return null;
  igang = true;
  let c = null;
  try { c = r.value ? JSON.parse(r.value) : null; } catch { c = null; }
  if (!c?.data || c.enhet === m.enhet || !(c.t > (m.t || 0))) { molnSpara(true); return 'uppladdad'; }
  const lokal = samla();
  const hamta = !harSkola(lokal) || await fraga(c);
  if (!hamta) { m.t = c.t; skriv(m); molnSpara(true); return 'behallen'; }
  for (const k of Object.keys(lokal)) if (!(k in c.data)) localStorage.removeItem(k);
  for (const [k, v] of Object.entries(c.data)) { try { localStorage.setItem(k, v); } catch { /* full */ } }
  m.t = c.t; skriv(m);
  try { sessionStorage.setItem('schooltycoon.molnHamtad', '1'); } catch { /* ok */ }
  location.reload();
  return 'hamtad';
}
// efter varje sparning (nu = direkt, t.ex. när appen läggs undan)
export function molnSpara(nu = false) {
  if (!igang) return;
  clearTimeout(timer);
  const vant = nu ? 0 : Math.max(0, senast + 15000 - Date.now());
  timer = setTimeout(async () => {
    const p = plug(); if (!p?.icloudSet) return;
    const m = las(), t = Date.now();
    const paket = JSON.stringify({ t, enhet: m.enhet, v: VERSION, data: samla() });
    if (paket.length > 900000) return;   // iCloud tar högst 1 MB
    senast = t;
    try { const r = await p.icloudSet({ key: MOLN, value: paket }); if (r?.ok !== false) { m.t = t; skriv(m); } } catch { /* nästa gång */ }
  }, vant);
}
export function molnHamtad() {
  try { if (sessionStorage.getItem('schooltycoon.molnHamtad')) { sessionStorage.removeItem('schooltycoon.molnHamtad'); return true; } } catch { /* ok */ }
  return false;
}
