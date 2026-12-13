# School Tycoon – kvar efter 1.0-inskicket (13 dec 2026)

1. **AI-ljuden** – kedjan `D:\GamesProjects\ai-ljud\st_kedja.sh` står i GPU-kön (`_lock\KO.md`, raden «School-ljud»)
   och startar själv. Logg: `ai-ljud\ut-st-kedja.log`. När den skrivit KLART:
   - `cd D:\GamesProjects\ai-ljud && venv-ace\Scripts\python.exe st_valj.py auto` (väljer och kodar till
     `school-tycoon\audio\sfx\*.m4a` och `audio\music\dag.m4a`, `meny.m4a`), sedan `st_valj.py kontroll`.
   - Ta bort raden «School-ljud» i KO.md och skriv «din tur» till nästa.
   - Släpp som självuppdatering: `node tools/slapp.mjs 1.2.1 "Musik och ljud"` (webben + appen, inget nytt bygge).
2. **Cafe Tycoon i «Fler spel»** när det är ute (id 6846571385, ikon i img/more/).
3. **Efter godkännande:** kolla statistiken för `school-tycoon` på stats.8bitcat.io (intro_klar, forsta_vinst, termin1_klar).
4. **1.1.0 släppt 13 dec** (självuppdatering, commit 065032c): livet i skolan, skolgården, större klassrum, köpa bänkar, vrida rum och saker, snackpengar. Prov: `node tools/liv-prov.mjs <mapp>` och `node tools/rum-prov.mjs <mapp>`. Släpps med `node tools/slapp.mjs 1.1.0 "Livet i skolan och skolgården"`. AI-ljuden släpps nu som 1.2.1.
5. **1.1.1** (13 dec): kompisar, slagsmål på rasten, skåpen används, önskemål och händelsekort, versionsraden, nya rasttider. Prov: `node tools/handelse-prov.mjs <mapp>`.
6. **1.1.2** (13 dec): gatan med skolbussen, cyklister och de som går. Prov: `node tools/gata-prov.mjs`.
7. **1.2.0 släppt 13 dec** (commit a90afcb): högstadium, gymnasium och universitet (föreläsningssal, professorer). Prov: `node tools/stadier-prov.mjs`.
8. **Kvar för de äldre:** större bänkar till tonåringarna (nu skymmer de bänkarna lite), egna repliker för tonåringar och studenter (pratbubblorna är barnens), egna lekplatser för gymnasiet och universitetet (t.ex. utegym, hängmattor, kafé).
