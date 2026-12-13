# -*- coding: utf-8 -*-
"""Vridna mobler (grafiker C): sidovy och bakvy till de osymmetriska foremalen i assets/objects/.
  <namn>_side = framsidan at HOGER (oster). Vi ser vanstra gaveln och en strimma av framsidan langst
                till hoger. Spelet spegelvander bilden for "framsidan at vanster".
  <namn>_back = framsidan at NORR (bort fran oss). Vi ser en slat baksida.
Samma matt, ljus (uppifran vanster) och kontur som framsidorna i tools/pix/a/objects.py.
Bildens nederkant = fotavtryckets sodra kant, centrerat i sidled."""
from pal import *

REG = []  # (namn, funktion, bredd, hojd, fw, fh)
GL = '#c6e8f8'  # glasets ljusa kant (samma som A)
CH2 = '#24382d'


def rot(w, h, fw=1, fh=1):
    def deco(fn):
        REG.append((fn.__name__, fn, w, h, fw, fh))
        return fn
    return deco


def frame(c, x0, y0, x1, y1, col):
    c.hl(x0, x1, y0, col); c.hl(x0, x1, y1, col)
    c.vl(x0, y0, y1, col); c.vl(x1, y0, y1, col)


# ================================================================ skap 16 x 28
def _locker_side(hi, mid, dk):
    c = C(16, 28)
    c.rect(1, 1, 14, 2, hi)
    c.rect(1, 3, 14, 25, mid); c.hl(1, 14, 3, dk)
    c.vl(1, 4, 23, hi)
    # gaveln: slat plat med en fals och nitar
    c.hl(2, 9, 14, dk); c.hl(2, 9, 15, hi)
    c.pts([(3, 6), (8, 6), (3, 22), (8, 22)], dk)
    # strimma av framsidan (i skugga): galler, etikett, handtag
    c.rect(10, 4, 14, 25, dk)
    c.vl(11, 4, 23, mid)
    for y in (6, 8, 10):
        c.hl(12, 13, y, mid)
    c.px(12, 13, W1)
    c.px(13, 15, W2); c.px(13, 16, W4)
    c.rect(1, 24, 14, 25, dk)
    c.rect(1, 26, 2, 26, W5); c.rect(13, 26, 14, 26, W5)
    c.outline()
    return c


def _locker_back(hi, mid, dk):
    c = C(16, 28)
    c.rect(1, 1, 14, 2, hi)
    c.rect(1, 3, 14, 25, mid); c.hl(1, 14, 3, dk)
    c.vl(1, 4, 23, hi); c.vl(14, 4, 25, dk)
    # slat plat: skruvar i hornen och ett ventilgaller nertill
    c.pts([(3, 5), (12, 5), (3, 22), (12, 22)], W4)
    for y in (17, 19, 21):
        c.hl(5, 10, y, dk)
    c.rect(1, 24, 14, 25, dk)
    c.rect(1, 26, 2, 26, W5); c.rect(13, 26, 14, 26, W5)
    c.outline()
    return c


@rot(16, 28)
def locker_red_side():
    return _locker_side(O1, R1, R2)


@rot(16, 28)
def locker_red_back():
    return _locker_back(O1, R1, R2)


@rot(16, 28)
def locker_blue_side():
    return _locker_side(B1, B2, B3)


@rot(16, 28)
def locker_blue_back():
    return _locker_back(B1, B2, B3)


@rot(16, 28)
def locker_green_side():
    return _locker_side(G1, G2, G3)


@rot(16, 28)
def locker_green_back():
    return _locker_back(G1, G2, G3)


# ================================================================ varuautomat 16 x 30
@rot(16, 30)
def vending_side():
    c = C(16, 30)
    c.rect(1, 1, 14, 2, B2); c.hl(1, 14, 1, B1)
    c.rect(1, 3, 14, 27, B3); c.vl(1, 3, 27, B2); c.hl(1, 14, 3, B4)
    # gaveln: reklamskylt med lask, gul rand och ventilspringor
    c.rect(3, 6, 8, 17, B2); c.hl(3, 8, 6, B1); c.hl(3, 8, 17, B4)
    c.rect(5, 9, 7, 14, R1); c.hl(5, 7, 8, W2); c.vl(5, 9, 13, O1); c.hl(5, 7, 11, W1); c.hl(5, 7, 14, R2)
    c.pts([(4, 8), (7, 16)], W1)
    c.rect(2, 21, 9, 22, Y1); c.hl(2, 9, 22, Y2)
    c.hl(3, 8, 24, B4); c.hl(3, 8, 26, B4)
    # strimma av framsidan: glas med varor, gul rand, lucka
    c.rect(10, 4, 14, 27, B4)
    c.rect(11, 5, 13, 20, OUT2)
    cols = [(R1, Y1), (O1, PK), (TQ1, Y1), (PU1, G1)]
    for j, (a, b) in enumerate(cols):
        y = 6 + j * 4
        c.vl(11, y, y + 1, a); c.vl(13, y, y + 1, b); c.px(11, y, W1)
        c.hl(11, 13, y + 2, W4)
    c.rect(11, 21, 13, 22, Y2)
    c.rect(11, 24, 13, 26, OUT2); c.hl(11, 13, 24, W4)
    c.rect(2, 28, 3, 28, W5); c.rect(12, 28, 13, 28, W5)
    c.outline()
    return c


@rot(16, 30)
def vending_back():
    c = C(16, 30)
    c.rect(1, 1, 14, 2, B2); c.hl(1, 14, 1, B1)
    c.rect(1, 3, 14, 27, B3); c.vl(1, 3, 27, B2); c.vl(14, 3, 27, B4); c.hl(1, 14, 3, B4)
    # ovre ventilgaller
    c.rect(3, 6, 12, 12, B4)
    for y in (7, 9, 11):
        c.hl(4, 11, y, B2)
    # typskylt och varningsmarke
    c.rect(3, 15, 8, 17, W2); c.hl(4, 7, 16, W4); c.px(3, 15, W1)
    c.rect(10, 15, 12, 17, Y1); c.px(11, 16, OUT); c.hl(10, 12, 17, Y2)
    # kompressorgaller
    c.rect(3, 20, 12, 25, OUT2)
    for y in (21, 23, 25):
        c.hl(4, 11, y, W5)
    c.pts([(2, 4), (13, 4), (2, 26), (13, 26)], W4)
    c.rect(2, 28, 3, 28, W5); c.rect(12, 28, 13, 28, W5)
    c.outline()
    return c


# ================================================================ vattenfontan 16 x 20
@rot(16, 20)
def water_fountain_side():
    c = C(16, 20)
    # pelaren star langst bak (vanster), skalen skjuter ut at hoger
    c.rect(3, 9, 9, 17, W3); c.vl(3, 9, 17, W2)
    c.rect(8, 9, 9, 17, W4)                                # framsidan i skugga
    c.px(9, 11, B2); c.px(9, 12, B3)                       # knappen
    c.pts([(5, 11), (5, 15)], W4)                          # skruvar i gaveln
    c.pts([(10, 9), (11, 9), (12, 9), (10, 10), (11, 10), (10, 11)], W4)   # konsol under skalen
    c.px(12, 9, W5); c.px(11, 10, W5); c.px(10, 11, W5)
    c.rect(4, 18, 9, 18, W5)
    c.rect(2, 6, 13, 8, W2); c.hl(2, 13, 6, W1); c.hl(2, 13, 8, W4)
    c.rect(6, 6, 12, 7, B1); c.hl(6, 12, 6, W4); c.px(11, 7, B2)
    c.rect(3, 4, 4, 5, W4); c.px(3, 4, W2)                 # kranen langst bak
    c.outline()
    c.pts([(5, 3), (6, 2), (7, 2), (8, 2), (9, 3), (10, 4), (10, 5)], B1); c.px(6, 2, W1)
    return c


@rot(16, 20)
def water_fountain_back():
    c = C(16, 20)
    c.rect(3, 9, 12, 17, W3); c.vl(3, 9, 17, W2); c.vl(12, 9, 17, W4)
    # vattenror och klammer pa baksidan
    c.rect(7, 9, 8, 17, W4); c.vl(8, 9, 17, W5)
    c.hl(6, 9, 12, W2); c.hl(6, 9, 13, W5)
    c.pts([(4, 10), (11, 10), (4, 16), (11, 16)], W5)
    c.rect(4, 18, 11, 18, W5)
    c.rect(2, 6, 13, 8, W2); c.hl(2, 13, 6, W1); c.hl(2, 13, 8, W4)
    c.rect(4, 6, 11, 6, B1); c.hl(4, 11, 6, W4)            # bara skalens bakkant syns
    c.hl(4, 11, 7, W3)
    c.rect(10, 4, 11, 5, W4); c.px(10, 4, W2)
    c.outline()
    c.pts([(9, 3), (8, 2), (7, 2), (6, 3), (6, 4)], B1); c.px(8, 2, W1)
    return c


# ================================================================ hog bokhylla 16 x 30
@rot(16, 30)
def bookshelf_tall_side():
    c = C(16, 30)
    c.rect(1, 1, 14, 2, T2); c.hl(1, 14, 1, T1)
    c.rect(1, 3, 14, 28, T3); c.vl(1, 3, 28, T2)
    # gaveln: en hel traskiva med adring
    c.vl(4, 5, 12, T2); c.vl(7, 9, 20, T2); c.vl(5, 17, 26, T2); c.vl(8, 23, 27, T2)
    c.vl(6, 5, 7, T4); c.vl(3, 14, 16, T4); c.vl(9, 12, 14, T4)
    # strimma av framsidan: hyllplan och bokryggar
    c.rect(10, 3, 14, 28, T4)
    rows = [(R1, B2, Y1), (G2, PU1, O1), (B3, PK, TQ2), (Y1, R2, G3)]
    for y0, (a, b, d) in zip((4, 10, 16, 22), rows):
        c.vl(11, y0 + 1, y0 + 4, a); c.vl(12, y0 + 2, y0 + 4, b); c.vl(13, y0 + 1, y0 + 4, d)
        c.px(11, y0 + 2, W1)
        c.hl(11, 13, y0 + 5, T2)
    c.hl(1, 14, 28, T4)
    c.outline()
    return c


@rot(16, 30)
def bookshelf_tall_back():
    c = C(16, 30)
    c.rect(1, 1, 14, 2, T2); c.hl(1, 14, 1, T1)
    c.rect(1, 3, 14, 28, T3); c.vl(1, 3, 28, T2); c.vl(14, 3, 28, T4)
    # ryggskiva i ljusare board, tre braden med skarvar, en tvarslaa och spik
    c.rect(2, 4, 13, 27, T2)
    c.vl(5, 4, 27, T3); c.vl(10, 4, 27, T3)
    c.vl(2, 4, 27, T1); c.vl(6, 4, 27, T1); c.vl(11, 4, 27, T1)
    c.rect(2, 15, 13, 16, T3); c.hl(2, 13, 15, T1); c.hl(2, 13, 17, T4)
    c.pts([(3, 5), (8, 5), (12, 5), (3, 26), (8, 26), (12, 26), (3, 16), (12, 16)], T4)
    c.hl(1, 14, 28, T4)
    c.outline()
    return c


# ================================================================ prisskap 16 x 28
@rot(16, 28)
def trophy_case_side():
    c = C(16, 28)
    c.rect(1, 1, 14, 2, T2); c.hl(1, 14, 1, T1)
    c.rect(1, 3, 14, 26, T3); c.vl(1, 3, 26, T2)
    # gaveln i massivt tra: en spegel upptill och en nertill
    frame(c, 3, 5, 8, 18, T4); c.rect(4, 6, 7, 17, T2); c.vl(4, 6, 17, T1); c.hl(4, 7, 17, T3)
    frame(c, 3, 20, 8, 25, T4)
    # strimma av framsidan: glasdorr i skugga och underskapets knopp
    c.rect(10, 3, 14, 26, T4)
    c.rect(11, 4, 13, 18, B2); c.hl(11, 13, 4, B3); c.vl(11, 5, 18, B1)
    c.hl(11, 13, 9, T2); c.hl(11, 13, 14, T2)
    c.pts([(12, 7), (12, 8), (12, 12), (12, 17)], Y2)
    c.rect(11, 20, 13, 25, T3); c.px(12, 22, Y1)
    c.outline()
    return c


@rot(16, 28)
def trophy_case_back():
    c = C(16, 28)
    c.rect(1, 1, 14, 2, T2); c.hl(1, 14, 1, T1)
    c.rect(1, 3, 14, 26, T3); c.vl(1, 3, 26, T2); c.vl(14, 3, 26, T4)
    # ovre ryggskiva (bakom glaset) och nedre (underskapet)
    c.rect(3, 5, 12, 17, T2); c.hl(3, 12, 5, T4); c.vl(3, 6, 17, T1)
    c.rect(3, 20, 12, 24, T2); c.hl(3, 12, 20, T4); c.vl(3, 21, 24, T1)
    c.rect(6, 8, 9, 10, Y2); c.hl(6, 9, 8, Y1); c.hl(7, 8, 9, T4)        # massingsskylt
    c.pts([(4, 6), (11, 6), (4, 16), (11, 16)], T4)                      # spik
    c.pts([(5, 22), (7, 22), (9, 22), (11, 22)], T4)                     # ventilhal
    c.outline()
    return c


# ================================================================ bank
@rot(16, 38, 1, 2)
def bench_side():
    """Banken i nord-sydlig riktning (1 x 2 rutor), de som sitter tittar at HOGER.
    Sitsens ovansida: x 5-13, y 8-32. Ryggstodet ar en list langs vastra kanten (x 2-4), 6 px hogre upp.
    Bilden ar 38 hog: de oversta 6 raderna sticker upp over fotavtryckets norra kant."""
    c = C(16, 38)
    # ben (bara sodra andens syns)
    c.rect(3, 33, 3, 36, W5); c.rect(6, 34, 6, 36, W5); c.rect(12, 34, 12, 36, W5)
    # sitsen: tre braden pa langden
    for x, col in zip(range(5, 14), (T3, FL1, T1, T1, T2, T1, T1, T2, T1)):
        c.vl(x, 8, 32, col)
    c.hl(6, 13, 8, FL1)
    c.vl(13, 9, 32, T2)
    c.hl(5, 13, 33, T3)                                     # sodra kanten
    c.pts([(9, 12), (9, 28), (12, 12), (12, 28)], W5)       # bultar
    # ryggstodets stod (metall) i bada andar
    c.rect(4, 4, 4, 9, W5); c.rect(4, 27, 4, 32, W5)
    # ryggstodet: overkant och den sodra andytan
    c.vl(2, 2, 26, FL1); c.vl(3, 2, 26, T1); c.vl(4, 2, 26, T2)
    c.pts([(3, 6), (3, 22)], W5)
    c.rect(2, 27, 3, 29, T2); c.vl(3, 27, 29, T3)           # ovre plankans ande
    c.rect(2, 30, 3, 30, T4)                                # springan
    c.rect(2, 31, 3, 32, T2); c.vl(3, 31, 32, T3)           # nedre plankans ande
    c.outline()
    return c


@rot(32, 16, 2, 1)
def bench_back():
    """Banken bakifran: ryggstodet narmast oss, de som sitter tittar at norr. Sitsen ar dold bakom
    ryggstodet; bara dess bakkant (y 8-9) och andarna sticker fram."""
    c = C(32, 16)
    # sitsens bakkant
    c.hl(1, 30, 8, T2); c.hl(1, 30, 9, T3)
    # ryggstodets baksida: tva plankor med springa
    c.rect(2, 1, 29, 7, T1); c.hl(2, 29, 1, FL1)
    c.hl(2, 29, 4, T4); c.hl(2, 29, 3, T2); c.hl(2, 29, 7, T2)
    # metallstod som gar fran plankorna ner till marken (syns bara bakifran)
    for x in (4, 26):
        c.rect(x, 2, x + 1, 14, W5); c.vl(x, 2, 13, W4)
        c.px(x, 2, W3); c.px(x, 6, W3)
        c.hl(x - 1, x + 2, 14, W5)
    c.outline()
    return c


# ================================================================ oppna skap 16 x 28
def _locker_inside(c, x0, x1):
    """Morkt innanmate mellan x0 och x1: hyllplan med bocker, en krok och en vaska pa botten."""
    c.rect(x0, 4, x1, 23, OUT2); c.hl(x0, x1, 4, OUT)
    c.hl(x0, x1, 10, W4)                                       # hyllplan
    for x, (col, top) in zip(range(x0, x1 + 1), ((Y1, 7), (R1, 6), (TQ2, 7), (W2, 8))):
        c.vl(x, top, 9, col)
    c.px(min(x0 + 1, x1), 7, W1)
    c.px(x1, 12, W4)                                           # krok
    c.rect(x0, 19, x1, 23, PU2); c.hl(x0, x1, 19, PU1)         # vaska
    if x1 - x0 >= 3:
        c.hl(x0 + 1, x1 - 1, 18, PU2); c.hl(x0 + 1, x1 - 1, 21, PU1); c.px(x0 + 1, 22, Y1)
    else:
        c.px(x0, 18, PU2); c.px(x1, 21, Y1)


def _locker_open(hi, mid, dk):
    """Framifran: vanstra skapet stangt, hogra oppet. Dorren ar uppslagen mot oss och syns som en smal
    panel (x 12-14) som hanger 2 px lagre an dorrhalet. Allt ryms inom x 1-14."""
    c = C(16, 28)
    c.rect(1, 1, 14, 2, hi)
    c.rect(1, 3, 14, 25, mid); c.hl(1, 14, 3, dk)
    c.vl(1, 4, 23, hi); c.vl(7, 4, 25, dk)
    for y in (6, 8, 10):
        c.hl(3, 5, y, dk)
    c.rect(3, 13, 4, 13, W1)
    c.px(6, 15, W2); c.px(6, 16, W4)
    c.rect(1, 24, 14, 25, dk)
    c.rect(1, 26, 2, 26, W5); c.rect(13, 26, 14, 26, W5)
    _locker_inside(c, 8, 11)
    # dorrens insida: ljus kant mot ljuset, mork ytterkant, en lapp och ett klistermarke
    c.rect(12, 5, 14, 25, mid); c.vl(12, 5, 25, hi); c.vl(14, 5, 25, dk)
    c.px(13, 5, hi)
    c.px(13, 9, W1); c.px(13, 10, W2); c.px(13, 13, Y1)
    c.outline()
    return c


def _locker_side_open(hi, mid, dk):
    """Sidovy (framsidan at hoger): dorrhalet ar morkt (x 10-11) och dorren star uppslagen narmast oss
    langs hogerkanten (x 12-14), 1-2 px lagre an halet. Allt ryms inom x 1-14."""
    c = C(16, 28)
    c.rect(1, 1, 14, 2, hi)
    c.rect(1, 3, 14, 25, mid); c.hl(1, 14, 3, dk)
    c.vl(1, 4, 23, hi)
    c.hl(2, 9, 14, dk); c.hl(2, 9, 15, hi)
    c.pts([(3, 6), (8, 6), (3, 22), (8, 22)], dk)
    c.rect(1, 24, 14, 25, dk)
    c.rect(1, 26, 2, 26, W5); c.rect(13, 26, 14, 26, W5)
    _locker_inside(c, 10, 11)
    # dorrens utsida, sedd snett: galler, etikett och handtag
    c.rect(12, 5, 14, 25, mid); c.vl(12, 5, 25, hi); c.vl(14, 5, 25, dk)
    c.px(13, 5, hi)
    for y in (7, 9, 11):
        c.px(13, y, dk)
    c.px(13, 14, W1)
    c.px(13, 17, W2); c.px(13, 18, W4)
    c.outline()
    return c


@rot(16, 28)
def locker_red_open():
    return _locker_open(O1, R1, R2)


@rot(16, 28)
def locker_blue_open():
    return _locker_open(B1, B2, B3)


@rot(16, 28)
def locker_green_open():
    return _locker_open(G1, G2, G3)


@rot(16, 28)
def locker_red_side_open():
    return _locker_side_open(O1, R1, R2)


@rot(16, 28)
def locker_blue_side_open():
    return _locker_side_open(B1, B2, B3)


@rot(16, 28)
def locker_green_side_open():
    return _locker_side_open(G1, G2, G3)


def build():
    man = {}
    for name, fn, w, h, fw, fh in REG:
        cv = fn()
        assert (cv.w, cv.h) == (w, h), name
        cv.save('objects_rot/%s.png' % name)
        man[name] = {'file': 'objects_rot/%s.png' % name, 'w': w, 'h': h, 'fw': fw, 'fh': fh}
    return man


if __name__ == '__main__':
    # Fristaende korning: rita och lagg in gruppen "objects" i manifest-c.json utan att rora ovriga grupper.
    import json
    path = os.path.join(ASSETS, 'manifest-c.json')
    with open(path, encoding='utf-8') as f:
        m = json.load(f)
    m['objects'] = build()
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(m, f, indent=2, ensure_ascii=False)
        f.write('\n')
    print('klart: %d vridna foremal' % len(m['objects']))
