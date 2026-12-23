# Överlämning – School Tycoon (2026-12-23 kväll: omritat, 1.7.0 ute, 1.3 väntar på granskning)

## Läget nu
- **Omritningen är klar** (Opus 5.6, `claude-opus-5-6`). Före och efter: https://kingensdator.taildec823.ts.net/rapport/school-tycoon-omritning/
  - Grafiken ritas av `tools/pix/ny/*.py` (körs som `python tools/pix/ny/<fil>.py`, `--prov` = bara förhandsbild).
  - Bilder på alla scener: `node tools/omritning.mjs efter`. Tornsidan byggs med `python tools/omritsida.py`.
- **Självuppdatering 1.7.0 är live** (all ny grafik, plus balansen från 1.6.14).
- **App Store 1.3 (bygge 6)** är inskickad 23 dec (inskick a704ae61, AFTER_APPROVAL). Den har ny appikon, ny startbild (den gamla visade
  Cafe Tycoons kopp) och nya bilder på 15 språk. Bygget är IN_BETA_TESTING och Carl är INSTALLED.
- **In-App Event «Vintersportveckan 2027»** (6850345084) är APPROVED med de gamla händelsebilderna. Den publiceras 31 dec och pågår 7–13 jan.
  De nya bilderna ligger i `app/store/event/`. De är inte uppladdade, så att godkännandet inte rörs.

## Gör när 1.3 är godkänd
1. **Medaljerna i Game Center:** kolla kvoten (`node C:/GamesProjects/_lock/asc-kvot.mjs`), ladda upp de 28 nya bilderna i `app/gc/` i
   bakgrunden med `node app/tools/asc-gamecenter.mjs allt --nya-bilder` och skicka dem i ett eget inskick.
   Medan 1.3 granskas: gör ingen självuppdatering, bygg till TestFlight i stället.
2. **PPO-testet 7c2e6829:** App Store-bilderna byts när 1.3 går ut. Varianternas bilder visar fortfarande den gamla grafiken, så siffror före och
   efter det datumet går inte att jämföra. Skriv upp datumet här. Testet är inte stoppat (slut 15 mars). Kolla att det fortfarande är APPROVED.

## Väntar på
- **p101 (PPO):** testet «Kompisar och universitet» (7c2e6829) har gått sedan 15 dec, med 1–2 visningar om dagen.
  - När ASC visar en vinnare: gör Universitet till standardsida och starta ett nytt test med en första bild med text och
    en full skolgård (`app/tools/asc-ppo.mjs`).
  - Kollat 23 dec efter 1.2: APPROVED med start 15 dec och slut 15 mars, alltså inte STOPPED eller COMPLETED. Inte omstartat.
    Kontrollera i tornets statistik (`ppo`) att visningarna ökar efter 23 dec (43 på varianterna då). Gör de inte det: `asc-ppo.mjs starta`.
  - Bocka sedan av med `framsteg.mjs --rapport school-tycoon --klar p101`.

## När du väcks
1. Kolla PPO-testet (p101, se ovan). Det är det enda som är kvar av rapportens 28 val.
2. Efter 31 dec: kolla att Vintersportveckan syns i App Store. Inget behöver skickas in.
3. 1.3 väntar på granskning, se ovan. Inget ligger i byggkön eller på grafikkortet.

## Öppna frågor
Inga.

## Bevis
- 23 dec: iTunes lookup (id 6846571825) visar 1.2, släppt 2026-12-23T09:36:05Z. ASC API kl. 12: inskick 7ae8f331 och 9106cfa5
  COMPLETE, händelsen APPROVED, testet 7c2e6829 APPROVED. API:t gav 429 i ungefär 20 minuter innan det svarade.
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
- Alla prov: `bash tools/alla-prov.sh` (fyra åt gången). `i18n-koll` är trasig sedan tidigare. `handelse-prov` kan falla på antalet kompispar, som är slumpat: kör om det ensamt.
- Pusha med en 8bitcat-token i en engångs-credential.helper (`gh auth token -u 8bitcat`). Byt aldrig det globala gh-kontot.
- Använd mobilfabrikens `asc-testflight.mjs` för TestFlight-kollen. Repots kopia visar inte testarläget.
- Bygg hemma från Git Bash med `MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu -- bash /mnt/d/GamesProjects/school-tycoon/ios-linux/bygg.sh schooltycoon <ver>`.
  Utan MSYS_NO_PATHCONV skriver Git Bash om sökvägen.
- Granskningsanteckningen (Notes i appstore-en.md) får vara högst 4 000 tecken och ligger nu på 3 945.
- Lägg till texter med `node tools/lagg-texter.mjs <json>`. `tools/i18n-koll.mjs` är trasig, så använd i18n-sprak och i18n-lista.
