# Beslut (Carl satt inte vid datorn – rekommenderat val, en rad per beslut)

- 2026-12-13 Appen: den reserverade «School Tycoon» i App Store Connect (io.eightbitcat.schooltycoon, Apple ID 6846571825) används. Statistiknamn `school-tycoon`, sparnycklar `schooltycoon.*`.
- 2026-12-13 Grafiken: Fable gör all pixling (Carls önskan), uppdelad på två samtidiga Fable-agenter (A: golv, väggar, möbler – B: figurer, ikoner, menyer, logga, appikon) efter en gemensam spec (docs/GRAFIK-SPEC.md) med delad palett.
- 2026-12-13 Perspektiv: rakt uppifrån i 3/4 (16 px rutor), rum med väggframsida på norra raden och tunna väggar i övrigt – ett «uppskuret» rum som i genren, men i egen pixelstil. Isometriskt valdes bort: dubbelt så mycket grafik och svårare att bygga med fingret.
- 2026-12-13 Genren «som hospital tycoon»: spelet följer genrens mekanik (rum, personal, köer, forskning, banor med mål och stjärnor) men namn, figurer, rum, krämpor och utseende är egna. Inga namn eller detaljer från något befintligt spel.
- 2026-12-13 «Diagnoser»: påhittade, snälla krämpor (Snuvnäsa, Provnerver, Busfrö, Kompisgnabb …), inga riktiga diagnoser (som ADHD eller dyslexi) – spelet ska inte skämta om verkliga tillstånd. Varje krämpa hör till skolsköterskan, rektorn, skolpsykologen eller kuratorn; några kräver att labbet först forskar fram ett botemedel.
- 2026-12-13 Appskalet (köp, notiser, push-server, statistik, betygsfrågan, självuppdatering via Capgo, hemmabygget i WSL, ASC-verktygen) kopierat från Cafe Tycoon (commit HEAD 13 dec) och omdöpt. Själva spelet är skrivet nytt.
- 2026-12-13 Bygga rum med fingret: man väljer rumstyp, en ruta i minsta storlek dyker upp mitt i bild, man drar den på plats och drar i hörnet för att ändra storlek, ✓ bygger. Dörr och möbler placeras automatiskt (korta vägar på telefon). Extra inredning köps i «Inred».
- 2026-12-13 Kompisar (SPELMENYER) ingår inte i 1.0, samma beslut som Cafe Tycoon. Servernotisen (kom tillbaka-push) från egen server schooltycoon.8bitcat.io ingår.
- Statistik: `befintlig: false` – appen är ny, ingen spelare har data från före statistiken.
- 2026-12-13 Balans: startkassa 12 000 kr i Ekbacka, inlärning 0,046 kunskap per lektionsminut. Provet (två klassrum, sköterska, personalrum) gav 3–5 A första terminen, alltså första stjärnan efter ~8 skoldagar (0,038 gav 0 A och 0,058 gav 10 A).
- 2026-12-13 Sköterskans skåp och ikoner har ett turkost/vitt kors, inte rött kors på vitt (skyddat emblem, risk i App Review).
- 2026-12-13 App Store-kategori: Games (Simulation + Casual), åldersgräns 4+, pris gratis med köp. Köpen: Allt $3.99, Startpaketet/Forskningsbidraget/Toppkandidater $1.99, skolkassor $1.99/$3.99/$9.99 (samma nivåer som butiken i spelet).
- 2026-12-13 Pushservern schooltycoon.8bitcat.io driftsatt (Cloudflare, gratisnivån), text «Eleverna saknar sin rektor!».
- 2026-12-13 1.0 (bygge 2) inskickad till App Review med alla sju köpen (inskick 67835b83), släpps efter godkännande (AFTER_APPROVAL).
- 2026-12-13 Ljudet: AI-ljuden (ACE-Step + Stable Audio) stod sist i GPU-kön (~4 h). 1.0 skickades in med spelets egna syntljud och utan musik i stället för att vänta. AI-ljuden kommer som självuppdatering (Capgo) när kedjan är klar, se KVAR.md.
- 2026-12-13 Elevrutan visar betygsprognos (takten hittills framräknad till terminens slut), inte dagens kunskap.
- 2026-12-13 iPad: gränssnittet hålls minst ~470 punkter brett (S = min(höjd/225, bredd/470)), annars får knappraden inte plats.
- 2026-12-13 «Fler spel»: Cafe Tycoon tas med först när det finns i App Store (lookup gav 0 träffar 13 dec).
