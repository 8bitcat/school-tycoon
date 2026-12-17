# Överlämning – School Tycoon (2026-12-17, session school-tycoon-f7, uppdrag «Bygg alla 46 rapportval»)

## Läget nu
- **Rapportvalen:** alla 46 delar är klara. 45 är byggda och p9 hoppades över i tornet (`framsteg.mjs`: 46/46).
  Rapporten: https://kingensdator.taildec823.ts.net/rapport/school-tycoon/
- **Självuppdatering 1.6.7 «Idrottsön» är live** (commit fb75ff8, https://8bitcat.github.io/school-tycoon/version.json).
- **App Store 1.1:** bygge 4 (alla 46 delar i binären) är VALID och IN_BETA_TESTING, och Carl har det INSTALLED.
  Det är inskickat till App Review i **inskick 3c36ce61** (WAITING_FOR_REVIEW, AFTER_APPROVAL, skickat 17 dec 12:17 UTC).
  - Med i inskicket: version 1.1, Game Center (3 topplistor, 24 prestationer med bild på 15 språk) och händelsen
    «Kunskapsön öppnar» (6847689788, start 19 dec 08:00 UTC, deepLink schooltycoon://kunskapson).
  - Också 13 köp, bland dem de nya idrottson 6848610006 ($3.99), lyx 6848580092 ($1.99), kunskapson, djurpaket, valkommen och kassa4.
- **Servern** (veckoligan) är driftsatt som version 22f11e5e. Testerna `node server/test-skolor.mjs` och `node server/test.mjs` gick igenom.
- Inget arbete pågår. Inga bakgrundsjobb och inga köjobb finns kvar. Byggjobbet job-000212 är klart.

## Väntar på
- **Apple:** granskningen av 3c36ce61.
- **Produktsidetestets** eget inskick 5f785b37 (school-tycoon-09). Rör det inte.

## När du väcks
1. **1.1 godkänd:** versionen går ut av sig själv (AFTER_APPROVAL). Kolla med `node app/tools/asc-app.mjs inskick`.
   - Skriv en rad i BESLUT.md och skicka klart-notisen (`node D:/GamesProjects/kontrolltorn/app/tools/klart.mjs --app 'School Tycoon' --typ slappt --text '…'`).
   - Apple avslutar produktsidetestet när 1.1 släpps. Starta ett nytt med samma varianter: byt namn på TEST i
     `app/tools/asc-ppo.mjs`, kör `skapa` och sedan `starta`, eller pinga school-tycoon-09.
   - Ändra händelsens start om 1.1 kommer ut efter 19 dec: `node app/tools/asc-event.mjs skapa kunskapson --start <ISO>`.
   - Sätt NY_VARLD i server/wrangler.toml om pushen «En ny värld är öppen!» ska gå ut igen, och driftsätt med `bash tools/server-deploy.sh`.
2. **1.1 avslagen:** läs Apples skäl, lägg till en rad i D:\GamesProjects\APPLE-FEL.md, rätta och skicka in igen med
   `asc-app.mjs skicka --version 1.1`. Verktyget återanvänder det gamla inskicket.

## Öppna frågor (inga blockerar)
- Game Center-prestationer för Idrottsön är inte byggda. De kan läggas till i en senare version.

## Bevis
- BESLUT.md: en rad per del 1–46 och för varje släpp (1.6.x, 1.1 bygge 4 och inskicket).
- Byggloggen: `bygg-4.log` i repots rot («KLART: School Tycoon 1.1 (4) är VALID i TestFlight»).
- Proven för del 46: `PROV_PORT=9877 node tools/prov.mjs --snabb` (inga konsolfel), `node tools/guide-prov.mjs`
  (GUIDEN GODKÄND) och `node tools/tavla-prov.mjs` (alla kontroller ok).

## Att veta
- Pusha med en 8bitcat-token i en engångs-credential.helper (`gh auth token -u 8bitcat`). Byt aldrig det globala gh-kontot.
- Använd mobilfabrikens `asc-testflight.mjs` för TestFlight-kollen. Repots kopia visar inte testarläget.
- `asc-iap.mjs allt` lämnar språk som redan finns. Med `IAP_UPPDATERA=<sku>` skriver den över ett köp som inte är granskat än.
