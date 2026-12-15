# School Tycoon – kvar efter 1.0-inskicket (13 dec 2026)

1. **AI-ljuden – KLART 14 dec**: släppt som självuppdatering 1.3.1 «Musik och ljud» (commit 642004f, tagg v1.3.1). 2 låtar + 18 effekter (st_kedja.sh, st_valj.py auto, kontroll 0 varningar). Kedjan hängde 03:41–05:17 (processen från en stängd session läste disken extremt långsamt); tornet startade om den 05:30, klar 05:54.
2. ~~Cafe Tycoon i «Fler spel»~~ – klart: listan kommer från appar.8bitcat.io sedan 1.3.2.
3. **Efter godkännande:** kolla statistiken för `school-tycoon` på stats.8bitcat.io (intro_klar, forsta_vinst, termin1_klar).
4. **1.1.0 släppt 13 dec** (självuppdatering, commit 065032c): livet i skolan, skolgården, större klassrum, köpa bänkar, vrida rum och saker, snackpengar. Prov: `node tools/liv-prov.mjs <mapp>` och `node tools/rum-prov.mjs <mapp>`. Släpps med `node tools/slapp.mjs 1.1.0 "Livet i skolan och skolgården"`. AI-ljuden släpps nu som 1.2.1.
5. **1.1.1** (13 dec): kompisar, slagsmål på rasten, skåpen används, önskemål och händelsekort, versionsraden, nya rasttider. Prov: `node tools/handelse-prov.mjs <mapp>`.
6. **1.1.2** (13 dec): gatan med skolbussen, cyklister och de som går. Prov: `node tools/gata-prov.mjs`.
7. **1.2.0 släppt 13 dec** (commit a90afcb): högstadium, gymnasium och universitet (föreläsningssal, professorer). Prov: `node tools/stadier-prov.mjs`.
8. **Kvar för de äldre:** större bänkar till tonåringarna (nu skymmer de bänkarna lite), egna repliker för tonåringar och studenter (pratbubblorna är barnens), egna lekplatser för gymnasiet och universitetet (t.ex. utegym, hängmattor, kafé).
9. **1.3.0** (14 dec): tävla med kompisar, med vänkod, kompislistan, hela världen och push när någon går om en. Servern: `bash tools/server-deploy.sh` (Vanner i server/src/skolor.js). Prov: `node server/test-skolor.mjs` och `node tools/tavla-prov.mjs` (mot den riktiga servern, städar själv). App Privacy uppdaterad med `ruby app/tools/apple-privacy.rb satt`. Senare: Game Center-topplistor när det ändå blir ett nytt bygge.
