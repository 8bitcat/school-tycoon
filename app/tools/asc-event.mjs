try { await import('file:///C:/GamesProjects/_lock/asc-vakt.mjs'); } catch { /* gemensam spärr för Apples timkvot, se APPSTORE-AUTOMATION.md */ }
// Händelser i App Store (In-App Events) för School Tycoon via API (kopierad från Frostline Angler 2026-12-15, E5 i
// «Expandera School Tycoon»). Händelsen syns på produktsidan och i sökresultaten på alla 15 språk.
// Nyckeln (94H7H2CY53, App Manager) läses bara för att signera anropen – skrivs aldrig ut.
//   node app/tools/asc-event.mjs lage                              händelserna och deras läge
//   node app/tools/asc-event.mjs skapa kunskapson --start <ISO-tid>   skapa/uppdatera händelsen, texterna och tiderna
//                                                                  (start = dagen 1.1 är ute; slut = start + 14 dagar)
//   node app/tools/asc-event.mjs bilder kunskapson app/store/event/kunskapson   eventkortet (kort.jpg 1920×1080) och sidan (sida.jpg 1080×1920)
//   node app/tools/asc-event.mjs skicka kunskapson                    skicka händelsen till App Review (efter att 1.1 är godkänd)
//   Vintersportveckan har fasta tider: skapa vinter, bilder vinter app/store/event/vinter, skicka vinter
// Bilderna görs med tools/pix/event_bilder.py (ingen text i bilden, samma på alla språk).
// I spelet pågår «Kunskapsön öppnar» i sju dagar från första starten av 1.1 (js/handelse.js), så händelsen i App Store får
// gälla två veckor från släppet: alla som laddar ner eller uppdaterar då hinner få hela veckan.
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';

const ISS = '08e19ca3-bbeb-4a09-8096-06f1e3eb6e4b', KID = '94H7H2CY53', APP = '6846571825';
const key = fs.readFileSync('C:/Users/palss/Downloads/AuthKey_94H7H2CY53.p8', 'utf8');
const b64 = (o) => Buffer.from(JSON.stringify(o)).toString('base64url');
function jwt() {
  const n = Math.floor(Date.now() / 1000);
  const h = b64({ alg: 'ES256', kid: KID, typ: 'JWT' }), p = b64({ iss: ISS, iat: n, exp: n + 1200, aud: 'appstoreconnect-v1' });
  return `${h}.${p}.${crypto.sign('sha256', Buffer.from(`${h}.${p}`), { key, dsaEncoding: 'ieee-p1363' }).toString('base64url')}`;
}
const API = 'https://api.appstoreconnect.apple.com';
// 429: ASC-nyckeln delas av många sessioner – vänta och försök igen (som asc-xtool.mjs)
async function call(method, p, body, forsok = 0) {
  const r = await fetch(p.startsWith('http') ? p : API + p, { method, headers: { Authorization: `Bearer ${jwt()}`, 'Content-Type': 'application/json' }, body: body ? JSON.stringify(body) : undefined });
  if (r.status === 429 && forsok < 10) {
    const vant = 60 + 30 * forsok;
    console.log(`ASC svarar 429 – väntar ${vant} s`);
    await new Promise((res) => setTimeout(res, vant * 1000));
    return call(method, p, body, forsok + 1);
  }
  const txt = await r.text();
  let j = null; try { j = JSON.parse(txt); } catch { /* tomt */ }
  if (!r.ok) { const e = new Error(`${method} ${p} → ${r.status}: ${txt.slice(0, 900)}`); e.status = r.status; throw e; }
  return j;
}
const get = (p) => call('GET', p);
async function alla(p) { const out = []; let next = p; while (next) { const j = await get(next); out.push(...(j.data || [])); next = j.links?.next || null; } return out; }
const steg = async (namn, fn) => { try { const r = await fn(); console.log(`✓ ${namn}${r ? ' – ' + r : ''}`); } catch (e) { console.log(`✗ ${namn}\n  ${e.message}`); process.exitCode = 1; } };

// appens språk i App Store Connect
const LOC = { sv: 'sv', en: 'en-US', de: 'de-DE', fr: 'fr-FR', es: 'es-ES', it: 'it', pt: 'pt-BR', nl: 'nl-NL', nb: 'no', da: 'da', fi: 'fi', pl: 'pl', tr: 'tr', id: 'id', cs: 'cs' };
const argv = process.argv.slice(2), opt = (k) => { const i = argv.indexOf('--' + k); return i >= 0 ? argv[i + 1] : null; };
const START = opt('start');
const plus = (iso, d) => new Date(new Date(iso).getTime() + d * 864e5).toISOString().replace('.000', '');
// text per språk: [namn ≤30, kort ≤50, lång ≤120] – Apple tillåter inga emojier. Namnet = spelets egen text (t('Kunskapsön öppnar')).
export const EVENTS = {
  kunskapson: {
    ref: 'Kunskapsön öppnar (1.1)', lank: 'schooltycoon://kunskapson', badge: 'MAJOR_UPDATE', purpose: 'APPROPRIATE_FOR_ALL_USERS', priority: 'HIGH',
    publish: START, start: START, slut: START ? plus(START, 14) : null,
    text: {
      sv: ["Kunskapsön öppnar", "Ny värld: konstskola och rymdakademi", "Sju dagar med gåvor och dagliga uppdrag när Kunskapsön öppnar. Bygg Musiksalen, Bildsalen och Observatoriet."],
      en: ["Knowledge Island Opens", "A new world: art school and space academy", "Seven days of gifts and daily missions as Knowledge Island opens. Build the Music Room, Art Room and Observatory."],
      de: ["Die Wissensinsel öffnet", "Neue Welt: Kunstschule und Raumfahrtakademie", "Sieben Tage mit Geschenken und täglichen Aufgaben. Bau Musiksaal, Kunstraum und Sternwarte auf der Wissensinsel."],
      fr: ["L'île du Savoir ouvre", "Nouveau monde : art et académie spatiale", "Sept jours de cadeaux et de missions sur l'île du Savoir. Construis salles de musique, d'arts et observatoire."],
      es: ["Se abre la Isla del Saber", "Mundo nuevo: escuela de arte y academia espacial", "Siete días de regalos y misiones diarias en la Isla del Saber. Construye aulas de música y arte y un observatorio."],
      it: ["Apre l'Isola del Sapere", "Nuovo mondo: arte e accademia spaziale", "Sette giorni di regali e missioni sull'Isola del Sapere. Costruisci aula di musica, d'arte e osservatorio."],
      pt: ["A Ilha do Saber abre", "Novo mundo: escola de arte e academia espacial", "Sete dias de presentes e missões diárias na Ilha do Saber. Construa a sala de música, a de artes e o observatório."],
      nl: ["Het Kenniseiland gaat open", "Nieuwe wereld: kunstschool en ruimteacademie", "Zeven dagen cadeaus en opdrachten op het Kenniseiland. Bouw het muzieklokaal, tekenlokaal en de sterrenwacht."],
      nb: ["Kunnskapsøya åpner", "Ny verden: kunstskole og romakademi", "Sju dager med gaver og daglige oppdrag når Kunnskapsøya åpner. Bygg musikkrom, formingsrom og observatorium."],
      da: ["Videnøen åbner", "Ny verden: kunstskole og rumakademi", "Syv dage med gaver og daglige opgaver, når Videnøen åbner. Byg musiklokale, billedkunstlokale og observatorium."],
      fi: ["Tietosaari aukeaa", "Uusi maailma: taidekoulu ja avaruusakatemia", "Seitsemän päivää lahjoja ja tehtäviä Tietosaarella. Rakenna musiikkiluokka, kuvataideluokka ja observatorio."],
      pl: ["Wyspa Wiedzy otwarta", "Nowy świat: szkoła sztuki i akademia kosmiczna", "Siedem dni prezentów i codziennych zadań na Wyspie Wiedzy. Zbuduj salę muzyczną, plastyczną i obserwatorium."],
      tr: ["Bilgi Adası açılıyor", "Yeni dünya: sanat okulu ve uzay akademisi", "Bilgi Adası açılırken yedi gün hediye ve günlük görev. Müzik sınıfı, resim sınıfı ve gözlemevi kur."],
      id: ["Pulau Ilmu Dibuka", "Dunia baru: sekolah seni dan akademi antariksa", "Tujuh hari hadiah dan misi harian saat Pulau Ilmu dibuka. Bangun ruang musik, ruang seni, dan observatorium."],
      cs: ["Ostrov vědění se otevírá", "Nový svět: umělecká škola a vesmírná akademie", "Sedm dní dárků a denních úkolů na Ostrově vědění. Postav hudebnu, výtvarnou učebnu a hvězdárnu."],
    },
  },
  // Vintersportveckan (apprapporten 21 dec, s102): 7–13 januari i spelet (js/vinter.js), syns i App Store från 31 dec.
  // Fasta tider: start 7 jan 00:00 svensk tid, slut 13 jan 23:59. Bilderna: tools/pix/d/vinter_event.py → app/store/event/vinter/.
  vinter: {
    ref: 'Vintersportveckan 2027', lank: 'schooltycoon://vinter', badge: 'SPECIAL_EVENT', purpose: 'APPROPRIATE_FOR_ALL_USERS', priority: 'NORMAL',
    publish: '2026-12-31T08:00:00Z', start: '2027-01-06T23:00:00Z', slut: '2027-01-13T22:59:00Z',
    text: {
      sv: ["Vintersportveckan", "Skridskor, snöbollar och snöborgar på gården", "Sju dagar med isbana på skolgården, snöbollskrig på rasterna och vinterhändelser. Ta på mössan!"],
      en: ["Winter Sports Week", "Skating, snowballs and snow forts at school", "Seven days with an ice rink in the schoolyard, snowball fights at break and winter events. Grab a hat!"],
      de: ["Wintersportwoche", "Eislaufen, Schneebälle und Schneeburgen", "Sieben Tage mit Eisbahn auf dem Schulhof, Schneeballschlachten in der Pause und Winter-Events. Mütze auf!"],
      fr: ["Semaine des sports d'hiver", "Patin, boules de neige et forts de neige", "Sept jours avec une patinoire dans la cour, des batailles de boules de neige à la récré et des surprises."],
      es: ["Semana de deportes de invierno", "Patinaje, bolas de nieve y fuertes de nieve", "Siete días con pista de hielo en el patio, guerras de bolas de nieve en el recreo y eventos de invierno."],
      it: ["Settimana sport invernali", "Pattini, palle di neve e fortini di neve", "Sette giorni con la pista di ghiaccio in cortile, battaglie a palle di neve ed eventi invernali."],
      pt: ["Semana dos esportes de inverno", "Patinação, bolas de neve e fortes de neve", "Sete dias com pista de gelo no pátio, guerras de bolas de neve no recreio e eventos de inverno."],
      nl: ["Wintersportweek", "Schaatsen, sneeuwballen en sneeuwforten", "Zeven dagen met een ijsbaan op het schoolplein, sneeuwballengevechten in de pauze en winterevents."],
      nb: ["Vintersportuke", "Skøyter, snøballer og snøborger i skolegården", "Sju dager med skøytebane i skolegården, snøballkrig i friminuttene og vinterhendelser. På med lua!"],
      da: ["Vintersportsuge", "Skøjter, snebolde og snefæstninger", "Syv dage med skøjtebane i skolegården, sneboldkampe i frikvarteret og vinterbegivenheder. Hue på!"],
      fi: ["Talviurheiluviikko", "Luistelua, lumipalloja ja lumilinnoja", "Seitsemän päivää luistinrataa koulun pihalla, lumisotaa välitunneilla ja talvitapahtumia."],
      pl: ["Tydzień sportów zimowych", "Łyżwy, śnieżki i śnieżne forty", "Siedem dni z lodowiskiem na boisku, bitwami na śnieżki na przerwach i zimowymi wydarzeniami."],
      tr: ["Kış Sporları Haftası", "Paten, kartopu ve kardan kaleler", "Okul bahçesinde buz pisti, teneffüste kartopu savaşı ve kış etkinlikleriyle yedi gün. Bereni tak!"],
      id: ["Pekan Olahraga Musim Dingin", "Seluncur es, bola salju, dan benteng salju", "Tujuh hari dengan arena es di halaman sekolah, perang bola salju saat istirahat, dan acara musim dingin."],
      cs: ["Týden zimních sportů", "Bruslení, koulování a sněhové pevnosti", "Sedm dní s kluzištěm na školním dvoře, koulovačkou o přestávkách a zimními událostmi."],
    },
  },
};
for (const [id, E] of Object.entries(EVENTS)) for (const [l, [a, b, c]] of Object.entries(E.text)) {
  if ([...a].length > 30 || [...b].length > 50 || [...c].length > 120) throw new Error(`${id} ${l}: för lång text (${[...a].length}/${[...b].length}/${[...c].length})`);
}
// inga emojier (Apple) och högst 31 dagar
for (const [id, E] of Object.entries(EVENTS)) {
  if (/\p{Extended_Pictographic}/u.test(JSON.stringify(E.text))) throw new Error(`${id}: emojier i texten`);
  if (E.start && (new Date(E.slut) - new Date(E.start)) / 864e5 > 31) throw new Error(`${id}: längre än 31 dagar`);
}
for (const [id, E] of Object.entries(EVENTS)) for (const [l, [n, k, lang]] of Object.entries(E.text)) {
  if ([...n].length > 30 || [...k].length > 50 || [...lang].length > 120) throw new Error(`${id} ${l}: ${[...n].length}/30 ${[...k].length}/50 ${[...lang].length}/120`);
}

const finns = async () => alla(`/v1/apps/${APP}/appEvents?limit=50`);
const [cmd, a1, a2] = argv;
if (cmd === 'lage') {
  for (const e of await finns()) {
    console.log(e.id, e.attributes.referenceName, e.attributes.eventState, e.attributes.badge);
    // bildernas läge per språk (COMPLETE = klar hos Apple)
    const lage = {};
    for (const l of await alla(`/v1/appEvents/${e.id}/localizations?limit=50`)) {
      for (const s of await alla(`/v1/appEventLocalizations/${l.id}/appEventScreenshots?limit=10`)) {
        const k = `${s.attributes.appEventAssetType} ${s.attributes.assetDeliveryState?.state}`;
        (lage[k] ||= []).push(l.attributes.locale);
      }
    }
    for (const [k, v] of Object.entries(lage)) console.log(`  ${k}: ${v.length} (${v.join(' ')})`);
  }
}
if (cmd === 'skapa') {
  // bara länderna där appen finns (Kina m.fl. är otillgängliga och ska inte få händelsen heller)
  const tillg = (await get(`/v1/apps/${APP}/appAvailabilityV2`)).data;
  const terr = (await alla(`/v2/appAvailabilities/${tillg.id}/territoryAvailabilities?limit=200&include=territory`))
    .filter((t) => t.attributes.available).map((t) => t.relationships?.territory?.data?.id).filter(Boolean);
  if (terr.length < 10) throw new Error(`för få länder (${terr.length}) – kolla tillgängligheten`);
  console.log(`länder: ${terr.length}${terr.includes('CHN') ? ' (MED Kina)' : ' (utan Kina)'}`);
  const har = await finns();
  if (a1 && !EVENTS[a1]) throw new Error(`okänd händelse: ${a1}`);
  for (const [id, E] of Object.entries(EVENTS).filter(([id]) => !a1 || id === a1)) {
    if (!E.start) throw new Error(`${id}: ange --start <ISO-tid>, t.ex. --start 2027-01-12T08:00:00Z (dagen 1.1 är ute)`);
    let ev = har.find((x) => x.attributes.referenceName === E.ref);
    const attrs = { referenceName: E.ref, deepLink: E.lank, badge: E.badge, primaryLocale: 'en-US', priority: E.priority, purpose: E.purpose, purchaseRequirement: 'NO_COST_ASSOCIATED',
      territorySchedules: [{ territories: terr, publishStart: E.publish, eventStart: E.start, eventEnd: E.slut }] };
    await steg(`händelse ${id}`, async () => {
      if (ev) { await call('PATCH', `/v1/appEvents/${ev.id}`, { data: { type: 'appEvents', id: ev.id, attributes: attrs } }); return `uppdaterad ${ev.id}`; }
      ev = (await call('POST', '/v1/appEvents', { data: { type: 'appEvents', attributes: attrs, relationships: { app: { data: { type: 'apps', id: APP } } } } })).data;
      return `skapad ${ev.id}`;
    });
    if (!ev) continue;
    const lok = await alla(`/v1/appEvents/${ev.id}/localizations?limit=50`);
    for (const [l, [name, shortDescription, longDescription]] of Object.entries(E.text)) {
      const locale = LOC[l], f = lok.find((x) => x.attributes.locale === locale);
      await steg(`  ${id} ${locale}`, async () => {
        if (f) { await call('PATCH', `/v1/appEventLocalizations/${f.id}`, { data: { type: 'appEventLocalizations', id: f.id, attributes: { name, shortDescription, longDescription } } }); return 'uppdaterad'; }
        await call('POST', '/v1/appEventLocalizations', { data: { type: 'appEventLocalizations', attributes: { locale, name, shortDescription, longDescription }, relationships: { appEvent: { data: { type: 'appEvents', id: ev.id } } } } });
        return 'ny';
      });
    }
  }
}
if (cmd === 'bilder') {
  const E = EVENTS[a1], mapp = a2;
  const ev = (await finns()).find((x) => x.attributes.referenceName === E?.ref);
  if (!ev) throw new Error('händelsen finns inte – kör skapa först');
  const lok = await alla(`/v1/appEvents/${ev.id}/localizations?limit=50`);
  for (const l of lok) {
    for (const [typ, fil] of [['EVENT_CARD', 'kort.jpg'], ['EVENT_DETAILS_PAGE', 'sida.jpg']]) {
      const loc = l.attributes.locale, egen = path.join(mapp, loc, fil), fall = path.join(mapp, fil);
      const f = fs.existsSync(egen) ? egen : fall;
      await steg(`  ${a1} ${loc} ${typ}`, async () => {
        const gamla = await alla(`/v1/appEventLocalizations/${l.id}/appEventScreenshots?limit=10`);
        for (const g of gamla.filter((x) => x.attributes.appEventAssetType === typ)) await call('DELETE', `/v1/appEventScreenshots/${g.id}`);
        const buf = fs.readFileSync(f);
        const res = (await call('POST', '/v1/appEventScreenshots', { data: { type: 'appEventScreenshots', attributes: { fileName: path.basename(f), fileSize: buf.length, appEventAssetType: typ }, relationships: { appEventLocalization: { data: { type: 'appEventLocalizations', id: l.id } } } } })).data;
        for (const op of res.attributes.uploadOperations) {
          const h = Object.fromEntries(op.requestHeaders.map((x) => [x.name, x.value]));
          const r = await fetch(op.url, { method: op.method, headers: h, body: buf.subarray(op.offset, op.offset + op.length) });
          if (!r.ok) throw new Error(`uppladdning ${r.status}`);
        }
        await call('PATCH', `/v1/appEventScreenshots/${res.id}`, { data: { type: 'appEventScreenshots', id: res.id, attributes: { uploaded: true } } });
        return path.relative(mapp, f);
      });
    }
  }
}
// utkast: lägg händelsen i det öppna (osända) inskicket, så att den granskas tillsammans med appversionen
if (cmd === 'utkast') {
  const E = EVENTS[a1];
  const ev = (await finns()).find((x) => x.attributes.referenceName === E?.ref);
  if (!ev) throw new Error('händelsen finns inte');
  await steg(`${a1} → öppna utkastet`, async () => {
    const subs = (await call('GET', `/v1/reviewSubmissions?filter[app]=${APP}&filter[platform]=IOS&filter[state]=READY_FOR_REVIEW&limit=5`)).data;
    if (!subs.length) throw new Error('inget öppet utkast – kör asc-gamecenter.mjs inskick först');
    await call('POST', '/v1/reviewSubmissionItems', { data: { type: 'reviewSubmissionItems', relationships: { reviewSubmission: { data: { type: 'reviewSubmissions', id: subs[0].id } }, appEvent: { data: { type: 'appEvents', id: ev.id } } } } });
    return `med i utkastet ${subs[0].id}`;
  });
}
if (cmd === 'skicka') {
  const E = EVENTS[a1];
  const ev = (await finns()).find((x) => x.attributes.referenceName === E?.ref);
  if (!ev) throw new Error('händelsen finns inte');
  await steg(`${a1} → App Review`, async () => {
    const sub = await call('POST', '/v1/reviewSubmissions', { data: { type: 'reviewSubmissions', attributes: { platform: 'IOS' }, relationships: { app: { data: { type: 'apps', id: APP } } } } });
    await call('POST', '/v1/reviewSubmissionItems', { data: { type: 'reviewSubmissionItems', relationships: { reviewSubmission: { data: { type: 'reviewSubmissions', id: sub.data.id } }, appEvent: { data: { type: 'appEvents', id: ev.id } } } } });
    await call('PATCH', `/v1/reviewSubmissions/${sub.data.id}`, { data: { type: 'reviewSubmissions', id: sub.data.id, attributes: { submitted: true } } });
    return `inskickad (${sub.data.id})`;
  });
}
