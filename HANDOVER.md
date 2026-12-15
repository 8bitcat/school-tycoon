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
