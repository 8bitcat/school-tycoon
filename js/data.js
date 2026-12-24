// School Tycoon – spelets innehåll: rum, inredning, krämpor, personal, forskning och banorna (skolorna).
// Allt som går att balansera ligger här. Texterna är svenska nycklar som i18n.js översätter.

// ---------- tid ----------
// En skoldag går 07:40–15:00 (+ hemgång). 1× = 6 spelminuter per sekund → en dag ≈ 80 s.
export const DAY_START = 7 * 60 + 40, DAY_END = 15 * 60;
export const MIN_PER_SEC = 6;
export const TERM_DAYS = 8;
// Schemat: lektion / rast / lunch. Lektionstid räknas mot kunskap.
export const SCHEDULE = [
  { from: 7 * 60 + 40, to: 8 * 60 + 10, kind: 'arrive' },
  { from: 8 * 60 + 10, to: 9 * 60, kind: 'lesson' },
  { from: 9 * 60, to: 9 * 60 + 20, kind: 'break' },
  { from: 9 * 60 + 20, to: 11 * 60 + 40, kind: 'lesson' },
  { from: 11 * 60 + 40, to: 12 * 60 + 25, kind: 'lunch' },
  { from: 12 * 60 + 25, to: 14 * 60, kind: 'lesson' },
  { from: 14 * 60, to: 14 * 60 + 25, kind: 'break' },
  { from: 14 * 60 + 25, to: 15 * 60, kind: 'lesson' },
];
export const periodAt = (min) => SCHEDULE.find((p) => min >= p.from && min < p.to) || { kind: 'home', from: DAY_END, to: 24 * 60 };

// ---------- ekonomi ----------
export const ECON = {
  skolpeng: 34,          // kr per elev och dag (staten betalar)
  gradeBonus: { A: 400, B: 200, C: 80, D: 0, E: 0, F: 0 },   // kommunens betygsbonus vid terminsslut
  vendingIncome: 10,     // kr per köp i automaten
  tilePrice: 25,         // kr per ruta golv i ett nytt rum
  refund: 0.5,           // andel tillbaka när man river
};

// ---------- rum ----------
// min: minsta storlek inklusive väggraden överst (rummets översta rad är väggframsidan).
// staff: vilken roll som arbetar där (null = ingen). treats: rollens krämpor behandlas här.
export const ROOMS = {
  class: { name: 'Klassrum', icon: 'room_class', floor: 'wood', wall: 'wall_class', min: [4, 4], max: [11, 9], start: [6, 5], base: 1200, staff: 'teacher', color: '#e8c25a', desc: 'Här går en klass med sin lärare. Fler bänkar = fler elever.' },
  nurse: { name: 'Skolsköterskan', icon: 'room_nurse', floor: 'tile_white', wall: 'wall_nurse', min: [3, 4], max: [6, 6], base: 1400, staff: 'nurse', color: '#7fd8c8', desc: 'Skolsköterskan tar hand om snuva, skrubbsår och annat i kroppen.' },
  toilet: { name: 'Toaletter', icon: 'room_toilet', floor: 'tile_blue', wall: 'wall_toilet', min: [3, 3], max: [6, 5], base: 700, staff: null, color: '#58a2e4', desc: 'Eleverna måste kunna gå på toa. Ger trivsel.' },
  staff: { name: 'Personalrum', icon: 'room_staff', floor: 'staff', wall: 'wall_staff', min: [3, 4], max: [6, 6], base: 900, staff: null, color: '#f07c38', desc: 'Personalen vilar och hämtar kraft här på rasterna.' },
  principal: { name: 'Rektorn', icon: 'room_principal', floor: 'carpet_blue', wall: 'wall_office', min: [3, 4], max: [6, 6], base: 2200, staff: 'principal', color: '#4470cc', desc: 'Rektorn reder ut busfrön och klotter och höjer skolans rykte.', unique: true },
  counsel: { name: 'Kuratorn', icon: 'room_counsel', floor: 'carpet_red', wall: 'wall_counsel', min: [3, 4], max: [6, 6], base: 1800, staff: 'counselor', color: '#f08eaa', desc: 'Kuratorn hjälper med kompisgnabb, ensamhet och hemlängtan.' },
  psych: { name: 'Skolpsykologen', icon: 'room_psych', floor: 'carpet_green', wall: 'wall_psych', min: [3, 4], max: [6, 6], base: 2000, staff: 'psychologist', color: '#ca6694', desc: 'Skolpsykologen lugnar provnerver, siffersnurr och dagdrömmar.' },
  lab: { name: 'Labbet', icon: 'room_lab', floor: 'lab', wall: 'wall_lab', min: [4, 4], max: [8, 7], base: 2600, staff: 'researcher', color: '#6cc04e', desc: 'Forskarna tar fram nya botemedel och bättre undervisning.' },
  cafe: { name: 'Matsalen', icon: 'room_cafe', floor: 'checker', wall: 'wall_cafe', min: [5, 4], max: [10, 8], base: 2400, staff: null, color: '#dc4c44', desc: 'Lunch! Mätta elever trivs och orkar lära sig mer.' },
  library: { name: 'Biblioteket', icon: 'room_library', floor: 'carpet_blue', wall: 'wall_library', min: [4, 4], max: [9, 7], base: 2000, staff: null, color: '#357f3e', desc: 'Eleverna läser på rasterna. Hela skolan lär sig lite snabbare.' },
  // Kunskapsön (1.4): rum utan personal som eleverna besöker på rasterna
  music: { name: 'Musiksalen', icon: 'room_music', floor: 'parquet', wall: 'wall_music', min: [4, 4], max: [9, 7], base: 2400, staff: null, color: '#7852aa', isNew: true, desc: 'Eleverna spelar och sjunger på rasterna: gladare elever i hela skolan.' },
  art: { name: 'Bildsalen', icon: 'room_art', floor: 'paint', wall: 'wall_art', min: [4, 4], max: [9, 7], base: 2200, staff: null, color: '#f2b03c', isNew: true, desc: 'Eleverna målar och drejar på rasterna. Kreativa elever lär sig snabbare.' },
  observatory: { name: 'Observatoriet', icon: 'room_observatory', floor: 'starfloor', wall: 'wall_observatory', min: [4, 4], max: [8, 7], base: 3200, staff: null, color: '#3452a4', isNew: true, desc: 'Teleskop och planeter: labbet forskar snabbare och ryktet växer.' },
  // Idrottsön (apprapporten 17 dec, s9)
  gymhall: { name: 'Gympasalen', icon: 'room_gym', floor: 'gymfloor', wall: 'wall_gym', min: [5, 4], max: [11, 8], base: 2600, staff: null, color: '#efb87a', isNew: true, desc: 'Basket och gympa på rasterna: gladare elever som orkar mer.' },
  pool: { name: 'Simhallen', icon: 'room_pool', floor: 'pooltile', wall: 'wall_pool', min: [6, 5], max: [11, 8], base: 3400, staff: null, color: '#58a2e4', isNew: true, desc: 'Eleverna simmar på rasterna: gladare elever och färre krämpor.' },
};
// Skolmaten (apprapporten 21 dec, s104): veckans meny i matsalen. kr = per elev och skoldag, happy = trivsel,
// learn = lärtakt (fisk). rop = vad eleverna ropar när det är lunch.
export const MENYER = {
  husman: { name: 'Husmanskost', kr: 0, happy: 0, learn: 0, rop: ['Mat!', 'Mums!'] },
  fisk: { name: 'Fisk och potatis', kr: 3, happy: 2, learn: 0.04, rop: ['Fisk!', 'Mums, fisk!'] },
  tacos: { name: 'Tacos', kr: 5, happy: 5, learn: 0, rop: ['Tacos!', 'Tacodag!'] },
  pannkakor: { name: 'Pannkakor', kr: 7, happy: 8, learn: 0, rop: ['Pannkakor!', 'Med sylt!'] },
};
export const MENY_ORDER = ['husman', 'fisk', 'tacos', 'pannkakor'];
export const ROOM_ORDER = ['class', 'toilet', 'nurse', 'staff', 'principal', 'counsel', 'psych', 'lab', 'cafe', 'library', 'music', 'art', 'observatory', 'gymhall', 'pool'];
// rasternas besöksrum: hur mycket ett besök ger (trivsel) och vilket slags platser (spots) rummet har
export const VISIT = { music: { use: 'jam', happy: 4, wait: 14 }, art: { use: 'paint', happy: 3, wait: 16 }, observatory: { use: 'stargaze', happy: 3, wait: 12 }, gymhall: { use: 'sport', happy: 4, wait: 14 }, pool: { use: 'swim', happy: 5, wait: 16 } };

// ---------- inredning (Inred-menyn): ställs i korridoren eller i ett rum ----------
// decor: trivsel/lärande runt saken. wall: hängs på en väggrad. room: får bara stå i den rumstypen.
// rot: kan vridas (har sido- och baksidesbild); symmetriska saker kan bara flyttas.
export const DECOR = {
  desk: { name: 'Elevbänk', obj: 'desk_student', price: 120, decor: 0, room: 'class', desc: 'En bänk till i klassrummet = en elev till.' },
  plant: { name: 'Krukväxt', obj: 'plant', price: 90, decor: 2, desc: 'Lite grönt gör alla gladare.' },
  bench: { name: 'Bänk', obj: 'bench', price: 160, decor: 2, w: 2, rest: true, rot: true, desc: 'Eleverna sitter och pratar på rasten.' },
  locker_red: { name: 'Skåp (rött)', obj: 'locker_red', price: 120, decor: 1, rot: true, desc: 'Eleverna har sina saker här.' },
  locker_blue: { name: 'Skåp (blått)', obj: 'locker_blue', price: 120, decor: 1, rot: true, desc: 'Eleverna har sina saker här.' },
  locker_green: { name: 'Skåp (grönt)', obj: 'locker_green', price: 120, decor: 1, rot: true, desc: 'Eleverna har sina saker här.' },
  vending: { name: 'Snackautomat', obj: 'vending', price: 450, decor: 1, vending: true, rot: true, desc: 'Ger pengar och glada elever – men skräp.' },
  water_fountain: { name: 'Vattenfontän', obj: 'water_fountain', price: 260, decor: 2, rot: true, desc: 'Törstiga elever trivs bättre.' },
  trash_bin: { name: 'Papperskorg', obj: 'trash_bin', price: 60, decor: 0, bin: true, desc: 'Mindre skräp på golvet.' },
  bookshelf_tall: { name: 'Bokhylla', obj: 'bookshelf_tall', price: 220, decor: 2, learn: 0.02, rot: true, desc: 'Böcker inom räckhåll: +lärande i rummet.' },
  globe: { name: 'Jordglob', obj: 'globe', price: 180, decor: 2, learn: 0.02, desc: '+lärande i klassrummet.' },
  floor_lamp: { name: 'Golvlampa', obj: 'floor_lamp', price: 140, decor: 2, desc: 'Mysig belysning.' },
  beanbag: { name: 'Saccosäck', obj: 'beanbag', price: 150, decor: 2, desc: 'Skön att vila i.' },
  trophy_case: { name: 'Pokalskåp', obj: 'trophy_case', price: 600, decor: 3, rep: 1, rot: true, desc: 'Visar skolans stolthet: +rykte.' },
  noticeboard: { name: 'Anslagstavla', obj: 'noticeboard', price: 80, decor: 1, wall: true, desc: 'Lappar om allt som händer.' },
  clock: { name: 'Väggklocka', obj: 'clock', price: 70, decor: 1, wall: true, desc: 'Ingen kommer för sent (nästan).' },
  painting_calm: { name: 'Tavla', obj: 'painting_calm', price: 120, decor: 2, wall: true, desc: 'Lugnande konst.' },
  diploma: { name: 'Diplom', obj: 'diploma', price: 100, decor: 1, wall: true, desc: 'Skolans utmärkelser.' },
  // Lyxpaketet (köpet lyx, apprapporten 17 dec p8): finns inte att köpa för spelpengar. Bänkarna går att ställa ut flera av.
  lyx_fontan: { name: 'Marmorfontän', obj: 'lyx_fontan', price: 0, decor: 6, rep: 1, w: 2, iap: 'lyx', desc: 'Lyxpaketet: porlande vatten mitt i skolan, +trivsel och +rykte.' },
  lyx_bank: { name: 'Regnbågsbänk', obj: 'lyx_bank', price: 0, decor: 4, w: 2, rest: true, iap: 'lyx', flera: true, desc: 'Lyxpaketet: eleverna sitter här på rasten. Ställ ut så många du vill.' },
  golden_apple: { name: 'Guldäpplet', obj: 'golden_apple', price: 0, decor: 6, rep: 2, iap: 'starter', desc: 'Startpaketets staty: +trivsel och +rykte.' },
  // Kunskapsön (1.4): samlarsaker (samlingar i js/samlingar.js) och guldstatyerna som samlingarna ger
  jukebox: { name: 'Jukebox', obj: 'jukebox', price: 520, decor: 3, set: 'musik', desc: 'Rastens hitlista. Del av Musiksamlingen.' },
  guitar_stand: { name: 'Gitarr', obj: 'guitar_stand', price: 240, decor: 2, set: 'musik', desc: 'Någon spelar alltid samma tre ackord. Musiksamlingen.' },
  music_stand: { name: 'Notställ', obj: 'music_stand', price: 120, decor: 1, set: 'musik', desc: 'Noter till skolans egen sång. Musiksamlingen.' },
  drum_kit: { name: 'Trumset', obj: 'drum_kit', price: 680, decor: 3, w: 2, set: 'musik', desc: 'Bom-tschack! Musiksamlingen.' },
  easel: { name: 'Staffli', obj: 'easel', price: 200, decor: 2, set: 'konst', desc: 'En glad målning på gång. Konstsamlingen.' },
  pottery_wheel: { name: 'Drejskiva', obj: 'pottery_wheel', price: 300, decor: 2, set: 'konst', desc: 'Lerkrukor i alla former. Konstsamlingen.' },
  sculpture: { name: 'Skulptur', obj: 'sculpture', price: 420, decor: 3, set: 'konst', desc: 'Ingen vet vad den föreställer. Konstsamlingen.' },
  painting_sun: { name: 'Solrosmålning', obj: 'painting_sun', price: 160, decor: 2, wall: true, set: 'konst', desc: 'Solrosor i guldram. Konstsamlingen.' },
  telescope: { name: 'Teleskop', obj: 'telescope', price: 650, decor: 2, learn: 0.02, set: 'rymd', desc: 'Månens kratrar på nära håll. Rymdsamlingen.' },
  orrery: { name: 'Planetmodell', obj: 'orrery', price: 480, decor: 2, learn: 0.02, set: 'rymd', desc: 'Planeterna snurrar runt solen. Rymdsamlingen.' },
  rocket_model: { name: 'Raketmodell', obj: 'rocket_model', price: 520, decor: 2, set: 'rymd', desc: '3 … 2 … 1 … Rymdsamlingen.' },
  astronaut_statue: { name: 'Astronautstaty', obj: 'astronaut_statue', price: 700, decor: 3, rep: 1, set: 'rymd', desc: 'Ett litet steg för en elev. Rymdsamlingen.' },
  swim_ring: { name: 'Livboj', obj: 'swim_ring', price: 240, decor: 2, desc: 'Röd och vit, för säkerhets skull.' },
  aquarium: { name: 'Akvarium', obj: 'aquarium', price: 800, decor: 4, w: 2, desc: 'Fiskarna lugnar hela korridoren.' },
  pet_bed: { name: 'Djurbädd', obj: 'pet_bed', price: 90, decor: 1, desc: 'Skoldjuren sover gärna här.' },
  golden_note: { name: 'Guldnoten', obj: 'golden_note', price: 0, decor: 6, rep: 2, reward: 'musik', desc: 'Belöning för Musiksamlingen: +trivsel och +rykte.' },
  golden_brush: { name: 'Guldpenseln', obj: 'golden_brush', price: 0, decor: 6, rep: 2, reward: 'konst', desc: 'Belöning för Konstsamlingen: +trivsel och +rykte.' },
  golden_rocket: { name: 'Guldraketen', obj: 'golden_rocket', price: 0, decor: 6, rep: 2, reward: 'rymd', desc: 'Belöning för Rymdsamlingen: +trivsel och +rykte.' },
  golden_paw: { name: 'Guldtassen', obj: 'golden_paw', price: 0, decor: 6, rep: 2, reward: 'djur', desc: 'Belöning för alla fyra skoldjuren: +trivsel och +rykte.' },
};
export const DECOR_ORDER = ['desk', 'plant', 'bench', 'trash_bin', 'water_fountain', 'vending', 'locker_red', 'locker_blue', 'locker_green', 'bookshelf_tall', 'globe', 'floor_lamp', 'beanbag', 'trophy_case', 'noticeboard', 'clock', 'painting_calm', 'diploma', 'aquarium', 'pet_bed',
  'jukebox', 'guitar_stand', 'music_stand', 'drum_kit', 'easel', 'pottery_wheel', 'sculpture', 'painting_sun', 'telescope', 'orrery', 'rocket_model', 'astronaut_statue',
  'swim_ring', 'lyx_fontan', 'lyx_bank', 'golden_apple', 'golden_note', 'golden_brush', 'golden_rocket', 'golden_paw'];

// ---------- samlingar (1.4): placera alla saker i en samling (i vilken skola som helst) → belöning ----------
// djur-samlingen är skoldjuren (js/samlingar.js). kr och rep ges en gång; statyn blir gratis i Inred i alla skolor.
export const SETS = {
  musik: { name: 'Musiksamlingen', icon: 'room_music', items: ['jukebox', 'guitar_stand', 'music_stand', 'drum_kit'], kr: 3000, statue: 'golden_note' },
  konst: { name: 'Konstsamlingen', icon: 'room_art', items: ['easel', 'pottery_wheel', 'sculpture', 'painting_sun'], kr: 3000, statue: 'golden_brush' },
  rymd: { name: 'Rymdsamlingen', icon: 'rocket', items: ['telescope', 'orrery', 'rocket_model', 'astronaut_statue'], kr: 5000, statue: 'golden_rocket' },
  djur: { name: 'Skoldjuren', icon: 'paw', pets: ['cat', 'rabbit', 'dog', 'turtle'], kr: 5000, statue: 'golden_paw' },
};
export const SET_ORDER = ['musik', 'konst', 'rymd', 'djur'];
// ---------- skoldjuren (1.4): går runt i skolan och på gården, eleverna klappar dem (+trivsel) ----------
// how: vad som låser upp djuret (eller köpet Skoldjurspaketet). Ett upplåst djur finns i alla skolor.
export const PETS = {
  cat: { name: 'Katten Smulan', sprite: 'pet_cat', speed: 0.9, how: { t: 'starsTotal', n: 6 }, desc: 'Sover helst i solen i korridoren.' },
  rabbit: { name: 'Kaninen Nuppe', sprite: 'pet_rabbit', speed: 1.1, how: { t: 'setDone', n: 1 }, desc: 'Hoppar runt och äter upp suddgummin.' },
  dog: { name: 'Hunden Tass', sprite: 'pet_dog', speed: 1.2, how: { t: 'levelStar', level: 5 }, desc: 'Vill alltid vara med och leka på rasten.' },
  turtle: { name: 'Sköldpaddan Turbo', sprite: 'pet_turtle', speed: 0.35, how: { t: 'levelStars', level: 6, n: 2 }, desc: 'Världens långsammaste skolmaskot.' },
};
export const PET_ORDER = ['cat', 'rabbit', 'dog', 'turtle'];
export const PET_HOW = { starsTotal: '{0} stjärnor totalt', setDone: 'Klara en samling', levelStar: 'En stjärna i Konstskolan Färgklick', levelStars: '{0} stjärnor i Rymdakademin Polstjärnan' };

// ---------- skolgården (Bygg-menyn, utomhus) ----------
// Lekplatser är ytor på marken (blockerar inte), med platser (slots) där eleverna leker på rasterna.
// w×h: rutor. fun: trivsel för hela skolan (summan räknas med tak). slots: [x, y, vänd] relativt ytans hörn.
export const YARD = {
  football: { name: 'Fotbollsplan', w: 8, h: 5, price: 900, fun: 4, icon: 'e_ball', desc: 'Två lag, två mål – och mycket jubel.',
    slots: [[0, 2, 'right'], [2, 1, 'right'], [2, 3, 'right'], [3, 2, 'right'], [4, 2, 'left'], [5, 1, 'left'], [5, 3, 'left'], [7, 2, 'left']] },
  king: { name: 'Kungplan', w: 4, h: 4, price: 350, fun: 2, icon: 'e_ball', desc: 'Fyra rutor och en boll. Vem blir kung?',
    slots: [[0, 0, 'right'], [3, 0, 'left'], [0, 3, 'right'], [3, 3, 'left']] },
  hopscotch: { name: 'Hoppa hage', w: 3, h: 5, price: 150, fun: 1, icon: 'e_sparkle', desc: 'Krita på asfalten. Hoppa utan att trampa på strecken!',
    slots: [[1, 4, 'up'], [0, 4, 'right'], [2, 4, 'left']] },
  jumprope: { name: 'Hopprep', w: 3, h: 2, price: 200, fun: 1, icon: 'e_sparkle', desc: 'Två snurrar, en hoppar. Hur många hopp klarar ni?',
    slots: [[1, 1, 'down'], [0, 1, 'right'], [2, 1, 'left']] },
  swings: { name: 'Gungor', w: 3, h: 2, price: 600, fun: 3, sprite: 'swings', icon: 'e_heart', desc: 'Högre, högre! Alla vill gunga.',
    slots: [[0, 1, 'down'], [1, 1, 'down']] },
  sandbox: { name: 'Sandlåda', w: 3, h: 3, price: 400, fun: 2, sprite: 'sandbox', icon: 'e_sparkle', desc: 'Sandslott och tunnlar på rasten.',
    slots: [[0, 1, 'right'], [2, 1, 'left'], [1, 2, 'up']] },
  basket: { name: 'Basketkorg', w: 3, h: 4, price: 500, fun: 2, sprite: 'hoop', icon: 'e_bball', desc: 'Skjut, studsa, swish!',
    slots: [[1, 3, 'up'], [0, 2, 'up'], [2, 2, 'up']] },
  climber: { name: 'Klätterställning', w: 3, h: 2, price: 700, fun: 3, sprite: 'climber', icon: 'e_star', desc: 'Klättra upp och åk rutschkana ner.',
    slots: [[0, 1, 'up'], [1, 1, 'down'], [2, 1, 'down']] },
};
export const YARD_ORDER = ['hopscotch', 'jumprope', 'king', 'sandbox', 'basket', 'swings', 'climber', 'football'];
export const STREET_ROWS = 4; // gatan längst ner: trottoar, trottoarkant och två körfält (läggs till under skolgården)
export const YARD_ROWS = 8;   // extra gräsrader söder om skolan (skolgården); nya rader läggs bara till nedtill

// ---------- personal ----------
// salary: kr per dag vid skicklighet 1; +per stjärna. Skickligheten 1–5 styr fart och träffsäkerhet.
export const ROLES = {
  teacher: { name: 'Lärare', plural: 'Lärare', sprites: ['teacher_01', 'teacher_02', 'teacher_03', 'teacher_04', 'teacher_05', 'teacher_06'], salary: 70, per: 22, room: 'class', desc: 'Undervisar en klass. Skickligare lärare ger högre betyg.' },
  nurse: { name: 'Skolsköterska', plural: 'Skolsköterskor', sprites: ['nurse'], salary: 80, per: 20, room: 'nurse', desc: 'Behandlar krämpor i kroppen.' },
  principal: { name: 'Rektor', plural: 'Rektorer', sprites: ['principal'], salary: 120, per: 25, room: 'principal', desc: 'Reder ut bus. Bara en rektor per skola.', unique: true },
  counselor: { name: 'Kurator', plural: 'Kuratorer', sprites: ['counselor'], salary: 85, per: 20, room: 'counsel', desc: 'Hjälper med kompisar och känslor.' },
  psychologist: { name: 'Skolpsykolog', plural: 'Skolpsykologer', sprites: ['psychologist'], salary: 95, per: 22, room: 'psych', desc: 'Hjälper med nerver och tankar.' },
  researcher: { name: 'Forskare', plural: 'Forskare', sprites: ['researcher'], salary: 90, per: 25, room: 'lab', desc: 'Forskar i labbet.' },
  janitor: { name: 'Vaktmästare', plural: 'Vaktmästare', sprites: ['janitor'], salary: 55, per: 12, room: null, desc: 'Plockar skräp och håller skolan fin.' },
};
export const ROLE_ORDER = ['teacher', 'nurse', 'janitor', 'principal', 'counselor', 'psychologist', 'researcher'];
export const TRAITS = [
  { id: 'peppig', name: 'Peppig', desc: '+trivsel i rummet', fx: { happy: 0.1 } },
  { id: 'lugn', name: 'Lugn', desc: 'blir sällan trött', fx: { energy: 0.5 } },
  { id: 'strang', name: 'Sträng', desc: '+lärande, -trivsel', fx: { learn: 0.08, happy: -0.06 } },
  { id: 'rolig', name: 'Rolig', desc: 'eleverna skrattar: +trivsel', fx: { happy: 0.08 } },
  { id: 'noggrann', name: 'Noggrann', desc: 'lyckas oftare', fx: { cure: 0.08 } },
  { id: 'snabb', name: 'Snabb', desc: 'arbetar fortare', fx: { speed: 0.2 } },
  { id: 'nyfiken', name: 'Nyfiken', desc: '+forskning och lärande', fx: { research: 0.2, learn: 0.04 } },
  { id: 'sovig', name: 'Sömnig', desc: 'tröttnar fort', fx: { energy: -0.4 } },
];
// lärare som utvecklas (apprapporten 17 dec, s7): ett ämne efter första terminen, erfarenhet varje termin, kurser
export const AMNEN = [
  { id: 'matte', name: 'Matte', desc: '+lärande', icon: 'flask', fx: { learn: 0.07 } },
  { id: 'sprak', name: 'Språk', desc: '+lärande och trivsel', icon: 'book', fx: { learn: 0.03, happy: 0.04 } },
  { id: 'idrott', name: 'Idrott', desc: '+trivsel och ork', icon: 'medal', fx: { happy: 0.03, energy: 0.3 } },
  { id: 'musik', name: 'Musik', desc: '+trivsel', icon: 'music', fx: { happy: 0.08 } },
];
export const ERF_STEG = (erf) => (erf >= 4 ? 'Veteran' : erf >= 2 ? 'Erfaren' : 'Ny');
export const erfBonus = (erf) => Math.min(0.09, (erf || 0) * 0.015);   // på lärande, fart och forskning
export const kursPris = (skill, level) => Math.round(500 * skill * (1 + level * 0.3) / 50) * 50;
// utflykter (apprapporten 17 dec, s8): en klass är borta en skoldag och kommer tillbaka gladare och klokare
export const UTFLYKT_MAL = ['Museet', 'Djurparken', 'Vetenskapscentret', 'Skogen', 'Slottet', 'Planetariet'];
export const utflyktPris = (n, level) => Math.max(200, Math.round(n * 40 * (1 + level * 0.3) / 50) * 50);
export const FIRST = ['Alva', 'Bo', 'Cecilia', 'David', 'Elin', 'Farid', 'Greta', 'Hugo', 'Ines', 'Jonas', 'Karin', 'Leo', 'Maja', 'Nils', 'Olivia', 'Per', 'Rut', 'Sami', 'Tove', 'Ulf', 'Vera', 'Yusuf', 'Åsa', 'Ebba', 'Anton', 'Linnea', 'Omar', 'Signe', 'Viktor', 'Wilma', 'Amir', 'Klara', 'Theo', 'Nora', 'Emil', 'Saga', 'Ali', 'Freja', 'Milo', 'Stina'];
export const LAST = ['Ek', 'Lind', 'Berg', 'Strand', 'Holm', 'Dahl', 'Sjö', 'Ström', 'Lund', 'Björk', 'Nord', 'Ås', 'Vik', 'Hed', 'Mark', 'Kvist', 'Falk', 'Gran', 'Rönn', 'Alm'];
export const STUDENT_SPRITES = ['student_01', 'student_02', 'student_03', 'student_04', 'student_05', 'student_06', 'student_07', 'student_08', 'student_09', 'student_10', 'student_11', 'student_12'];
// Skolstadierna (Carl 13 dec: «barnen ser så små ut … highschool när de är äldre … och university med större aulor och
// professorer som skriver på tavlan»). Varje skola har ett stadium. Äldre elever är längre (Fables ark, cellH i assets.js).
const range = (p, n) => Array.from({ length: n }, (_, i) => `${p}_${String(i + 1).padStart(2, '0')}`);
export const STAGES = {
  lag: { name: 'Lågstadium', students: STUDENT_SPRITES },
  hog: { name: 'Högstadium', students: range('teen', 10) },
  gym: { name: 'Gymnasium', students: range('teen', 10) },
  uni: { name: 'Universitet', students: range('uni', 8), teachers: range('professor', 4), lecture: true, noBus: true },
};
// byter namn och figurer för skolans stadium (anropas när en skola startas eller laddas)
const BASE = { cls: { ...ROOMS.class }, tch: { ...ROLES.teacher } };
export function applyStage(level) {
  const st = STAGES[level.stage || 'lag'];
  Object.assign(ROOMS.class, BASE.cls); Object.assign(ROLES.teacher, BASE.tch);
  if (st.lecture) {
    Object.assign(ROOMS.class, { name: 'Föreläsningssal', desc: 'Här föreläser en professor. Fler platser = fler studenter.', min: [7, 6], start: [8, 6], max: [13, 10] });
    Object.assign(ROLES.teacher, { name: 'Professor', plural: 'Professorer', sprites: st.teachers, desc: 'Föreläser i en sal. Skickligare professorer ger högre betyg.' });
  }
  return st;
}

// ---------- krämpor ----------
// role: vem som behandlar. research: måste forskas fram först (id i RESEARCH). pen: hur mycket mindre eleven lär
// sig medan krämpan pågår. time: behandlingstid i spelminuter. lvl: från vilken skola krämpan kan dyka upp.
export const CONDITIONS = {
  sniffles: { name: 'Snuvnäsa', icon: 'c_sniffles', role: 'nurse', pen: 0.5, time: 30, lvl: 1, desc: 'Snörvlar så att ingen hör läraren.' },
  scrape: { name: 'Skrubbknä', icon: 'c_scrape', role: 'nurse', pen: 0.3, time: 20, lvl: 1, desc: 'Ramlade på rasten. Behöver ett plåster.' },
  sugar: { name: 'Sockerkrasch', icon: 'c_sugar', role: 'nurse', pen: 0.6, time: 30, lvl: 1, desc: 'Åt tolv godisbitar till frukost.' },
  prank: { name: 'Busfrö', icon: 'c_prank', role: 'principal', pen: 0.5, time: 35, lvl: 2, desc: 'Gömmer grodor i lärarens låda.' },
  doodle: { name: 'Klotterklåda', icon: 'c_doodle', role: 'principal', pen: 0.4, time: 30, lvl: 2, desc: 'Ritar på allt utom i skrivboken.' },
  feud: { name: 'Kompisgnabb', icon: 'c_feud', role: 'counselor', pen: 0.5, time: 40, lvl: 2, desc: 'Osams med bästisen sedan i morse.' },
  lonely: { name: 'Ensamhetsmoln', icon: 'c_lonely', role: 'counselor', pen: 0.5, time: 40, lvl: 2, desc: 'Ett litet grått moln följer efter.' },
  testjitters: { name: 'Provnerver', icon: 'c_testjitters', role: 'psychologist', pen: 0.6, time: 40, lvl: 3, desc: 'Darrar så att pennan skakar.' },
  mathpanic: { name: 'Siffersnurr', icon: 'c_mathpanic', role: 'psychologist', pen: 0.6, time: 40, lvl: 3, desc: 'Siffrorna dansar runt i huvudet.' },
  daydream: { name: 'Dagdrömsdimma', icon: 'c_daydream', role: 'psychologist', pen: 0.5, time: 35, lvl: 3, desc: 'Är i rymden i stället för i klassrummet.' },
  screen: { name: 'Skärmögon', icon: 'c_screen', role: 'nurse', research: 'cure_screen', pen: 0.6, time: 35, lvl: 3, desc: 'Ögonen har blivit fyrkantiga.' },
  forget: { name: 'Läxglömska', icon: 'c_forget', role: 'psychologist', research: 'cure_forget', pen: 0.5, time: 40, lvl: 3, desc: 'Läxan? Vilken läxa?' },
  yawn: { name: 'Gäspsjuka', icon: 'c_yawn', role: 'nurse', research: 'cure_yawn', pen: 0.7, time: 30, lvl: 4, desc: 'Gäspar så att hela klassen smittas.' },
  giggle: { name: 'Fnissattack', icon: 'c_giggle', role: 'principal', research: 'cure_giggle', pen: 0.6, time: 35, lvl: 4, desc: 'Kan inte sluta fnissa.' },
  homesick: { name: 'Hemlängtan', icon: 'c_homesick', role: 'counselor', pen: 0.5, time: 40, lvl: 4, desc: 'Saknar katten där hemma.' },
  late: { name: 'Sen-sjuka', icon: 'c_late', role: 'principal', research: 'cure_late', pen: 0.4, time: 30, lvl: 4, desc: 'Kommer alltid tio minuter för sent.' },
  // Kunskapsön (1.4)
  stagefright: { name: 'Scenskräck', icon: 'c_stagefright', role: 'counselor', pen: 0.5, time: 35, lvl: 6, desc: 'Blir knäsvag så fort någon säger «redovisning».' },
  inky: { name: 'Bläckfingrar', icon: 'c_inky', role: 'nurse', pen: 0.3, time: 20, lvl: 6, desc: 'Har målat sig blå upp till armbågarna.' },
  spacey: { name: 'Rymdsnurr', icon: 'c_spacey', role: 'psychologist', research: 'cure_spacey', pen: 0.6, time: 40, lvl: 7, desc: 'Har tittat för länge i teleskopet och snurrar.' },
  sprain: { name: 'Stukad fot', icon: 'c_sprain', role: 'nurse', pen: 0.4, time: 25, lvl: 8, desc: 'Landade snett efter ett hopp i basketen.' },
  cramp: { name: 'Kramp', icon: 'c_cramp', role: 'nurse', pen: 0.3, time: 20, lvl: 8, desc: 'Sprang tio varv utan att stretcha.' },
  chlorine: { name: 'Klorögon', icon: 'c_chlorine', role: 'nurse', pen: 0.3, time: 20, lvl: 9, desc: 'Simmade hela förmiddagen utan simglasögon.' },
  nerves: { name: 'Tävlingsnerver', icon: 'c_nerves', role: 'psychologist', research: 'cure_nerves', pen: 0.6, time: 40, lvl: 9, desc: 'Kan inte sova inför idrottsdagen.' },
};
export const ROLE_ROOM = { nurse: 'nurse', principal: 'principal', counselor: 'counsel', psychologist: 'psych', teacher: 'class', researcher: 'lab' };

// ---------- forskning (labbet) ----------
// pts: forskningspoäng. Forskare ger 1 poäng per spelminut × skicklighet/3. lvl: från vilken skola.
export const RESEARCH = {
  cure_screen: { name: 'Blinkglasögon', kind: 'cure', cond: 'screen', pts: 900, lvl: 3, desc: 'Bot mot Skärmögon (skolsköterskan).' },
  cure_forget: { name: 'Minneslappar', kind: 'cure', cond: 'forget', pts: 1100, lvl: 3, desc: 'Bot mot Läxglömska (skolpsykologen).' },
  learn1: { name: 'Lekfull matte', kind: 'learn', val: 0.08, pts: 1200, lvl: 3, desc: '+8 % lärande i alla klassrum.' },
  cure1: { name: 'Bättre plåster', kind: 'cure_all', val: 0.1, pts: 800, lvl: 3, desc: '+10 % lyckade behandlingar.' },
  happy1: { name: 'Rastaktiviteter', kind: 'happy', val: 0.08, pts: 1000, lvl: 3, desc: '+trivsel på rasterna.' },
  cure_yawn: { name: 'Pigg-gympa', kind: 'cure', cond: 'yawn', pts: 1300, lvl: 4, desc: 'Bot mot Gäspsjuka (skolsköterskan).' },
  cure_giggle: { name: 'Allvarsövningar', kind: 'cure', cond: 'giggle', pts: 1300, lvl: 4, desc: 'Bot mot Fnissattack (rektorn).' },
  cure_late: { name: 'Väckarklocka 3000', kind: 'cure', cond: 'late', pts: 1200, lvl: 4, desc: 'Bot mot Sen-sjuka (rektorn).' },
  learn2: { name: 'Flippat klassrum', kind: 'learn', val: 0.1, pts: 2200, lvl: 4, desc: '+10 % lärande i alla klassrum.' },
  prevent1: { name: 'Hälsovecka', kind: 'prevent', val: 0.25, pts: 1800, lvl: 4, desc: '25 % färre krämpor.' },
  learn3: { name: 'Framtidens skola', kind: 'learn', val: 0.12, pts: 3200, lvl: 5, desc: '+12 % lärande i alla klassrum.' },
  happy2: { name: 'Kulturvecka', kind: 'happy', val: 0.06, pts: 1800, lvl: 6, desc: '+trivsel för alla elever.' },
  prevent2: { name: 'Vilostunder', kind: 'prevent', val: 0.2, pts: 2600, lvl: 6, desc: '20 % färre krämpor.' },
  cure_spacey: { name: 'Snurrstopparen', kind: 'cure', cond: 'spacey', pts: 1500, lvl: 7, desc: 'Bot mot Rymdsnurr (skolpsykologen).' },
  learn4: { name: 'Stjärnkikarlektioner', kind: 'learn', val: 0.1, pts: 3600, lvl: 7, desc: '+10 % lärande i alla klassrum.' },
  happy3: { name: 'Träningsprogram', kind: 'happy', val: 0.05, pts: 2800, lvl: 8, desc: '+trivsel för alla elever.' },
  cure_nerves: { name: 'Lugna andetag', kind: 'cure', cond: 'nerves', pts: 1800, lvl: 9, desc: 'Bot mot Tävlingsnerver (skolpsykologen).' },
};
export const RESEARCH_ORDER = ['cure_screen', 'cure_forget', 'cure1', 'learn1', 'happy1', 'cure_yawn', 'cure_giggle', 'cure_late', 'prevent1', 'learn2', 'learn3', 'happy2', 'cure_spacey', 'prevent2', 'learn4'];

// ---------- betyg ----------
export const GRADES = ['A', 'B', 'C', 'D', 'E', 'F'];
export function gradeOf(k) { return k >= 85 ? 'A' : k >= 70 ? 'B' : k >= 55 ? 'C' : k >= 40 ? 'D' : k >= 25 ? 'E' : 'F'; }
export const GRADE_COLOR = { A: '#357f3e', B: '#6cc04e', C: '#f2b03c', D: '#f07c38', E: '#dc4c44', F: '#ae343c' };

// ---------- banorna (skolorna) ----------
// size: tomtens storlek i rutor (byggnaden), out: gräs runt om. rooms: vilka rum som går att bygga.
// goals: tre stjärnor. typ: 'aTerm' = A-betyg en och samma termin, 'rep' = rykte, 'cash' = kassa, 'cured' = botade
// elever totalt, 'students' = elever i skolan samtidigt, 'research' = färdiga forskningar.
export const LEVELS = [
  {
    id: 'ekbacka', name: 'Ekbacka byskola', cash: 12000, size: [22, 14], out: 5, rep: 30,
    rooms: ['class', 'toilet', 'nurse', 'staff'], roles: ['teacher', 'nurse', 'janitor'],
    conds: ['sniffles', 'scrape', 'sugar'],
    intro: 'En liten skola på landet. Bygg ett klassrum, anställ en lärare och ge eleverna sina första A!',
    goals: [{ t: 'aTerm', n: 2 }, { t: 'rep', n: 50 }, { t: 'aTerm', n: 8 }],
  },
  {
    id: 'strandvik', name: 'Strandviks skola', cash: 14000, size: [26, 16], out: 5, rep: 30,
    rooms: ['class', 'toilet', 'nurse', 'staff', 'principal', 'counsel'], roles: ['teacher', 'nurse', 'janitor', 'principal', 'counselor'],
    conds: ['sniffles', 'scrape', 'sugar', 'prank', 'doodle', 'feud', 'lonely'],
    intro: 'Skolan vid havet har busfrön och kompisgnabb. Rektorn och kuratorn behövs!',
    goals: [{ t: 'aTerm', n: 6 }, { t: 'cured', n: 40 }, { t: 'aTerm', n: 12 }],
  },
  {
    id: 'norrberg', name: 'Norrbergs högstadium', stage: 'hog', cash: 18000, size: [30, 18], out: 5, rep: 35,
    rooms: ['class', 'toilet', 'nurse', 'staff', 'principal', 'counsel', 'psych', 'lab'], roles: ['teacher', 'nurse', 'janitor', 'principal', 'counselor', 'psychologist', 'researcher'],
    conds: ['sniffles', 'scrape', 'sugar', 'prank', 'doodle', 'feud', 'lonely', 'testjitters', 'mathpanic', 'daydream', 'screen', 'forget'],
    intro: 'Högstadiet! Skärmögon och läxglömska. Bygg labbet och forska fram botemedel.',
    goals: [{ t: 'research', n: 2 }, { t: 'aTerm', n: 25 }, { t: 'rust', n: 10 }],
    goals0: [{ t: 'research', n: 2 }, { t: 'aTerm', n: 12 }, { t: 'rep', n: 75 }],
  },
  {
    id: 'stadspark', name: 'Stadsparkens gymnasium', stage: 'gym', cash: 24000, size: [34, 20], out: 5, rep: 35,
    rooms: ['class', 'toilet', 'nurse', 'staff', 'principal', 'counsel', 'psych', 'lab', 'cafe', 'library'], roles: ['teacher', 'nurse', 'janitor', 'principal', 'counselor', 'psychologist', 'researcher'],
    conds: Object.keys(CONDITIONS).filter((k) => CONDITIONS[k].lvl <= 4),
    intro: 'Ett stort gymnasium mitt i stan. Matsal och bibliotek – och fnissattacker.',
    goals: [{ t: 'students', n: 60 }, { t: 'aTerm', n: 45 }, { t: 'cash', n: 130000 }],
    goals2: [{ t: 'students', n: 60 }, { t: 'aTerm', n: 45 }, { t: 'cash', n: 100000 }],
    goals0: [{ t: 'students', n: 60 }, { t: 'aTerm', n: 20 }, { t: 'cash', n: 60000 }],
  },
  {
    id: 'kronhojden', name: 'Kronhöjdens universitet', stage: 'uni', cash: 30000, size: [38, 22], out: 5, rep: 40,
    rooms: ['class', 'toilet', 'nurse', 'staff', 'principal', 'counsel', 'psych', 'lab', 'cafe', 'library'], roles: ['teacher', 'nurse', 'janitor', 'principal', 'counselor', 'psychologist', 'researcher'],
    conds: Object.keys(CONDITIONS).filter((k) => CONDITIONS[k].lvl <= 7),
    intro: 'Universitetet! Bygg föreläsningssalar och anställ professorer. Allt ska vara A!',
    goals: [{ t: 'aTerm', n: 34 }, { t: 'rust', n: 24 }, { t: 'research', n: 10 }],
    goals2: [{ t: 'aTerm', n: 30 }, { t: 'rust', n: 20 }, { t: 'research', n: 10 }],
    goals0: [{ t: 'aTerm', n: 30 }, { t: 'rep', n: 90 }, { t: 'research', n: 8 }],
  },
  // ---------- Kunskapsön (1.4): en ny värld med två skolor, svårare än staden ----------
  {
    id: 'fargklick', world: 'on', name: 'Konstskolan Färgklick', stage: 'gym', cash: 28000, size: [36, 22], out: 5, rep: 35, ground: 'sand',
    rooms: ['class', 'toilet', 'nurse', 'staff', 'principal', 'counsel', 'psych', 'lab', 'cafe', 'library', 'music', 'art'], roles: ['teacher', 'nurse', 'janitor', 'principal', 'counselor', 'psychologist', 'researcher'],
    conds: Object.keys(CONDITIONS).filter((k) => CONDITIONS[k].lvl <= 6),
    intro: 'Välkommen till Kunskapsön! Konstskolans elever vill måla och spela. Bygg Musiksalen och Bildsalen.',
    goals: [{ t: 'aTerm', n: 30 }, { t: 'culture', n: 200 }, { t: 'rust', n: 25 }],
    goals2: [{ t: 'aTerm', n: 22 }, { t: 'culture', n: 200 }, { t: 'rust', n: 25 }],
    goals0: [{ t: 'aTerm', n: 22 }, { t: 'culture', n: 300 }, { t: 'rep', n: 85 }],
  },
  {
    id: 'polstjarnan', world: 'on', name: 'Rymdakademin Polstjärnan', stage: 'uni', cash: 36000, size: [40, 24], out: 5, rep: 40, ground: 'sand',
    rooms: ['class', 'toilet', 'nurse', 'staff', 'principal', 'counsel', 'psych', 'lab', 'cafe', 'library', 'music', 'art', 'observatory'], roles: ['teacher', 'nurse', 'janitor', 'principal', 'counselor', 'psychologist', 'researcher'],
    conds: Object.keys(CONDITIONS).filter((k) => CONDITIONS[k].lvl <= 7),
    intro: 'Rymdakademin på öns topp. Bygg Observatoriet, forska fram Snurrstopparen och ge studenterna toppbetyg!',
    goals: [{ t: 'aTerm', n: 42 }, { t: 'research', n: 13 }, { t: 'students', n: 128 }],
    goals2: [{ t: 'aTerm', n: 36 }, { t: 'research', n: 13 }, { t: 'students', n: 115 }],
    goals0: [{ t: 'aTerm', n: 36 }, { t: 'research', n: 10 }, { t: 'students', n: 100 }],
  },
  // ---------- Idrottsön (apprapporten 17 dec, s9): gympasal, simhall, nya krämpor och en idrottsdag varje termin ----------
  {
    id: 'startskottet', world: 'idrott', name: 'Idrottsgymnasiet Startskottet', stage: 'gym', cash: 32000, size: [38, 22], out: 5, rep: 35,
    rooms: ['class', 'toilet', 'nurse', 'staff', 'principal', 'counsel', 'psych', 'lab', 'cafe', 'library', 'gymhall', 'pool'], roles: ['teacher', 'nurse', 'janitor', 'principal', 'counselor', 'psychologist', 'researcher'],
    conds: Object.keys(CONDITIONS).filter((k) => CONDITIONS[k].lvl <= 8),
    intro: 'Välkommen till Idrottsön! Eleverna vill röra på sig. Bygg Gympasalen och Simhallen – idrottsdagen kommer varje termin.',
    goals: [{ t: 'aTerm', n: 50 }, { t: 'sport', n: 1000 }, { t: 'rust', n: 36 }],
    goals2: [{ t: 'aTerm', n: 26 }, { t: 'sport', n: 1000 }, { t: 'rust', n: 30 }],
    goals0: [{ t: 'aTerm', n: 26 }, { t: 'sport', n: 400 }, { t: 'rep', n: 88 }],
  },
  {
    id: 'olympia', world: 'idrott', name: 'Olympiaakademin', stage: 'uni', cash: 40000, size: [42, 24], out: 5, rep: 40,
    rooms: ['class', 'toilet', 'nurse', 'staff', 'principal', 'counsel', 'psych', 'lab', 'cafe', 'library', 'gymhall', 'pool'], roles: ['teacher', 'nurse', 'janitor', 'principal', 'counselor', 'psychologist', 'researcher'],
    conds: Object.keys(CONDITIONS),
    intro: 'Olympiaakademin tränar framtidens mästare. Forska fram Lugna andetag och vinn guld på idrottsdagarna!',
    goals: [{ t: 'aTerm', n: 40 }, { t: 'idrottsdag', n: 8 }, { t: 'students', n: 125 }],
    goals0: [{ t: 'aTerm', n: 40 }, { t: 'idrottsdag', n: 4 }, { t: 'students', n: 110 }],
  },
];
// Balansrundan 23 dec: högre mål för andra och tredje stjärnan från Norrberg och framåt (första stjärnan, som öppnar nästa skola, är oförändrad).
// En skola som startades före ändringen behåller sina gamla mål (goals0): sparfilen har malv 2 bara när den skapats med de nya.
// malv 3 (24 dec): högre mål i skola 4–8. En skola som redan är påbörjad (malv 2) behåller goals2.
export const goalsFor = (save, i) => { const L = LEVELS[i]; return !save || save.malv >= 3 ? L.goals : save.malv === 2 ? L.goals2 || L.goals : L.goals0 || L.goals; };
// ---------- upprustning (balansrundan 23 dec): varje rum kan rustas upp fyra gånger, nivå 1–5 ----------
// Det är det spelaren sparar till när allt är byggt. De sista stegen är dyra med flit.
export const RUST_KR = [500, 2500, 12000, 50000];
export const rustPris = (niva, levelIx) => (niva >= RUST_KR.length ? null : Math.round(RUST_KR[niva] * (1 + Math.min(levelIx, 8) * 0.5) / 50) * 50);
// världarna på skolkartan. Kunskapsön öppnas med en stjärna i Kronhöjden eller köpet Kunskapsön.
export const WORLDS = [
  { id: 'stad', name: 'Skolstaden', icon: 'trophy', levels: [0, 1, 2, 3, 4] },
  { id: 'on', name: 'Kunskapsön', icon: 'island', levels: [5, 6], iap: 'kunskapson', las: 'Kunskapsön öppnas med en stjärna i Kronhöjdens universitet – eller direkt med köpet Kunskapsön.' },
  { id: 'idrott', name: 'Idrottsön', icon: 'ball', levels: [7, 8], iap: 'idrottson', isNew: true, las: 'Idrottsön öppnas med en stjärna i Rymdakademin Polstjärnan – eller direkt med köpet Idrottsön.' },
];
export const GOAL_TEXT = {
  rust: 'Rusta upp rum {0} gånger',
  aTerm: '{0} A på en termin',
  rep: 'Rykte {0}',
  cash: '{0} kr i kassan',
  cured: 'Hjälp {0} elever med krämpor',
  students: '{0} elever i skolan',
  research: 'Forska fram {0} saker',
  culture: '{0} besök i Musik- och Bildsalen',
  sport: '{0} träningspass i Gympasalen och Simhallen',
  idrottsdag: '{0} idrottsdagar med medaljer',
};
