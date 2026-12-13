# -*- coding: utf-8 -*-
"""Gatan utanfor skolan (grafiker C): skolbuss, cyklar, cykelstall, busshallplats, vagrutor och avgasmoln.
Samma palett, kontur och ljus (uppifran vanster) som ovriga C-bilder. Bilderna hamnar i assets/street/.
Kor:  python street.py   (ritar bilderna, skriver school_bus.json och assets/_preview/c_street.png).
Ror inte manifest-c.json."""
import os, sys, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pal import *

REG = []  # (namn, funktion, bredd, hojd)

# asfalt (tillagda toner, morkare an stenlaggningens W3/W4)
AS1, AS2, AS3 = '#5d5560', '#4e4752', '#413a46'
GLASS, GLASS_HI = B4, B3            # morkt glas, ljusare overkant


def street(w, h):
    def deco(fn):
        REG.append((fn.__name__, fn, w, h))
        return fn
    return deco


# ================================================================ skolbuss 96 x 40
# Fronten at HOGER. Vi ser hogersidan (dorrsidan) och en strimma av taket.
BUS_W, BUS_H = 96, 40
BUS_WINDOWS = [[x, 9, 10, 10] for x in (5, 17, 29, 41, 53)]   # glasytor (x, y, b, h)
BUS_DOOR = [65, 9, 10, 22]                                    # dorrhalet
BUS_EXHAUST = [1, 33]                                         # avgasrorets mynning
BUS_WHEELS = (16, 85)                                         # hjulens mitt (x)


def _wheel(c, cx):
    c.ell(cx - 5, 29, cx + 4, 38, OUT2)
    c.ell(cx - 3, 31, cx + 2, 36, W4)
    c.ell(cx - 2, 32, cx + 1, 35, W2)
    c.px(cx - 2, 32, W4); c.px(cx + 1, 35, W4); c.px(cx + 1, 32, W4); c.px(cx - 2, 35, W4)
    c.px(cx - 1, 33, W1)
    c.pts([(cx - 4, 31), (cx - 5, 33)], W5)                   # glans pa dacket


def _bus(door_open):
    c = C(BUS_W, BUS_H)
    # ---- kaross: tak (y 1-4), sida (y 5-31)
    c.rect(1, 2, 81, 31, Y1)
    c.rect(2, 1, 80, 3, YH); c.hl(4, 78, 1, W1)               # taket
    c.hl(1, 81, 4, Y2)                                        # takkanten
    c.px(1, 2, YH); c.px(81, 2, YH)
    c.rect(1, 27, 81, 31, Y2); c.hl(1, 81, 31, T1)            # kjolen
    c.vl(1, 5, 30, YH)                                        # ljus bakkant
    # motorhuv (klassisk nos)
    c.rect(82, 18, 93, 31, Y1); c.rect(82, 16, 92, 17, YH); c.hl(83, 91, 16, W1)
    c.rect(82, 27, 93, 31, Y2); c.hl(82, 93, 31, T1)
    c.vl(93, 18, 30, Y2)
    c.rect(92, 20, 93, 25, W5); c.pts([(92, 21), (92, 23), (92, 25)], W3)   # grill
    c.rect(91, 26, 93, 27, W1); c.px(93, 27, YH)              # stralkastare
    c.px(89, 22, O1)                                          # blinkers
    # vindruta (sedd fran sidan) och forarens sidoruta
    c.rect(77, 9, 80, 16, GLASS); c.hl(77, 80, 9, GLASS_HI)
    c.vl(81, 6, 15, B1); c.vl(82, 9, 15, B2); c.px(82, 15, B3)
    frame(c, 76, 8, 81, 17, OUT2); c.vl(81, 6, 15, B1)
    # svarta lister
    c.hl(1, 63, 21, OUT2); c.hl(76, 93, 21, OUT2)
    c.hl(1, 63, 25, OUT2); c.hl(76, 88, 25, OUT2)
    # fonster
    for x, y, w, h in BUS_WINDOWS:
        frame(c, x - 1, y - 1, x + w, y + h, OUT2)
        c.rect(x, y, x + w - 1, y + h - 1, GLASS)
        c.hl(x, x + w - 1, y, GLASS_HI)
    # varningsljus pa taket, baklykta, skylt
    c.rect(3, 5, 5, 6, R1); c.px(3, 5, O1)
    c.rect(71, 5, 73, 6, R1); c.px(71, 5, O1)
    c.rect(67, 5, 69, 6, Y2); c.px(67, 5, YH)
    c.rect(1, 22, 1, 24, R1); c.px(1, 26, O1)
    # dorr
    dx, dy, dw, dh = BUS_DOOR
    frame(c, dx - 1, dy - 1, dx + dw, dy + dh, OUT2)
    if not door_open:
        c.rect(dx, dy, dx + dw - 1, dy + dh - 1, Y2)
        c.vl(dx + 4, dy, dy + dh - 1, OUT2); c.vl(dx + 5, dy, dy + dh - 1, T1)
        for x0 in (dx + 1, dx + 6):
            c.rect(x0, dy + 1, x0 + 2, dy + 10, GLASS); c.hl(x0, x0 + 2, dy + 1, GLASS_HI)
            c.rect(x0, dy + 13, x0 + 2, dy + 18, GLASS); c.hl(x0, x0 + 2, dy + 13, GLASS_HI)
        c.px(dx + 3, dy + 12, W2); c.px(dx + 6, dy + 12, W2)   # handtag
        c.hl(dx, dx + dw - 1, dy + dh - 1, T1)
    else:
        c.rect(dx, dy, dx + dw - 1, dy + dh - 1, OUT2)
        c.rect(dx + 2, dy, dx + dw - 3, dy + 3, OUT)           # morkt upptill
        # trappsteg
        c.rect(dx + 2, dy + 13, dx + dw - 3, dy + 14, W5); c.hl(dx + 2, dx + dw - 3, dy + 13, W4)
        c.rect(dx + 2, dy + 17, dx + dw - 3, dy + 18, W4); c.hl(dx + 2, dx + dw - 3, dy + 17, W3)
        c.rect(dx + 2, dy + 20, dx + dw - 3, dy + 21, W3); c.hl(dx + 2, dx + dw - 3, dy + 20, W2)
        c.vl(dx + dw - 3, dy + 5, dy + 12, Y2)                 # ledstang
        # hopvikta dorrblad langs kanterna
        for x0 in (dx, dx + dw - 2):
            c.vl(x0, dy, dy + dh - 1, Y2); c.vl(x0 + 1, dy, dy + dh - 1, T1)
            c.vl(x0, dy + 1, dy + 10, GLASS_HI); c.vl(x0, dy + 13, dy + 18, GLASS_HI)
    # hjulhus och hjul
    for cx in BUS_WHEELS:
        c.ell(cx - 7, 26, cx + 6, 39, OUT2)
        c.rect(cx - 7, 32, cx + 6, 39, None)
        _wheel(c, cx)
    # stotfangare och avgasror
    c.rect(92, 30, 94, 31, W3); c.hl(92, 94, 30, W1)
    c.rect(0, 30, 2, 31, W4); c.hl(0, 2, 30, W2)
    c.rect(1, 33, 4, 33, W5)
    c.outline()
    c.px(1, 33, W4)
    return c


@street(BUS_W, BUS_H)
def school_bus():
    return _bus(False)


@street(BUS_W, BUS_H)
def school_bus_door_open():
    return _bus(True)


# ================================================================ barncykel 20 x 16 (at hoger)
BIKE_SADDLE = [7, 5]      # sadelns ovansida: har vilar barnets hofter


def _bike(hi, mid, dk):
    c = C(20, 16)
    for x0 in (1, 12):                                        # hjul (ytterkonturen blir dacket)
        c.ell(x0, 8, x0 + 6, 14, W3)
        c.ell(x0 + 1, 9, x0 + 5, 13, W1)
        c.px(x0 + 3, 11, W4)
        c.pts([(x0 + 2, 10), (x0 + 4, 12)], W2)
    c.line(4, 11, 9, 11, dk)                                  # kedjestag
    c.line(4, 11, 7, 7, mid)                                  # sadelstag
    c.line(9, 11, 7, 6, mid)                                  # sadelror
    c.line(8, 7, 13, 6, mid); c.px(9, 7, hi); c.px(10, 7, hi) # overror
    c.line(9, 11, 13, 7, dk)                                  # underror
    c.line(13, 4, 15, 11, W4); c.px(13, 5, mid); c.px(13, 6, mid)   # gaffel
    c.px(13, 3, W4)
    c.hl(12, 13, 2, OUT2)                                     # styre
    c.hl(5, 8, 5, OUT2); c.px(7, 6, W4)                       # sadel
    c.px(9, 11, W5); c.px(9, 12, W5); c.hl(9, 10, 13, OUT2)   # vev och pedal
    c.hl(1, 3, 7, mid); c.px(1, 8, mid)                       # bakre stankskarm
    c.outline()
    return c


@street(20, 16)
def bike_red():
    return _bike(O1, R1, R2)


@street(20, 16)
def bike_blue():
    return _bike(B1, B2, B3)


@street(20, 16)
def bike():
    return _bike(O1, R1, R2)


# ================================================================ cykelstall 40 x 22
RACK_SLOTS = (8, 20, 32)


def _rack():
    c = C(40, 22)
    c.rect(2, 13, 37, 14, W3); c.hl(2, 37, 13, W2); c.hl(2, 37, 14, W4)   # markror
    c.rect(1, 13, 2, 15, W4); c.rect(37, 13, 38, 15, W4)                  # fotter
    c.px(1, 13, W2); c.px(37, 13, W2)
    for cx in RACK_SLOTS:                                                 # byglar for framhjulet
        c.vl(cx - 2, 6, 13, W2); c.vl(cx + 2, 6, 13, W4)
        c.hl(cx - 1, cx + 1, 5, W2); c.px(cx - 2, 6, W1); c.px(cx + 1, 5, W3)
        c.px(cx - 2, 14, W3); c.px(cx + 2, 14, W5)
    c.outline()
    return c


@street(40, 22)
def bike_rack():
    return _rack()


@street(40, 22)
def bike_rack_full():
    """Tre cyklar parkerade snett i stallet (sidovy som objects/bike_rack.png), den narmaste langst fram."""
    c = _rack()
    for i, col in enumerate(((O1, R1, R2), (B1, B2, B3), (G1, G2, G3))):
        c.blit(_bike(*col), 1 + i * 9, 1 + i * 2)
    return c


# ================================================================ busshallplats 12 x 32
@street(12, 32)
def bus_stop():
    c = C(12, 32)
    c.rect(5, 12, 6, 29, W3); c.vl(5, 12, 29, W2); c.vl(6, 18, 29, W4)   # stolpe
    c.rect(3, 30, 8, 30, W5); c.hl(4, 7, 29, W4)                         # fot
    # tidtabell
    c.rect(3, 16, 8, 22, W1); c.hl(3, 8, 22, W2)
    c.hl(4, 7, 17, B3); c.hl(4, 6, 19, W4); c.hl(4, 7, 20, W4)
    # skylt: bla med vit buss
    c.rect(1, 1, 10, 11, B3); c.hl(1, 10, 1, B2); c.vl(1, 1, 11, B2); c.hl(1, 10, 11, B4); c.vl(10, 2, 11, B4)
    c.rect(2, 3, 9, 7, W1); c.px(2, 3, B3)                               # bussen fran sidan, at hoger
    c.rect(3, 4, 4, 5, B3); c.rect(6, 4, 7, 5, B3); c.px(9, 4, B3); c.px(9, 5, B1)
    c.hl(3, 4, 8, W1); c.hl(7, 8, 8, W1)                                 # hjul
    c.px(3, 8, B4); c.px(8, 8, B4)
    c.outline()
    return c


# ================================================================ vagrutor 16 x 16
def _asphalt(seed):
    c = C(16, 16)
    c.rect(0, 0, 15, 15, AS2)
    rnd = random.Random(seed)
    for _ in range(14):
        c.px(rnd.randint(0, 15), rnd.randint(0, 15), AS1)
    for _ in range(12):
        c.px(rnd.randint(0, 15), rnd.randint(0, 15), AS3)
    return c


@street(16, 16)
def road():
    return _asphalt(3)


@street(16, 16)
def road_line():
    c = _asphalt(5)
    c.rect(3, 7, 12, 8, W1); c.hl(3, 12, 8, W2)
    return c


@street(16, 16)
def curb():
    """Ovre halvan trottoar, nedre halvan asfalt, kantsten emellan."""
    c = _asphalt(8)
    c.rect(0, 0, 15, 5, W3)
    c.hl(0, 15, 0, W2)
    for x in (0, 8):
        c.vl(x, 0, 5, '#b7b0a3')
    c.pts([(3, 2), (11, 3), (5, 4), (13, 1)], W2)
    c.pts([(6, 2), (14, 4)], '#b7b0a3')
    c.hl(0, 15, 5, W4)
    c.rect(0, 6, 15, 7, W1); c.hl(0, 15, 7, W2)             # kantsten
    c.px(5, 6, W2); c.px(5, 7, W3); c.px(13, 6, W2); c.px(13, 7, W3)
    c.hl(0, 15, 8, W4); c.hl(0, 15, 9, AS3)                 # kantstenens sida och skugga
    return c


@street(16, 16)
def crosswalk():
    c = _asphalt(11)
    for y in (2, 10):
        c.rect(1, y, 14, y + 3, W1); c.hl(1, 14, y + 3, W2)
    return c


# ================================================================ avgasmoln 18 x 6 (3 rutor)
@street(18, 6)
def puff():
    c = C(18, 6)
    c.art(0, 0, [
        "..........W.....w.",
        ".GG.....WWWW..W...",
        "GGGg...WWWgW....W.",
        "GGgg...WWggW.W....",
        ".gg.....Wgg....W..",
        "..........g..W....",
    ], {'G': W4, 'g': W3, 'W': W2, 'w': W1})
    return c


def frame(c, x0, y0, x1, y1, col):
    c.hl(x0, x1, y0, col); c.hl(x0, x1, y1, col)
    c.vl(x0, y0, y1, col); c.vl(x1, y0, y1, col)


# ================================================================ bygg + forhandsvisning
def build():
    out = {}
    for name, fn, w, h in REG:
        cv = fn()
        assert (cv.w, cv.h) == (w, h), name
        cv.save('street/%s.png' % name)
        out[name] = {'file': 'street/%s.png' % name, 'w': w, 'h': h}
    with open(os.path.join(ASSETS, 'street', 'school_bus.json'), 'w', encoding='utf-8') as f:
        json.dump({'windows': BUS_WINDOWS, 'door': BUS_DOOR, 'exhaust': BUS_EXHAUST}, f)
        f.write('\n')
    return out


def preview(man):
    from PIL import Image, ImageDraw, ImageFont
    K = 4

    def load(rel):
        return Image.open(os.path.join(ASSETS, rel.replace('/', os.sep))).convert('RGBA')

    def tiled(rel, w, h):
        t = load(rel)
        im = Image.new('RGBA', (w, h))
        for y in range(0, h, 16):
            for x in range(0, w, 16):
                im.alpha_composite(t, (x, y))
        return im

    S = {n: load(m['file']) for n, m in man.items()}
    kid = load('chars/student_01.png').crop((0, 48, 16, 72))       # sidovy, at hoger
    kid2 = load('chars/student_03.png').crop((0, 0, 16, 24))
    W = 304
    parts, labels = [], []
    # 1-2: alla bilder over gras och over vag
    order = ['school_bus', 'school_bus_door_open', 'bike_red', 'bike_blue', 'bike_rack', 'bike_rack_full', 'bus_stop']
    for bi, bgrel in enumerate(('floors/grass_a.png', 'street/road.png')):
        bg = tiled(bgrel, W, 112)
        x, y = 6, 52
        for n in order[:2]:
            bg.alpha_composite(S[n], (x, y - S[n].height))
            if bi == 0:
                labels.append((x * K, len(parts) * 112 * K + 2, '%s %dx%d' % (n, S[n].width, S[n].height)))
            x += S[n].width + 8
        bg.alpha_composite(kid, (x, y - 24))
        x, y = 6, 106
        for n in order[2:]:
            bg.alpha_composite(S[n], (x, y - S[n].height))
            if bi == 0:
                labels.append((x * K, (56 + 2) * K, '%s %dx%d' % (n, S[n].width, S[n].height)))
            x += S[n].width + 6
        bg.alpha_composite(kid, (x, y - 24)); x += 20
        # barn pa cykel: hofterna (cellens x 8, y 20) pa sadeln
        bg.alpha_composite(S['bike_blue'], (x, y - 16))
        bg.alpha_composite(kid, (x + BIKE_SADDLE[0] - 8, y - 16 + BIKE_SADDLE[1] - 21)); x += 26
        for i in range(3):
            bg.alpha_composite(S['puff'].crop((i * 6, 0, i * 6 + 6, 6)), (x + i * 8, y - 10))
        x += 26
        for n in ('road', 'road_line', 'curb', 'crosswalk'):
            bg.alpha_composite(S[n], (x, y - 16)); x += 18
        parts.append(bg)
    # 3: scen
    sc = tiled('floors/grass_a.png', W, 128)
    for x in range(0, W, 16):
        sc.alpha_composite(load('floors/paving_a.png'), (x, 48))
        sc.alpha_composite(S['curb'], (x, 64))
        sc.alpha_composite(S['road'], (x, 80))
        sc.alpha_composite(S['road_line'], (x, 96))
        sc.alpha_composite(S['road'], (x, 112))
    for x in (208, 224):
        for y, n in ((80, 'crosswalk'), (96, 'crosswalk'), (112, 'crosswalk')):
            sc.alpha_composite(S[n], (x, y))
    sc.alpha_composite(S['bike_rack_full'], (20, 60 - 22))
    sc.alpha_composite(S['bike_rack'], (66, 60 - 22))
    sc.alpha_composite(kid2, (112, 34))
    sc.alpha_composite(S['bus_stop'], (186, 64 - 32))
    sc.alpha_composite(kid, (166, 38))
    bus = S['school_bus_door_open'].copy()
    # barnhuvuden bakom rutorna (sa som spelet gor)
    for i, (wx, wy, ww, wh) in enumerate(BUS_WINDOWS):
        if i in (1, 3, 4):
            src = load('chars/student_%02d.png' % (i + 2)).crop((0, 48, 16, 72))
            head = src.crop((2, 5, 14, 15))
            win = Image.new('RGBA', (ww, wh), (0, 0, 0, 0))
            win.alpha_composite(head, (-1, 1))
            bus.alpha_composite(win, (wx, wy))
    sc.alpha_composite(bus, (84, 98 - 40))
    for i in range(3):
        sc.alpha_composite(S['puff'].crop((i * 6, 0, i * 6 + 6, 6)), (84 - 7 - i * 8, 98 - 40 + 30 - i * 2))
    sc.alpha_composite(S['bike_red'], (20, 124 - 16))
    sc.alpha_composite(kid, (20 + BIKE_SADDLE[0] - 8, 124 - 16 + BIKE_SADDLE[1] - 21))
    parts.append(sc)
    H = sum(p.height for p in parts)
    sheet = Image.new('RGBA', (W * K, H * K))
    y = 0
    for p in parts:
        sheet.alpha_composite(p.resize((p.width * K, p.height * K), Image.NEAREST), (0, y * K))
        y += p.height
    d = ImageDraw.Draw(sheet)
    try:
        f = ImageFont.truetype('arial.ttf', 11)
    except Exception:
        f = ImageFont.load_default()
    for x, y, t in labels:
        d.text((x, y), t, fill=(43, 29, 46, 255), font=f)
    os.makedirs(PREV, exist_ok=True)
    sheet.save(os.path.join(PREV, 'c_street.png'))


if __name__ == '__main__':
    m = build()
    preview(m)
    print('klart: %d gatubilder' % len(m))
