# School Tycoon – grafikspec (för Fable, 2026-12-13)

Spelet: en skolsimulator i pixelstil. Man bygger en skola rum för rum (klassrum, skolsköterskan, rektorn,
skolpsykologen, kuratorn, labbet, personalrum, matsal, toaletter, bibliotek), anställer lärare och elevhälsa,
eleverna går i klasser och får betyg. Eleverna kan få påhittade, snälla «krämpor» (Snuvnäsa, Provnerver,
Busfrö …) och skickas till rätt rum. Man forskar fram nya botemedel i labbet.

Känslan: ett glatt, livligt, lite komiskt managementspel – mycket folk i korridorerna, färgglada rum,
mysiga detaljer. **Helt egen grafik**: inga figurer, logotyper, möbler eller färgscheman från något befintligt
spel. Menyerna ska se ut som skolmaterial: linjerat anteckningsblock, griffeltavla, linjal, blyerts, post-it.

## Teknik

- **Bas: 16 × 16 px per ruta.** Spelet ritar i heltalsskala (×3–×6 på en telefon), utan utjämning.
- **Perspektiv: rakt uppifrån i 3/4 («RPG-vy»)**: golv ses uppifrån, möbler och figurer ses lite snett framifrån
  (man ser framsidan och toppen). Ljuset kommer uppifrån vänster.
- **PNG med alfakanal**, rena pixlar, inga halvgenomskinliga kanter (alfa är 0 eller 255; skuggor under möbler
  får vara en enda halvgenomskinlig svart färg med alfa 70 om du vill, men hellre ingen – spelet ritar skuggan).
- **Kontur:** mörk färgad kontur (inte ren svart), t.ex. #2b1d2e eller en mörkare ton av fyllnaden.
- **Palett:** håll dig till en gemensam palett på ca 40 färger (nedan) så att allt hör ihop. Lägg till enstaka
  toner om det behövs, men inga gradienter.
- Allt läggs under `D:\GamesProjects\school-tycoon\assets\` enligt mapparna nedan, och **varje fil skrivs in i
  `assets/manifest.json`** (format sist i dokumentet).
- Skriv gärna generatorskript i Python (Pillow finns, 12.3) under `D:\GamesProjects\school-tycoon\tools\pix\`
  så att grafiken går att göra om. Spara en översiktsbild per grupp i `assets/_preview/` (förstorad ×4) så att
  den går att granska.

### Grundpalett (förslag, får justeras lätt)

```
kontur      #2b1d2e  #3d2a3f
hud         #f6c9a3  #e0a47c  #b8774f  #8a5236  #5c3524
hår         #2e2224  #5a3a24  #9a5c2e  #d9a441  #e8d07a  #b8432f  #3b3b52
vitt/grått  #fbf7ef  #e6e0d4  #c4bdb0  #948c80  #615a52
trä         #d9a066  #b87a45  #8f5a32  #6b3f22
gult        #ffd95c  #f2b33d
orange/röd  #ee7b3a  #d9493d  #a8323a
rosa/lila   #f29bb5  #c77ab8  #8d5ba8
blått       #a6d8f0  #5fa8e0  #3b6fc2  #2c4a8a
grönt       #b8e07a  #6cc05a  #3e8f4a  #2a6142
turkos      #7fd8c8  #3aa89a
griffel     #2f4a3a  #24382d
```

## 1. Golv – `assets/floors/` (16 × 16, sömlösa, gärna 2 varianter var: `_a` och `_b`)

| Fil | Var | Beskrivning |
|---|---|---|
| `corridor_a/_b` | korridor | ljus linoleum med prickar |
| `wood_a/_b` | klassrum | ljust parkettgolv |
| `carpet_blue_a/_b` | rektorn, bibliotek | blå heltäckningsmatta |
| `carpet_green_a/_b` | skolpsykologen | mjuk grön matta |
| `carpet_red_a/_b` | kuratorn | varm röd/rosa matta |
| `tile_white_a/_b` | skolsköterskan | vita klinkers |
| `tile_blue_a/_b` | toaletter | blå små klinkers |
| `checker_a/_b` | matsalen | rutigt golv |
| `lab_a/_b` | labbet | grått epoxigolv med fläckar |
| `staff_a/_b` | personalrummet | varm orange linoleum |
| `grass_a/_b/_c` | utomhus | gräs, en med blommor |
| `paving_a/_b` | utomhus | gångplattor/skolgård |
| `plot_a` | obebyggd tomt inne i skolan | grått betonggolv med svaga streck (byggbar yta) |

## 2. Väggar – `assets/walls/` (16 × 16 «väggframsida»)

Spelet ritar en rums **norra vägg** som en rad väggframsidor (16 × 16) ovanför rummets översta golvrad, och
övriga väggar som tunna kanter ovanifrån. Rita därför framsidor (det man ser av väggen inifrån rummet).
Översta 3 px = väggens ovankant (ljus list), resten = väggyta, nedersta 2 px = golvlist. Sömlösa i sidled.

`wall_corridor` (krämvit, grön nedre panel) · `wall_class` (ljusgul med träpanel) · `wall_nurse` (vitt kakel)
· `wall_office` (mörk träpanel) · `wall_psych` (lugn lavendel) · `wall_counsel` (mjuk turkos) · `wall_lab` (grå med
rör) · `wall_staff` (orange) · `wall_cafe` (rött/vitt) · `wall_toilet` (blått kakel) · `wall_library` (grön tapet)
· `wall_outer` (rött tegel, ytterväggen)

Överlägg på väggframsida (16 × 16, genomskinligt runt): `wall_window` (fönster med himmel), `wall_door_open`
(dörröppning med öppen dörr, golvet syns), `wall_door_closed` (stängd dörr med litet fönster och skylt).
Sidodörr ovanifrån (dörr i öst/västvägg): `door_side` (16 × 16).

## 3. Möbler och föremål – `assets/objects/`

Ritas i 3/4-vy. **Bredd = fotavtryck × 16.** Höjden får vara högre än fotavtrycket – det överskjutande sticker
upp ovanför (spelet ritar föremålet med nederkanten på fotavtryckets nederkant). Ange `w,h,fw,fh` i manifestet.
Föremål med `wall: true` hängs på väggframsidan (16 px höga, ritas på väggraden).

| Fil | Storlek (px) | Fotavtryck | Beskrivning |
|---|---|---|---|
| **Klassrum** ||||
| `desk_student` | 16×20 | 1×1 | elevbänk med stol, stolen mot söder (eleven sitter vänd mot tavlan i norr) |
| `teacher_desk` | 32×22 | 2×1 | katederbord med äpple och bokhög |
| `blackboard` | 32×16 | wall | griffeltavla med kritklotter (vägg) |
| `globe` | 16×22 | 1×1 | jordglob på pall |
| `shelf_low` | 16×20 | 1×1 | låg bokhylla |
| **Skolsköterskan** ||||
| `nurse_bed` | 16×32 | 1×2 | brits med pappersskydd och kudde |
| `med_cabinet` | 16×26 | 1×1 | vitt skåp med rött plus |
| `sink` | 16×20 | 1×1 | handfat med spegel |
| `eye_chart` | 16×16 | wall | syntavla |
| **Rektorn** ||||
| `principal_desk` | 32×24 | 2×1 | stort skrivbord, lampa, namnskylt, pokal |
| `trophy_case` | 16×28 | 1×1 | vitrinskåp med pokaler |
| `flag_stand` | 16×28 | 1×1 | skolans flagga (egen påhittad symbol: ett uggle-/bokemblem) |
| `diploma` | 16×16 | wall | inramat diplom |
| **Skolpsykologen** ||||
| `couch` | 32×20 | 2×1 | mjuk soffa med kuddar |
| `armchair` | 16×20 | 1×1 | fåtölj |
| `floor_lamp` | 16×28 | 1×1 | golvlampa |
| `painting_calm` | 16×16 | wall | tavla med hav/moln |
| **Kuratorn** ||||
| `round_table` | 32×24 | 2×1 | runt bord med två stolar och tekoppar |
| `beanbag` | 16×16 | 1×1 | saccosäck |
| `toy_shelf` | 16×24 | 1×1 | hylla med spel och gosedjur |
| **Labbet (forskning)** ||||
| `lab_bench` | 32×24 | 2×1 | labbänk med kolvar och bubblande vätska (2 bildrutor: `lab_bench`, `lab_bench_2`) |
| `computer_desk` | 16×24 | 1×1 | skrivbord med gammal dator |
| `whiteboard` | 32×16 | wall | whiteboard med formler |
| `bookstack` | 16×18 | 1×1 | hög med pedagogikböcker |
| **Personalrummet** ||||
| `sofa_staff` | 32×20 | 2×1 | slitet personalrumssoffa |
| `coffee_machine` | 16×26 | 1×1 | kaffebryggare på bänk |
| `fridge` | 16×30 | 1×1 | kylskåp med lappar |
| `staff_table` | 32×22 | 2×1 | bord med stolar och kakburk |
| **Toalett** ||||
| `toilet_stall` | 16×28 | 1×1 | toalettbås (dörr på glänt) |
| **Matsalen** ||||
| `cafe_table` | 32×22 | 2×1 | långbord med bänkar |
| `food_counter` | 32×26 | 2×1 | serveringsdisk med kantiner |
| **Bibliotek** ||||
| `bookshelf_tall` | 16×30 | 1×1 | hög bokhylla full med färgglada böcker |
| `reading_table` | 32×20 | 2×1 | läsbord med lampa |
| **Korridor och entré** ||||
| `locker` | 16×28 | 1×1 | skåp (3 färger: `locker_red`, `locker_blue`, `locker_green`) |
| `plant` | 16×24 | 1×1 | krukväxt |
| `bench` | 32×16 | 2×1 | bänk |
| `vending` | 16×30 | 1×1 | snackautomat |
| `water_fountain` | 16×20 | 1×1 | vattenfontän |
| `trash_bin` | 16×16 | 1×1 | papperskorg |
| `reception_desk` | 32×24 | 2×1 | expeditionens disk |
| `noticeboard` | 16×16 | wall | anslagstavla med lappar |
| `clock` | 16×16 | wall | väggklocka |
| **Utomhus** ||||
| `tree` | 32×40 | 2×2 | lövträd |
| `bush` | 16×16 | 1×1 | buske |
| `bike_rack` | 32×18 | 2×1 | cykelställ med cyklar |
| `flowerbed` | 16×16 | 1×1 | rabatt |
| `school_sign` | 32×26 | 2×1 | skolskylt på stolpar (tom skylt, texten ritas av spelet) |
| `flagpole` | 16×40 | 1×1 | flaggstång med vimpel |

## 4. Figurer – `assets/chars/`

Söta, lite chibi-aktiga figurer, stort huvud. **En bildruta = 16 × 24 px**, fötterna på nedersta raden.
Ett ark per figur, **64 × 72 px**: 4 kolumner × 3 rader.

- Kolumner: `0 stå`, `1 gå steg 1`, `2 gå steg 2`, `3 sitter/arbetar` (eleven sitter vid bänk, personal arbetar)
- Rader: `0 framifrån (söder)`, `1 bakifrån (norr)`, `2 från höger (öster)` – spelet spegelvänder för väster.

| Fil | Vem |
|---|---|
| `student_01` … `student_12` | elever 10–15 år, olika hudtoner, frisyrer, kläder (hoodie, rutig skjorta, klänning, träningsoverall, glasögon, keps …), några med ryggsäck |
| `teacher_01` … `teacher_06` | lärare, vuxna, olika åldrar och stil (kofta, skjorta och slips, blazer, tröja med mönster) |
| `nurse` | skolsköterska, turkos uniform |
| `principal` | rektor, kostym/dräkt, lite stramare |
| `psychologist` | skolpsykolog, stickad kofta och glasögon |
| `counselor` | kurator, mjuk tröja, varm stil |
| `researcher` | forskare/utvecklingspedagog, labbrock och skyddsglasögon |
| `janitor` | vaktmästare, overall och mössa |
| `lunch_lady` | matsalspersonal, förkläde och hårnät |

## 5. Ikoner – `assets/icons/`

**Krämpor (12 × 12)** – visas i en pratbubbla ovanför elevens huvud:
`c_sniffles` (snörvelnäsa) · `c_scrape` (skrubbsår, plåster) · `c_sugar` (sockerkrasch, godis + yr) · `c_yawn`
(gäspsjuka, zzz) · `c_prank` (busfrö, liten groda/vattenballong) · `c_doodle` (klotterklåda, krita) · `c_late`
(sen-sjuka, springande klocka) · `c_giggle` (fnissattack) · `c_testjitters` (provnerver, skakande papper) ·
`c_mathpanic` (siffersnurr, virvel med siffror) · `c_daydream` (dagdrömsdimma, moln) · `c_screen` (skärmögon,
fyrkantiga ögon) · `c_feud` (kompisgnabb, blixt mellan två huvuden) · `c_lonely` (ensamhetsmoln, litet grått moln)
· `c_homesick` (hemlängtan, litet hus med hjärta) · `c_forget` (läxglömska, frågetecken över bok)

**Gränssnitt (16 × 16):** `coin`, `star`, `star_empty`, `heart`, `smile`, `frown`, `book`, `flask`, `teacher`,
`student`, `hammer`, `bulldoze`, `gear`, `pause`, `play`, `fast`, `calendar`, `trophy`, `lock`, `gift`, `bag`
(butik), `friends`, `games` (fler spel), `sound_on`, `sound_off`, `music`, `bell`, `arrow_up`, `close`, `check`,
`fire` (streak), `apple` (betygsbonus), `grade_A` … `grade_F` (betygsbrickor A, B, C, D, E, F i olika färger),
`room_class`, `room_nurse`, `room_principal`, `room_psych`, `room_counsel`, `room_lab`, `room_staff`,
`room_toilet`, `room_cafe`, `room_library`, `room_reception` (små rumssymboler för byggmenyn).

## 6. Menyer – `assets/ui/` (9-slice: hörnen 8 × 8 får inte töjas)

| Fil | Storlek | Beskrivning |
|---|---|---|
| `panel_paper` | 24×24 | linjerat anteckningspapper med röd marginal och spiralhål till vänster |
| `panel_chalk` | 24×24 | griffeltavla med träram (rubriker, stora rutor) |
| `panel_note` | 24×24 | gul post-it (små tips och mål) |
| `btn_yellow` / `btn_yellow_down` | 24×16 | knapp som ser ut som en gul blyertspenna/linjal – träig, tjock |
| `btn_green` / `btn_green_down` | 24×16 | grön knapp (ja/köp) |
| `btn_red` / `btn_red_down` | 24×16 | röd knapp (riv/nej) |
| `btn_blue` / `btn_blue_down` | 24×16 | blå knapp (övrigt) |
| `tab` / `tab_on` | 24×16 | flik som en registerflik i en pärm |
| `bubble` | 16×16 | pratbubbla (9-slice 5 px hörn) med spets nertill i mitten |
| `bar_bg` / `bar_fill` | 16×6 | mätare (bakgrund + fyllnad, töjs i sidled) |
| `cursor_tile` | 16×16 | markering av ruta vid bygge (gul hörnmarkering) |
| `logo` | ca 160×48 | titeln **SCHOOL TYCOON** i tjocka pixelbokstäver, som kritbokstäver/skolstil, med en liten äppel- eller ugglesymbol |
| `appicon` | 1024×1024 | appikonen: rita i 64×64 och förstora ×16 (nearest). Motiv: en glad pixelskola med klocktorn och ett stort guld-«A» eller en äppelsymbol, starka färger, ingen text, **ingen alfa** (helt ogenomskinlig) |

## 7. Manifestet – `assets/manifest.json`

```json
{
  "tile": 16,
  "floors":  { "wood_a": "floors/wood_a.png", "...": "..." },
  "walls":   { "wall_class": "walls/wall_class.png", "wall_window": "walls/wall_window.png" },
  "objects": { "desk_student": { "file": "objects/desk_student.png", "w": 16, "h": 20, "fw": 1, "fh": 1 },
               "blackboard":   { "file": "objects/blackboard.png",   "w": 32, "h": 16, "fw": 2, "fh": 0, "wall": true },
               "lab_bench":    { "file": "objects/lab_bench.png", "w": 32, "h": 24, "fw": 2, "fh": 1, "frames": ["objects/lab_bench.png", "objects/lab_bench_2.png"] } },
  "chars":   { "student_01": "chars/student_01.png" },
  "icons":   { "coin": "icons/coin.png", "c_sniffles": "icons/c_sniffles.png" },
  "ui":      { "panel_paper": { "file": "ui/panel_paper.png", "slice": 8 }, "bubble": { "file": "ui/bubble.png", "slice": 5 }, "logo": "ui/logo.png", "appicon": "ui/appicon.png" }
}
```

Två grafiker arbetar samtidigt: **A** gör avsnitt 1–3 (golv, väggar, möbler), **B** gör 4–6 (figurer, ikoner,
menyer). Var och en skriver sin egen del av manifestet i `assets/manifest-a.json` resp. `assets/manifest-b.json`
med samma format (spelet slår ihop dem). Rör inte den andras filer.
