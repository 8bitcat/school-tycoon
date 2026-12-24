// Köpen i App Store (StoreKit 2 via @capgo/native-purchases, samma tillägg som Santa Surfer och Kurvkungen).
// Produkterna skapas i App Store Connect med app/tools/asc-iap.mjs (id io.eightbitcat.schooltycoon.<nyckel>).
// Engångsköpen går att återställa; kassapåsarna är förbrukningsköp och bokförs per transaktions-id, så att samma
// köp aldrig ger kassa två gånger. Webben har inga köp ("Finns i appen"). ?testkop=1 låtsas köpa (testerna).
import { kop, persistKop, grantProduct, PRODUCTS } from './kop.js';

const PFX = 'io.eightbitcat.schooltycoon.';
const consumable = (k) => !PRODUCTS[k]?.once;
const TEST = (() => { try { return new URLSearchParams(location.search).has('testkop'); } catch { return false; } })();
const plug = () => { try { return window.Capacitor?.isNativePlatform?.() ? window.Capacitor.Plugins?.NativePurchases || null : null; } catch { return null; } };
export const canBuy = () => !!plug() || TEST;
const prices = {};
const st8 = (h) => { try { window.stats8?.h(h); } catch { /* ingen statistik */ } };
// mätningen hela vägen till köpet (apprapporten 17 dec, p1): produkt + pris och varifrån butiken öppnades
let kopFran = 'okand';
export const setKopFran = (f) => { kopFran = String(f || 'okand').replace(/[^a-z0-9_]/g, '').slice(0, 20) || 'okand'; };
const kopat = (k) => { st8('kop'); st8(('kop:' + k + ':' + String(PRODUCTS[k]?.usd || '').replace(/[^0-9.]/g, '')).slice(0, 40)); st8(('kop_fran:' + kopFran).slice(0, 40)); };
let kopPagar = false;                                    // ett köp via buy() pågår (statistiken räknar det där)
export const priceText = (k) => prices[k] || (plug() ? '...' : PRODUCTS[k].usd);   // kopkollen: inget pris förrän App Store har svarat
// 1.1-köpen (isNew/offer) finns hos Apple först när 1.1 är godkänd. I appen visas de bara när App Store gav ett pris,
// så att en 1.0-app som fått Kunskapsön som OTA inte visar köp som inte går att göra. Webben och ?testkop=1 visar allt.
export const forSale = (k) => !(PRODUCTS[k]?.isNew || PRODUCTS[k]?.offer) || !plug() || k in prices;

function book(tx) {
  const id = String(tx?.productIdentifier || '');
  if (!id.startsWith(PFX)) return null;
  const k = id.slice(PFX.length);
  if (!PRODUCTS[k] || tx.revocationDate) return null;
  const tid = String(tx.transactionId || tx.id || '');
  if (tid && kop.tx.includes(tid)) return null;
  const ok = grantProduct(k);
  if (tid) { kop.tx.push(tid); if (kop.tx.length > 400) kop.tx.splice(0, kop.tx.length - 400); }
  persistKop();
  return ok ? k : null;
}

// → 'ok' | 'cancel' | 'pending' | 'error' | 'web' | 'owned'
export async function buy(k) {
  const p = PRODUCTS[k];
  if (!p) return 'error';
  if (p.once && kop.own[k]) return 'owned';
  const NP = plug();
  if (!NP) { if (TEST) { grantProduct(k); kopat(k); return 'ok'; } return 'web'; }
  kopPagar = true;
  try {
    const tx = await NP.purchaseProduct({ productIdentifier: PFX + k, productType: 'inapp', quantity: 1, isConsumable: consumable(k) });
    if (!book(tx) && !tx?.transactionId) grantProduct(k);
    kopat(k);
    return 'ok';
  } catch (e) {
    const m = String(e?.message || e || '');
    return /pending|deferred/i.test(m) ? 'pending' : /cancel/i.test(m) ? 'cancel' : 'error';
  } finally { kopPagar = false; }
}
// → antal engångsköp som kom tillbaka, eller 'web' / 'error'
export async function restore(quiet = false) {
  const NP = plug();
  if (!NP) return TEST ? 0 : 'web';
  try {
    if (!quiet) await NP.restorePurchases();
    const r = await NP.getPurchases({ productType: 'inapp', onlyCurrentEntitlements: true });
    let n = 0;
    for (const tx of r?.purchases || []) if (!consumable(String(tx.productIdentifier || '').slice(PFX.length)) && book(tx)) n++;
    return n;
  } catch { return 'error'; }
}
// vid start: priser i rätt valuta och köp som blir klara senare (t.ex. när en förälder godkänner)
export function startShop(onBought) {
  const NP = plug();
  if (!NP) return;
  try { NP.addListener?.('transactionUpdated', (tx) => { const k = book(tx); if (k) { if (!kopPagar) kopat(k); onBought?.(k); } }); } catch { /* ok */ }
  NP.getProducts({ productIdentifiers: Object.keys(PRODUCTS).map((k) => PFX + k), productType: 'inapp', vantaTills: true })
    .then((r) => { for (const pr of r?.products || []) { const k = String(pr.identifier || pr.productIdentifier || '').slice(PFX.length); if (PRODUCTS[k] && pr.priceString) prices[k] = pr.priceString; } onBought?.(null); })
    .catch(() => {})
    .finally(() => framhavda(onBought));
  setTimeout(() => { restore(true).then((n) => { if (n > 0) onBought?.(null); }).catch(() => {}); }, 3000);
}
// Framhävda köp (1.1): ett tryck på köpet på appens sida i App Store öppnar spelet. Game Center-pluginen tar emot
// Apples PurchaseIntent (native-purchases gör det inte); här startas köpet som om spelaren tryckt i butiken.
function framhavda(onBought) {
  let GC = null;
  try { GC = window.Capacitor?.Plugins?.GameCenter || null; } catch { /* ingen plugin (1.0-appen) */ }
  if (!GC?.promoted) return;
  const kor = async (id) => {
    const k = String(id || '').startsWith(PFX) ? String(id).slice(PFX.length) : '';
    if (!PRODUCTS[k] || kopPagar) return;
    st8('framhavt_kop'); setKopFran('appstore');
    if ((await buy(k)) === 'ok') onBought?.(k);
  };
  try { GC.addListener?.('promoted', (d) => { kor(d?.productId); }); } catch { /* ok */ }
  GC.promoted().then((r) => kor(r?.productId)).catch(() => {});
}
