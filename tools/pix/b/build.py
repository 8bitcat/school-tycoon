# -*- coding: utf-8 -*-
"""Bygger allt for grafiker B: figurer, ikoner, menyer, logga, appikon + manifest-b.json + forhandsvisningar.

Kor:  python tools/pix/b/build.py
"""
import json
import glob
from common import *
import chars
import icons
import ui

NOTES = [
    "Figurark 64x72: 4 kolumner (0 sta, 1 ga steg 1, 2 ga steg 2, 3 sitter/arbetar) x 3 rader (0 framifran, 1 bakifran, 2 fran hoger; spegelvand for vanster). Rutan 16x24, fotterna pa nedersta raden.",
    "Gacykel: spela rutorna 1,0,2,0 (ca 140-180 ms per ruta). I rutorna 1 och 2 ar overkroppen 1 px lagre an i ruta 0, sa huvudet guppar. Bara 1,2 fungerar ocksa (benen vaxlar) men da utan gupp.",
    "Elever ar 3 px kortare an vuxna. Ruta 3: elever, rektor, skolpsykolog och kurator sitter (overkroppen 2 px lagre, armarna framat); larare pekar/skriver, skoterskan haller skrivplatta, forskaren haller en kolv, vaktmastaren sopar, matsalspersonalen bar en gryta.",
    "Kramp-ikoner 12x12 (c_*), ovriga ikoner 16x16. c_mathpanic ar ritad utan kontur (2+2 = virvel).",
    "AVVIKELSE: room_nurse och skoterskans marken ar ett vitt kors pa turkos, inte rott kors pa vitt (roda korset ar ett skyddat emblem och brukar stoppas i App Review).",
    "AVVIKELSE: knapparna (btn_*) ar ritade som pennor: suddgummi + hylsa i vanstra hornet, traspets i hogra. 9-slice 8 px, textytan ar mittdelen. Nedtryckt lage ar 2 px lagre: flytta texten 2 px ner (textOffsetY ar forslag pa textens forskjutning fran rutans mitt).",
    "panel_paper: linjer och marginal ar lagda sa att de tal att tojas (en linje upptill, en nedtill, hal i vanstra hornen). EXTRA: ui/paper_lines.png ar en 8x8-ruta som kan laggas i rader inuti panelen for riktigt linjerat papper.",
    "tab_on ar oppen nedtill (ingen kontur) och ska overlappa panelens overkant med 1 px; tab ar 3 px lagre och har stangd underkant.",
    "bubble: spetsen ligger i mittremsan och blir bredare om bubblan tojs i sidled. EXTRA: ui/bubble_body.png (16x12, slice 5, utan spets) + ui/bubble_tail.png (6x4, laggs centrerad sa att dess oversta rad tacker kroppens nedersta konturrad) for bubblor som ska vara breda.",
    "bar_bg/bar_fill: 16x6, tojs i sidled (slice 2). bar_fill har 1 px genomskinlig ram sa att den kan ritas i samma rektangel som bar_bg (eller beskaras till ratt bredd).",
    "logo ar 160x48 med genomskinlig bakgrund. Andra O:et i SCHOOL ar ett glatt apple.",
    "appicon ar 1024x1024 RGB utan alfakanal (ritad i 64x64, forstorad x16 nearest). EXTRA: ui/appicon_64.png ar originalet i 64x64.",
    "Extra toner utover grundpaletten: #42251a (skugga morkaste huden), #7a2430, #5e3d78, #1f3260 (djupare skuggor), #fff3b0/#ffe98f/#fffbe0 (ljusgult), #f4907c (ljusrott), #f0c890 (ljust tra), #7cbcea (himmel i appikonen), #3d5e4a (kritdamm), #d9734f/#ee8a6a/#b8432f (kinder).",
]


def main():
    man = {
        'tile': 16,
        'chars': chars.build(),
        'icons': icons.build(),
        'ui': ui.build(),
        'meta_b': {
            'charFrame': {'w': 16, 'h': 24, 'cols': ['stand', 'walk1', 'walk2', 'work'],
                          'rows': ['south', 'north', 'east'], 'walkCycle': [1, 0, 2, 0]},
            'conditionIconSize': 12,
            'uiIconSize': 16,
            'notes': NOTES,
        },
    }
    chars.preview()
    icons.preview()
    ui.preview()
    with open(os.path.join(ASSETS, 'manifest-b.json'), 'w', encoding='utf-8') as f:
        json.dump(man, f, indent=2, ensure_ascii=False)

    # kontroll: storlekar och alfa (bara 0 eller 255)
    bad = []
    n = 0
    for sub, size in (('chars', (64, 72)), ('icons', None), ('ui', None)):
        for p in sorted(glob.glob(os.path.join(ASSETS, sub, '*.png'))):
            im = Image.open(p)
            n += 1
            name = os.path.basename(p)
            if sub == 'chars' and im.size != size:
                bad.append((name, 'storlek', im.size))
            if sub == 'icons':
                want = (12, 12) if name.startswith('c_') else (16, 16)
                if im.size != want:
                    bad.append((name, 'storlek', im.size))
            if name == 'appicon.png':
                if im.mode != 'RGB' or im.size != (1024, 1024):
                    bad.append((name, im.mode, im.size))
                continue
            if im.mode == 'RGBA' and not check_alpha(im):
                bad.append((name, 'halvgenomskinlig alfa'))
    # alla manifestfiler finns
    def files(v):
        if isinstance(v, str):
            yield v
        elif isinstance(v, dict):
            if 'file' in v:
                yield v['file']
            else:
                for x in v.values():
                    yield from files(x)
    for grp in ('chars', 'icons', 'ui'):
        for fpath in files(man[grp]):
            if not os.path.exists(os.path.join(ASSETS, fpath.replace('/', os.sep))):
                bad.append((fpath, 'saknas'))
    print('filer:', n, '| figurer', len(man['chars']), '| ikoner', len(man['icons']), '| ui', len(man['ui']))
    print('FEL:' if bad else 'kontroll OK', bad if bad else '')


if __name__ == '__main__':
    main()
