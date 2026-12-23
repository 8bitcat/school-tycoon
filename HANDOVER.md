# Överlämning – School Tycoon (2026-12-22, uppdrag «Bygg alla 28 val i apprapport 2»)

## Balansrundan 23 dec (grenen `balans`, väntar på släpp som 1.6.14)
- Upprustning av rum, nya mål i skola 3–9 för nystartade skolor, snabbare start och `js/balans8.js` (händelserna b7). Se BESLUT.md.
- `version.json` är inte höjd och inget paket är byggt. Släpps med `tools/slapp.mjs` på `main` efter merge.

## Läget nu
- **Rapportvalen:** 27 av 28 är klara (`framsteg.mjs`: 27/28). p109 hoppades över. p101 väntar, se nedan.
  Rapporten: https://kingensdator.taildec823.ts.net/rapport/school-tycoon/
- **Självuppdatering 1.6.13 är live** (https://8bitcat.github.io/school-tycoon/version.json). Den har allt utom iCloud-delen,
  som kräver bygge 5:
  - butiksflikar och butiksmätning (p102–p103),
  - lyxprovet och öknappen på stjärnrutan (p104–p105),
  - skolmat och elevråd (s104–s105), sedan 1.6.12,
  - vintersportveckan, grannens tomt och veckoligan (s101–s103), sedan 1.6.11.
- **App Store 1.1** (bygge 4) är READY_FOR_SALE.
- **App Store 1.2** (bygge 5, hemmabygge) är VALID och IN_BETA_TESTING, och Carl har det INSTALLED. 1.2 är inskickad till App Review
  i **inskick 7ae8f331** (WAITING_FOR_REVIEW, AFTER_APPROVAL, 21 dec 19:23 UTC). Med i inskicket:
  - iCloud-sparningen (s107),
  - Game Center på versionen och de 4 nya Idrottsö-prestationerna (s106; 28 totalt),
  - ny kampanjtext och «Nyheter» på 15 språk (p106).
- **In-App Event «Vintersportveckan 2027»** (6850345084) ligger i eget inskick 9106cfa5 (WAITING_FOR_REVIEW).
  Den publiceras 31 dec och pågår 7–13 jan.
- **Kollat 22 dec:** 1.2 står fortfarande som WAITING_FOR_REVIEW (`asc-app.mjs koll --version 1.2`). Inget nytt arbete väntar.
- Inga bakgrundsjobb finns kvar.

## Väntar på
- **Apple:** granskningen av 7ae8f331 (1.2) och 9106cfa5 (vinterhändelsen).
- **p101 (PPO):** testet «Kompisar och universitet» (7c2e6829) har gått sedan 15 dec, med 1–2 visningar om dagen.
  - När ASC visar en vinnare: gör Universitet till standardsida och starta ett nytt test med en första bild med text och
    en full skolgård (`app/tools/asc-ppo.mjs`).
  - Kolla också om Apple avslutar testet när 1.2 släpps. Starta det i så fall igen.
  - Bocka sedan av med `framsteg.mjs --rapport school-tycoon --klar p101`.

## När du väcks
1. **1.2 godkänd:** den går ut av sig själv. Skriv en rad i BESLUT.md och skicka klart-notisen. Kolla PPO-testet (se ovan).
2. **1.2 avslagen:** läs Apples skäl och lägg till en rad i D:\GamesProjects\APPLE-FEL.md. Rätta sedan och skicka in igen med
   `asc-app.mjs skicka --version 1.2`.
   - iCloud är nytt. Om Apple frågar: KVS-nyckeln heter «spar», det finns inget konto och ingen server.
     Se granskningsanteckningen 4b i app/appstore-en.md.

## Bevis
- BESLUT.md: en rad per del och för varje släpp.
- Byggloggen: scratchpad `rap/bygg-12.log` («KLART: School Tycoon 1.2 (5) är VALID i TestFlight»).
  Signeringssteget visar ICLOUD på App ID:t och en ny profil med `ubiquity-kvstore-identifier`.
- Prov före 1.6.13 (alla godkända):
  - `PROV_PORT=9877 node tools/prov.mjs --snabb` gav inga konsolfel.
  - `node tools/guide-prov.mjs` gav GUIDEN GODKÄND.
  - `node tools/tavla-prov.mjs` gav «alla kontroller ok».
  - `node tools/moln-prov.mjs` gav MOLNSPARNINGEN GODKÄND.
  - `node tools/i18n-sprak.mjs` gav SPRÅKEN GODKÄNDA.

## Att veta
- Pusha med en 8bitcat-token i en engångs-credential.helper (`gh auth token -u 8bitcat`). Byt aldrig det globala gh-kontot.
- Använd mobilfabrikens `asc-testflight.mjs` för TestFlight-kollen. Repots kopia visar inte testarläget.
- Bygg hemma från Git Bash med `MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu -- bash /mnt/d/GamesProjects/school-tycoon/ios-linux/bygg.sh schooltycoon <ver>`.
  Utan MSYS_NO_PATHCONV skriver Git Bash om sökvägen.
- Granskningsanteckningen (Notes i appstore-en.md) får vara högst 4 000 tecken och ligger nu på 3 945.
- Lägg till texter med `node tools/lagg-texter.mjs <json>`. `tools/i18n-koll.mjs` är trasig, så använd i18n-sprak och i18n-lista.
