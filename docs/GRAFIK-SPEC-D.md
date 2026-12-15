# School Tycoon – grafikspec D: Kunskapsön (utbyggnaden 1.1, 2026-12-15)

Läs först `docs/GRAFIK-SPEC.md` (teknik, palett, perspektiv, kontur) och titta på förhandsbilderna i
`assets/_preview/` (a-*, b-*, c_*). Allt nytt ska se ut som om samma hand ritat det: 16 px rutor, 3/4-vy, ljus
uppifrån vänster, mörk färgad kontur (#2b1d2e / mörkare ton av fyllnaden, aldrig svart), platta ytor, inga
gradienter eller brus, alfa bara 0 eller 255. Använd paletten i `tools/pix/c/pal.py` (samma som A och B), lägg till
enstaka toner om det behövs.

Utbyggnaden: en ny värld, **Kunskapsön** – en ö med två nya skolor, *Konstskolan Färgklick* (konst och musik) och
*Rymdakademin Polstjärnan* (rymd och vetenskap). Nya rum: **Musiksalen**, **Bildsalen** och **Observatoriet**.
Nya **skoldjur** som går runt i skolan, nya inredningssaker som bildar **samlingar**, och guldstatyer som belöning
när en samling är komplett.

## Leverans

- Generatorskript i Python (Pillow) under `tools/pix/d/` (egen `pal.py` som importerar/kopierar C:s palett,
  `build.py` som bygger allt). Kör: `python tools/pix/d/build.py`.
- Bilderna under `assets/` i mapparna nedan, och **`assets/manifest-d.json`** i samma format som
  `assets/manifest-a.json` / `manifest-c.json` (grupperna `floors`, `walls`, `objects`, `chars`, `icons`, plus
  `event` och `gc` som bara är listor med filnamn). Objekt: `{ "file", "w", "h", "fw", "fh" }`, väggsaker
  `"fh": 0, "wall": true`, animerade `"frames": [fil1, fil2]` (som `lab_bench` i manifest-a).
- Förhandsbilder ×4 i `assets/_preview/d-*.png` (en per grupp), så att Carl kan granska.
- Rör inga befintliga filer i assets/ eller tools/pix/a|b|c.

## 1. Golv – `assets/floors/` (16×16, sömlösa, `_a` och `_b`, sand också `_c`)

| Fil | Rum | Beskrivning |
|---|---|---|
| `parquet_a/_b` | Musiksalen | varmt mörkare fiskbensparkett (honung/brunt) |
| `paint_a/_b` | Bildsalen | ljusgrått betonggolv med färgstänk (få, glada fläckar) |
| `starfloor_a/_b` | Observatoriet | djupblått golv med små guldstjärnor i mönster |
| `sand_a/_b/_c` | ön, utomhus | ljus strandsand, `_c` med snäcka/sjöstjärna |

## 2. Väggar – `assets/walls/` (16×16 väggframsida, som i GRAFIK-SPEC avsnitt 2)

`wall_music` (vinröd/plommon med ljuddämpande paneler), `wall_art` (vit med färgklickar och en tejpad teckning),
`wall_observatory` (nattblå med stjärnor och en rund ventil).

## 3. Föremål – `assets/objects/`

| Fil | px | Fotavtryck | Beskrivning |
|---|---|---|---|
| **Musiksalen** ||||
| `piano` | 32×24 | 2×1 | piano (upprätt), framsidan mot söder, tangenter syns, pall framför ingår inte |
| `drum_kit` | 32×24 | 2×1 | trumset: bastrumma med skolans uggle-emblem, virvel, cymbal |
| `music_stand` | 16×24 | 1×1 | notställ med notblad |
| `guitar_stand` | 16×26 | 1×1 | akustisk gitarr i ställ |
| `jukebox` | 16×28 | 1×1 | retro jukebox, 2 bildrutor (`jukebox`, `jukebox_2`, lamporna skiftar) |
| `music_poster` | 16×16 | wall | affisch med not/gitarr |
| **Bildsalen** ||||
| `easel` | 16×28 | 1×1 | staffli med en glad målning |
| `pottery_wheel` | 16×20 | 1×1 | drejskiva med lerkruka |
| `art_table` | 32×22 | 2×1 | arbetsbord med färgburkar, penslar, papper |
| `sculpture` | 16×28 | 1×1 | rolig abstrakt skulptur på sockel |
| `painting_sun` | 16×16 | wall | inramad solrosmålning |
| **Observatoriet** ||||
| `telescope` | 16×32 | 1×1 | mässingsteleskop på stativ, pekar snett uppåt höger |
| `orrery` | 16×26 | 1×1 | planetmodell (sol + planeter på armar) på bord |
| `rocket_model` | 16×32 | 1×1 | raketmodell på ställ (röd/vit) |
| `astronaut_statue` | 16×30 | 1×1 | liten astronautstaty (vit dräkt, guldvisir) på sockel |
| `space_console` | 32×24 | 2×1 | kontrollbord med skärmar och knappar, 2 bildrutor (`space_console`, `space_console_2`, skärmarna blinkar) |
| `star_map` | 32×16 | wall | stjärnkarta (stjärnbilder med streck) |
| **Skoldjuren** ||||
| `aquarium` | 32×26 | 2×1 | akvarium på skåp, 2 bildrutor (`aquarium`, `aquarium_2`, fiskarna simmar) |
| `pet_bed` | 16×14 | 1×1 | rund djurbädd med kudde |
| **Guldstatyer (samlingarnas belöning)** ||||
| `golden_note` | 16×28 | 1×1 | guldnot på marmorsockel |
| `golden_brush` | 16×28 | 1×1 | guldpensel med färgklick, på sockel |
| `golden_rocket` | 16×28 | 1×1 | guldraket på sockel |
| `golden_paw` | 16×28 | 1×1 | guldtass på sockel |
| **Ön, utomhus** ||||
| `palm` | 32×40 | 2×2 | palm (ersätter lövträdet på ön) |
| `rock` | 16×16 | 1×1 | grå sten med lite mossa (ersätter busken) |
| `shell_bed` | 16×16 | 1×1 | rabatt med snäckor och strandblommor (ersätter rabatten) |

Guldstatyerna: samma sockel, guld i 3–4 toner (#fff3b0 #ffd95c #f2b33d #b8862e), en liten glimt.

## 4. Skoldjur – `assets/chars/` (ark 64×48, ruta 16×16)

Samma upplägg som figurerna (manifest-b `charFrame`), men rutan är **16×16**: 4 kolumner (0 står, 1 steg 1,
2 steg 2, 3 sitter/glad) × 3 rader (0 framifrån/söder, 1 bakifrån/norr, 2 från höger/öster; spelet spegelvänder
för vänster). Fötterna på nedersta raden, djuret ungefär 10–13 px högt, sött och läsbart.

`pet_cat` (rödrandig katt «Smulan»), `pet_rabbit` (vit/grå kanin «Nuppe», hoppar: steg 1 = hopp uppe),
`pet_dog` (liten brun-vit hund «Tass», viftande svans i ruta 3), `pet_turtle` (grön sköldpadda «Turbo» med
röd halsduk, långsam).

## 5. Ikoner – `assets/icons/`

12×12 krämpor (som c_sniffles): `c_stagefright` (skakig mikrofon/darrande knän), `c_spacey` (snurrande planet
runt huvud), `c_inky` (bläckiga fingrar/färgklick).
16×16: `room_music` (not), `room_art` (palett med pensel), `room_observatory` (teleskop), `paw` (tass),
`medal` (medalj med band – prestationer), `album` (samlarpärm), `island` (liten ö med palm), `rocket` (raket).

## 6. App Store-händelsen – `assets/event/` (utan text!)

- `kort.png` 480×270 och `sida.png` 270×480: pixelscen av Kunskapsön – en liten ö i havet med skolan
  (tegel, flagga), en palm, ett observatoriekupol-tak, fyrverkeri/konfetti på en kvällsblå himmel, några elever
  som vinkar på bryggan. Ingen text, inga logotyper. Spelets egen stil och palett.
- `build.py` skriver också `app/store/event/kunskapson/kort.jpg` (1920×1080, ×4 nearest) och `sida.jpg`
  (1080×1920, ×4 nearest), JPEG kvalitet 92, RGB.

## 7. Game Center-medaljer – `app/gc/<id>.png` (512×512, RGB, ingen alfa)

Rita en medalj i 64×64 och förstora ×8 (nearest). Två nivåer: **brons** (`_b`) och **guld** (`_g`). Medaljen:
rund med räfflad kant, band ovanför i skolans färger, och i mitten gruppens ikon (förstorad ×2 från 16×16-ikonen
i `assets/icons/` – samma pixlar, inte omritad). Bakgrund: platt varm griffelgrön (#2f4a3a) med kritprickar.
Grupperna och vilken ikon de använder (filnamn `app/gc/<grupp>_b.png` och `<grupp>_g.png`, 24 bilder):

| grupp | ikon |
|---|---|
| `betyg` | grade_A |
| `elever` | student |
| `botade` | heart |
| `forskning` | flask |
| `stjarnor` | star |
| `kassa` | coin |
| `lek` | e_sparkle → använd `assets/emotes/e_sparkle.png` (eller rita en boll) |
| `samlingar` | album (ny) |
| `husdjur` | paw (ny) |
| `dagar` | calendar |
| `on` | island (ny) |
| `toppskola` | trophy |

Kontrollera i `build.py` att varje fil har rätt storlek och att alfa bara är 0/255 (som `check()` i
tools/pix/c/build.py).
