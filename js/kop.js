// Köpen i appen: vilka produkter som finns och vad som är köpt.
// Det köpta sparas för sig (schooltycoon.kop), inte i sparfilen, så att «Börja om» aldrig tar bort ett köp.
// Skolkassorna och startpaketets pengar går till skolan som spelas just nu (eller nästa nya spel, om ingen finns).
// Inget köp låser progressionen: allt går att klara utan att betala, köpen gör det bara snabbare.
import { petUnlock } from './meta.js';
export const KOP_KEY = 'schooltycoon.kop';

// usd = reservpriset som visas tills StoreKit har svarat (StoreKit visar spelarens egen valuta)
export const PRODUCTS = {
  allt: { once: true, usd: '$3.99', cash: 5000, gives: ['starter', 'research', 'recruit'], name: 'Allt', desc: 'Startpaketet, forskningsbidraget och toppkandidaterna', icon: 'trophy' },
  starter: { once: true, usd: '$1.99', cash: 5000, name: 'Startpaketet', desc: '5 000 kr i skolkassan och statyn Guldäpplet (+trivsel, +rykte)', icon: 'apple' },
  research: { once: true, usd: '$1.99', name: 'Forskningsbidraget', desc: 'Labbet forskar 50 % snabbare i alla skolor', icon: 'flask' },
  recruit: { once: true, usd: '$1.99', name: 'Toppkandidater', desc: 'Bland de sökande finns alltid en med fem stjärnor', icon: 'teacher' },
  kassa1: { usd: '$1.99', cash: 5000, name: 'Liten skolkassa', desc: '5 000 kr i skolkassan', icon: 'coin' },
  kassa2: { usd: '$3.99', cash: 15000, name: 'Skolkassa', desc: '15 000 kr i skolkassan', icon: 'coin' },
  kassa3: { usd: '$9.99', cash: 50000, name: 'Kommunens bidrag', desc: '50 000 kr i skolkassan', icon: 'bag' },
  // Kunskapsön (1.4): samma prisnivåer som butiken; köpen som redan är ute har kvar sina priser
  idrottson: { once: true, usd: '$3.99', cash: 10000, isNew: true, name: 'Idrottsön', desc: 'Öppna Idrottsöns två skolor direkt + 10 000 kr i skolkassan', icon: 'ball' },
  kunskapson: { once: true, usd: '$3.99', cash: 10000, isNew: true, name: 'Kunskapsön', desc: 'Öppna Kunskapsöns två skolor direkt + 10 000 kr i skolkassan', icon: 'island' },
  djurpaket: { once: true, usd: '$1.99', pets: ['cat', 'rabbit', 'dog', 'turtle'], isNew: true, name: 'Skoldjurspaketet', desc: 'Alla fyra skoldjuren direkt: katt, kanin, hund och sköldpadda', icon: 'paw' },
  valkommen: { once: true, usd: '$0.99', cash: 8000, pets: ['cat'], offer: true, name: 'Välkomstpaketet', desc: '8 000 kr och katten Smulan', icon: 'gift' },
  lyx: { once: true, usd: '$1.99', isNew: true, name: 'Lyxpaketet', desc: 'Marmorfontän, regnbågsbänkar och skoluniformer till eleverna', icon: 'star' },
  kassa4: { usd: '$19.99', cash: 200000, best: true, isNew: true, name: 'Statsbudgeten', desc: '200 000 kr i skolkassan – bäst värde', icon: 'bag' },
};
export const ORDER = ['valkommen', 'allt', 'kunskapson', 'idrottson', 'djurpaket', 'lyx', 'starter', 'research', 'recruit', 'kassa1', 'kassa2', 'kassa3', 'kassa4'];

function read() {
  try { const k = JSON.parse(localStorage.getItem(KOP_KEY) || '{}'); return { own: k.own || {}, tx: k.tx || [], cash: k.cash || 0 }; } catch { return { own: {}, tx: [], cash: 0 }; }
}
export const kop = read();
export function persistKop() { try { localStorage.setItem(KOP_KEY, JSON.stringify(kop)); } catch { /* ingen lagring */ } }
// «Allt» ger startpaketet, forskningsbidraget och toppkandidaterna också
export const owns = (k) => !!kop.own[k] || (k !== 'allt' && !!kop.own.allt && (PRODUCTS.allt.gives.includes(k)));

// main.js kopplar in den pågående sparfilen
let getSave = () => null, saveNow = () => {};
export function bindSave(get, persist) { getSave = get; saveNow = persist; }

// kassa som köptes utan sparfil läggs i nästa nya spel
export function claimPendingCash(s) {
  if (!s || !kop.cash) return;
  s.cash += kop.cash; kop.cash = 0; persistKop();
}

// ger köpet; → true om något nytt gavs
export function grantProduct(k) {
  const p = PRODUCTS[k];
  if (!p) return false;
  if (p.once && kop.own[k]) return false;
  if (p.once) kop.own[k] = true;
  for (const id of p.pets || []) petUnlock(id);
  if (p.cash) {
    const s = getSave();
    if (s) { s.cash += p.cash; saveNow(); } else kop.cash += p.cash;
  }
  persistKop();
  return true;
}
