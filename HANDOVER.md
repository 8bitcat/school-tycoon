# Överlämning – School Tycoon (2026-12-16 kväll, Carls ljudval «Skicka till fixning» 11:03)

## Läget
- **Miljöljud i stället för musiken är förberett men avstängt** (f4f9480 på main, inte släppt). Carl har inte godkänt
  någon av skolslingorna än, så `GODKANDA` i `js/sound.js` är tom, musiken dag/meny spelar som förut och inga slingor
  ligger i `audio/`. Inget nytt att höra, därför ingen självuppdatering (1.5.1 är fortfarande live).
- Scener: lektion → `lektion`, lunch → `rast`, raster/morgon/hemgång → `gard`, startskärmen växlar gård ↔ lektion.
  Lågstadiet har egna slingor; högstadium, gymnasium och universitet får `skola-rast-hogstadiet-1/2` på rast och gård.
- **När Carl trycker OK på en slinga** (D:\GamesProjects\miljoljud\inspelat): kopiera den till `audio/miljo/`, lägg
  namnet i `GODKANDA`, kör `node tools/miljo-prov.mjs`, `node tools/prov.mjs --snabb` och släpp med
  `node tools/slapp.mjs <x.y.z> "Nya ljud"`. Knappen «Miljöljud» i Inställningar dyker upp av sig själv.
- Nivån: gain 0,1 (uppmätt med `python tools/miljo-mix.py <slinga.m4a> 0.1`), se BESLUT.md.
- dev/expansion-1-1 har inte ändringen; ta med main i nästa bygge av 1.1.

## Prov
- `node tools/miljo-prov.mjs`: MILJÖLJUD GODKÄNT (utan godkända: musik som förut, inget hämtas; med alla godkända i
  provet: rätt slinga per scen och stadium, ingen musik samtidigt, status 0, av-knappen).
- `prov.mjs --snabb` inga konsolfel · `ljud-status0-prov.mjs` 20/20 · `guide-prov.mjs` GODKÄND · `i18n-sprak.mjs` GODKÄNDA.

# Överlämning – School Tycoon (2026-12-16, tornet, SUPERPRIO 1 «ljudet på iPhone»)

## Läget
- **Självuppdatering 1.5.1 «Ljudet spelas nu på iPhone» är live** (tagg v1.5.1, commit 83389c0). Pages visar 1.5.1, och
  sha256 för `app-paket/schooltycoon-1.5.1.zip` på Pages stämmer med version.json (831dc59c…).
- Felet: Capacitors filserver svarar ljudfiler med status 0, och `js/sound.js` kastade bort dem (tyst spel på iPhone).
  Rättat i 960722a (godtar status 0) och 06a2de1 (tom fil = reservton, grafikens json i `js/assets.js` godtar status 0).
- **App Store 1.1 bygge 3 (0d) har rättningen 3bbf74b inbyggd** men inte 06a2de1. Båda 1.0 och 1.1 får 1.5.1 via
  självuppdateringen vid nästa start, så inget nytt bygge behövs. Nästa bygge från dev/expansion-1-1 bör ta med 06a2de1.
- Kvar: lyssna på telefonen (musik + effekter) efter två starter av appen.

## Prov
- `node tools/ljud-status0-prov.mjs`: fetch svarar status 0 för audio/ och assets/. 20 av 20 ljud laddas och grafiken
  kommer fram. Utan rättningen laddas 0 av 20.
- `node tools/prov.mjs --snabb`: inga konsolfel. `node tools/guide-prov.mjs`: GUIDEN GODKÄND.

# Överlämning – School Tycoon (2026-12-15, session school-tycoon-a8, uppdrag «15 språk och guiden»)

## Läget
- **Självuppdatering 1.4.0 «15 språk och guiden» är live** (tagg v1.4.0, commit cfa994b, version.json på Pages).
- **1.1 (Kunskapsön, 0d) finns på 15 språk:** dev/sprak-1-1 (82aff0f) är mergad i dev/expansion-1-1 (a616073).
  Butikstexterna för version 1.1 och de nya köpens språk laddas upp av a8 (se nedan). 0d bygger, skickar in och
  sätter granskarens anteckningar.

## Vad som gjordes
- **15 språk:** en sv de fr es it pt nl nb da fi pl tr id cs. Texterna ligger i `js/i18n/<id>.js`, motorn i `js/i18n.js`
  (?lang, sedan sparat val, sedan enhetens språk). Språkknappen finns i Inställningar och öppnar en tavla med 15 språk.
  Pixeltypsnittet (`js/core/floor-pix.js`) har fått hake och ring för tjeckiska.
- **Guiden (grundregel 1c):** `js/guide.js`, 8 steg. Spelaren trycker på den utpekade knappen för att gå vidare (Bygg →
  Klassrum → placera → Personal → Anställ → lappen). Resten av skärmen är nedtonad, och en pil och en blinkande ram visar
  vart man ska trycka. Den startar första gången på första skolan. «Hoppa över» stänger den, och Inställningar →
  «Visa guiden» öppnar den igen.
- **Butikstexter:** `app/appstore-<id>.md` för 13 språk, `asc-app.mjs` (LOCALE, `--sprak`, `--version`). Köpen på alla
  språk ligger i `app/store/iap-sprak/iap-<id>.json`, och `asc-iap.mjs` läser dem.
- **1.1:** 145 nya texter i 13 språk, `app/gamecenter.json` (3 topplistor, 24 prestationer) på 15 språk, 4 nya köp och
  What's New på 15 språk. 0d:s stycke «NYTT: KUNSKAPSÖN» står i alla beskrivningar.
- `asc-app.mjs` väntar ut 429 (samma som asc-iap.mjs), eftersom API-nyckeln delas av många sessioner.

## Prov
- `node tools/guide-prov.mjs` (sv, och `?lang=en`): godkänt. På 1.1-grenen syns ett 404 på `event.json` på Pages
  tills 0d släpper 1.5.0.
- `node tools/i18n-sprak.mjs`: SPRÅKEN GODKÄNDA (nycklar, {0}, typsnittets tecken, köp ≤30/45, butikstexter).
- `node tools/i18n-lista.mjs`: 0 saknas på engelska. `node tools/sprak-skarm.mjs`: skärmbilder på alla 15 språk.

## Att veta
- Tjeckisk och polsk böjning efter tal är bara delvis rätt (t.ex. «gwiazdek» för 2–4). Där talet varierar används
  formen «etikett: {0}».
- Den svenska butikstexten (`app/appstore.md`) har ingen Support URL, så What's New står sist i filen.

# Överlämning – School Tycoon (2026-12-15, session school-tycoon-a0/09, uppdrag «Dela + Fler spel»)

## Läget
- **App Store:** 1.0 är ute (READY_FOR_SALE sedan 14 dec 16:04 UTC, enligt iTunes lookup). Raden «WAITING_FOR_REVIEW»
  i BESLUT.md från 15 dec på morgonen var gammal.
- **Självuppdatering:** 1.3.2 «Dela och fler spel» är live (tagg v1.3.2, version.json på 8bitcat.github.io/school-tycoon).
- **Andra spår i samma repo:** school-tycoon-0d bygger 1.1 (expansion, Game Center, PPO) i worktree
  `D:\GamesProjects\school-tycoon-exp` (branch `dev/expansion-1-1`). school-tycoon-a8 har uppdraget med 15 språk och
  guiden. Båda är meddelade att main är fri och ska rebasas på origin/main.

## Vad som gjordes
- `js/flerspel8.js` är kopierad oförändrad från `appar-8bitcat/klient` och laddas i `index.html`.
- **Dela vänkod** (`js/tavla.js`) använder `flerspel8.dela`. Det som delas är
  https://apps.apple.com/app/id6846571825 med texten «… Min vänkod: ABCD-EFGH». Appen har ingen @capacitor/share,
  så delningen går via navigator.share och annars till urklipp. Därför behövdes inget nytt bygge.
- **Fler spel** (`js/menus.js`): `FLER` och `hamtaFler()` läser appar.8bitcat.io/flerspel med Apples ikoner.
  `MORE` är bara reserven utan nät och innehåller nu bara spel.
- Appen har ingen CSP, så det fanns inget att lägga till där.

## Test av produktsidan och framhävda köp (bonus 13, senare samma dag)
- **Testet** «Skärmbilder: kompisar och universitet» (ASC-id 7c2e6829) har två varianter mot dagens sida och 66 % av trafiken:
  A «Kompisar och skolgård», B «Universitet». Språk: en-US och sv. Bilderna ligger i `app/store/ppo/` och görs med
  `node tools/ppo-bilder.mjs`.
- **Ligger hos Apple:** testet är inskickat i ett eget inskick (5f785b37, WAITING_FOR_REVIEW). Apple startar det INTE själv.
  När det är godkänt: `node app/tools/asc-ppo.mjs starta`. Läget: `node app/tools/asc-ppo.mjs lage`.
- **När 1.1 släpps (väntas 17–18 dec) avslutar Apple testet.** Starta då ett nytt test med samma varianter
  (byt namn på TEST i asc-ppo.mjs, kör `skapa` och `starta`). Låt det gå minst 14 dagar och gör sedan vinnaren till standard.
- **Framhävda köp:** Allt och Startpaketet är påslagna i den ordningen, med bilderna i `app/store/kop/`. De granskas
  med 1.1.
- **Fälla:** en ny variant får Apples kopia av dagens bilder, med samma filnamn och antal. `skapa` jämför därför md5.
- **429:** API-nyckeln delas av många sessioner. Verktyget väntar upp till ~10 minuter.

## Prov
- `node tools/dela-prov.mjs`: 11 av 11 gick igenom. Skärmbilder: `shots/dela-flerspel*.png`.
- `node tools/prov.mjs`: inga konsolfel.
- `tools/play-test.mjs` och `tools/smoke.mjs` är gamla (de använder `window.__pp`) och fungerar inte. Testkroken heter
  `window.__st`.

## Att veta
- `git push` som carlpalsson ger 403. Pusha med 8bitcat-token i en engångs-credential.helper
  (`gh auth token -u 8bitcat`) och byt aldrig det globala gh-kontot.
- Kvar från KVAR.md: Cafe Tycoon i Fler spel löser sig själv, eftersom servern tar med det när det är ute.
