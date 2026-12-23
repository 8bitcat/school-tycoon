# Överlämning – School Tycoon (2026-12-23, uppdrag «Bygg alla 28 val i apprapport 2»)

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
- **App Store 1.2** (bygge 5, hemmabygge) är ute sedan 23 dec 10:36 (inskick 7ae8f331). Den ersatte 1.1. Med i versionen:
  - iCloud-sparningen (s107),
  - Game Center på versionen och de 4 nya Idrottsö-prestationerna (s106; 28 totalt),
  - ny kampanjtext och «Nyheter» på 15 språk (p106).
- **In-App Event «Vintersportveckan 2027»** (6850345084) är APPROVED (inskick 9106cfa5).
  Den publiceras 31 dec och pågår 7–13 jan.
- Inga bakgrundsjobb finns kvar.

## Väntar på
- **p101 (PPO):** testet «Kompisar och universitet» (7c2e6829) har gått sedan 15 dec, med 1–2 visningar om dagen.
  - När ASC visar en vinnare: gör Universitet till standardsida och starta ett nytt test med en första bild med text och
    en full skolgård (`app/tools/asc-ppo.mjs`).
  - Kollat 23 dec efter 1.2: APPROVED med start 15 dec och slut 15 mars, alltså inte STOPPED eller COMPLETED. Inte omstartat.
    Kontrollera i tornets statistik (`ppo`) att visningarna ökar efter 23 dec (43 på varianterna då). Gör de inte det: `asc-ppo.mjs starta`.
  - Bocka sedan av med `framsteg.mjs --rapport school-tycoon --klar p101`.

## När du väcks
1. **1.2 är ute** (klart 23 dec). Kolla PPO-testet (se ovan).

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
