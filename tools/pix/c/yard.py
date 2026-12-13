# -*- coding: utf-8 -*-
"""Skolgardens lekredskap i 3/4-vy (grafiker C). Ljus uppifran vanster.
Bildens nederkant = marken langst fram (soder) i fotavtrycket."""
import random
from pal import *

REG = []  # (namn, funktion, bredd, hojd)


def yard(w, h):
    def deco(fn):
        REG.append((fn.__name__, fn, w, h))
        return fn
    return deco


# ---------------------------------------------------------------- fotbollsmal 14 x 36
@yard(14, 36)
def goal():
    """Mal for planens vastra kortsida, oppningen at hoger. Stolparna (x 11-12) star 22 px isar i
    nord-syd och ar 11 px hoga; natet lutar bakat till marken vid x = 1."""
    c = C(14, 36)
    PX, TOPN, BASEN, TOPS, BASES = 11, 1, 12, 23, 34

    def roof(x):                      # natets ovre kant (fran norra stolpens topp ner till marken bak)
        return TOPN + (PX - x) * (BASEN - TOPN) // (PX - 1)

    def side(x):                      # sodra gavelns ovre kant
        return TOPS + (PX - x) * (BASES - TOPS) // (PX - 1)

    n = C(14, 36)
    for x in range(1, PX):
        for y in range(roof(x), BASES + 1):
            if y >= side(x):          # sodra gaveln: ratt rutnat
                if x % 3 == 1 or y % 3 == 1:
                    n.px(x, y, W1)
            else:                     # taket/baksidan: snett rutnat
                if (x + y) % 3 == 0 or (x - y) % 3 == 0:
                    n.px(x, y, W1)
    c.blit(n)
    # stag och markror (morkgra, egen kontur)
    for x in range(1, PX):
        c.px(x, roof(x), W4); c.px(x, side(x), W4)
    c.vl(1, BASEN, BASES, W5)
    c.hl(1, PX - 1, BASES, W5)
    c.hl(1, 3, BASEN, W5)
    # stolpar och ribba
    p = C(14, 36)
    p.rect(PX, TOPN, PX + 1, BASES, W1)
    p.vl(PX + 1, TOPN + 1, BASES, W2)
    p.vl(PX + 1, TOPS + 1, BASES, W3)           # sodra stolpen
    p.vl(PX + 1, TOPN + 1, BASEN, W3)           # norra stolpen
    p.hl(PX, PX + 1, TOPS, W3)                  # skarven ribba/stolpe
    p.px(PX, BASEN, W3); p.px(PX + 1, BASEN, W4)
    p.hl(PX, PX + 1, BASES, W3)
    p.outline()
    c.blit(p)
    return c


# ---------------------------------------------------------------- gungstallning 48 x 40
@yard(48, 40)
def swings():
    """Rod A-stallning i metallror, utan gungor. Tvarslan fyller y 2-5, konturen under ligger pa y = 6.
    Fasten for kedjor vid x = 16 och x = 32."""
    c = C(48, 40)
    b = C(48, 40)
    for y in range(6, 27):                       # bakre ben (morkare, lutar inat)
        d = (y - 6) * 4 // 20
        b.px(7 + d, y, R2); b.px(8 + d, y, R3)
        b.px(40 - d, y, R2); b.px(39 - d, y, R3)
    b.hl(5, 9, 17, R2); b.hl(38, 42, 17, R2)     # tvarstag i gavlarna
    b.outline()
    c.blit(b)
    f = C(48, 40)
    for y in range(5, 39):                       # framre ben (lutar utat)
        d = (y - 5) * 3 // 33
        f.px(4 - d, y, O1); f.px(5 - d, y, R1); f.px(6 - d, y, R2)
        f.px(41 + d, y, O1); f.px(42 + d, y, R1); f.px(43 + d, y, R2)
    f.hl(1, 4, 38, W5); f.hl(43, 46, 38, W5)     # fotplattor
    f.outline()
    c.blit(f)
    t = C(48, 40)
    t.rect(3, 2, 44, 5, R1); t.hl(3, 44, 2, O1); t.hl(4, 43, 3, '#f08a6a'); t.hl(3, 44, 5, R2)
    t.vl(3, 2, 5, R2); t.vl(44, 2, 5, R2)
    for x in (16, 32):
        t.rect(x - 1, 4, x + 1, 5, W3); t.px(x, 5, W5); t.px(x - 1, 4, W1)
    t.outline()
    c.blit(t)
    return c


# ---------------------------------------------------------------- basketkorg 20 x 44
@yard(20, 44)
def hoop():
    """Stolpens fot mitt nertill (x 9-10), ringens mitt pa (10, 15)."""
    c = C(20, 44)
    p = C(20, 44)
    p.rect(9, 12, 10, 41, W3); p.vl(9, 12, 41, W2); p.vl(10, 24, 41, W4)
    p.rect(6, 41, 13, 42, W4); p.hl(6, 13, 41, W3); p.px(13, 42, W5); p.px(6, 41, W2)
    p.outline()
    c.blit(p)
    b = C(20, 44)
    b.rect(2, 1, 17, 11, W1); b.hl(2, 17, 11, W2); b.vl(17, 2, 11, W2); b.hl(3, 16, 10, W2)
    b.hl(6, 13, 5, R1); b.hl(6, 13, 10, R1); b.vl(6, 5, 10, R1); b.vl(13, 5, 10, R1)
    b.pts([(3, 2), (4, 2), (3, 3)], '#ffffff')
    b.outline()
    c.blit(b)
    r = C(20, 44)
    for y in range(17, 23):                         # nat som smalnar nedat
        k = (y - 17 + 1) // 3
        for x in range(6 + k, 13 - k + 1):
            r.px(x, y, W1 if (x + y) % 2 == 0 else W3)
    r.ell(5, 13, 14, 16, O1)
    r.hl(7, 12, 13, '#f3a85e')
    r.hl(7, 12, 14, OUT2); r.hl(6, 13, 15, OUT2)    # oppningen
    r.hl(7, 12, 15, R3)
    r.hl(6, 13, 16, R1)
    r.outline()
    c.blit(r)
    return c


# ---------------------------------------------------------------- sandlada 48 x 48
CASTLE = [
    "...kr........",
    "...krr.......",
    "...k.........",
    ".a.a.a.......",
    ".aaaaA.a.a.a.",
    ".aaaaA.aaaaA.",
    ".aaoaAaaaaaA.",
    ".aaaaaaaoaaA.",
    ".aaaaaaaaaaA.",
    ".aaaaoooaaaA.",
    ".aAAAoooAAAA.",
]
BUCKET = [
    "..ggg..",
    ".g...g.",
    "nnnnnnr",
    ".rwrrR.",
    ".rwrrR.",
    ".rrrRR.",
    "..rRR..",
]
SPADE = [
    "yy.......",
    ".yY......",
    "..yY.....",
    "...yY....",
    "....bbB..",
    "....bcbB.",
    ".....bbbB",
    "......bBB",
]


@yard(48, 48)
def sandbox():
    c = C(48, 48)
    rnd = random.Random(7)
    # sand
    c.rect(4, 6, 43, 39, SAND2)
    for _ in range(70):
        x, y = rnd.randint(5, 42), rnd.randint(7, 38)
        c.px(x, y, rnd.choice([SAND1, SAND1, SAND3]))
    for x, y, n in [(7, 31, 5), (20, 34, 6), (33, 9, 5), (36, 35, 4), (10, 9, 4), (26, 20, 4)]:
        c.hl(x, x + n, y, SAND1); c.hl(x + 1, x + n + 1, y + 1, SAND3)
    c.hl(4, 43, 6, SAND4); c.hl(4, 43, 7, SAND3)          # skugga fran norra sargen
    c.vl(4, 6, 39, SAND3)
    # tramen
    c.rect(1, 1, 46, 3, T1); c.hl(1, 46, 1, FL1); c.rect(1, 4, 46, 5, T3)          # norr: ovansida + insida
    c.rect(1, 1, 3, 42, T1); c.vl(1, 1, 42, FL1)                                   # vaster
    c.rect(44, 1, 46, 42, T1); c.vl(46, 2, 42, T2); c.vl(44, 4, 39, FL1)           # oster
    c.rect(1, 40, 46, 42, T1); c.hl(1, 46, 40, FL1)                                # soder ovansida
    c.rect(1, 43, 46, 46, T2); c.hl(1, 46, 43, T3); c.hl(1, 46, 46, T3)            # soder framsida
    for x in (16, 32):
        c.vl(x, 44, 45, T3); c.px(x, 1, T2); c.px(x, 2, T2); c.px(x, 41, T2); c.px(x, 42, T2)
    for y in (16, 30):
        c.hl(1, 3, y, T2); c.hl(44, 46, y, T2)
    c.pts([(2, 2), (45, 2), (2, 41), (45, 41)], W4)       # spikar
    c.pts([(4, 44), (43, 44), (14, 45), (18, 45), (30, 44), (34, 45)], T4)
    c.outline()
    # sandslott
    k = C(48, 48)
    key = {'a': SAND3, 'A': SAND4, 'o': T4, 'k': T4, 'r': R1}
    k.art(7, 10, CASTLE, key)
    k.pts([(9, 15), (16, 17), (10, 18)], SAND1)
    k.outline(T4)
    k.art(7, 10, ["...kr", "...krr", "...k"], key)
    c.blit(k)
    c.hl(9, 20, 22, SAND3)                                # skugga i sanden
    # sandkakor
    for x, y in ((33, 29), (38, 32)):
        m = C(48, 48)
        m.rect(x, y, x + 3, y + 2, SAND3); m.hl(x, x + 3, y, SAND1); m.hl(x, x + 3, y + 2, SAND4)
        m.outline(T3); c.blit(m)
    # hink
    b = C(48, 48)
    b.art(30, 13, [""] * 2 + BUCKET[2:])
    b.outline()
    b.pts([(32, 13), (33, 13), (34, 13), (31, 14), (35, 14)], OUT2)      # handtag
    c.blit(b)
    c.hl(32, 37, 21, SAND3)
    # spade
    s = C(48, 48)
    s.art(12, 27, SPADE)
    s.outline()
    c.blit(s)
    return c


# ---------------------------------------------------------------- klatterstallning 48 x 44
@yard(48, 44)
def climber():
    """Lektorn i tra: dack pa y 16-24 (barnen star dar), bla racke bak, stege fram, gul rutschkana at hoger."""
    c = C(48, 44)
    # bakre stolpar, racke och ben
    b = C(48, 44)
    for x in (5, 25):
        b.rect(x, 6, x + 1, 16, T2); b.vl(x, 6, 16, T1)
        b.rect(x - 1, 3, x + 2, 5, R1); b.px(x - 1, 3, None); b.px(x + 2, 3, None)
        b.px(x, 3, O1); b.hl(x - 1, x + 2, 5, R2)
    b.hl(7, 24, 8, B2); b.hl(7, 24, 9, B3)
    b.hl(7, 24, 12, B2); b.hl(7, 24, 13, B3)
    for x in (11, 16, 21):
        b.vl(x, 10, 11, B3); b.vl(x, 14, 15, B3)
    b.rect(7, 28, 8, 35, T3); b.rect(23, 28, 24, 35, T3)
    b.line(9, 34, 22, 29, T4)
    b.outline()
    c.blit(b)
    # dack
    d = C(48, 44)
    d.rect(3, 16, 28, 24, T1); d.hl(3, 28, 16, FL1)
    for x in (8, 13, 18, 23):
        d.vl(x, 17, 24, T2)
    d.rect(3, 25, 28, 27, T2); d.hl(3, 28, 27, T3); d.hl(3, 28, 25, T3)
    d.outline()
    c.blit(d)
    # rutschkana
    s = C(48, 44)
    for x in range(29, 47):
        t = min(1.0, (x - 29) / 13.0)
        y = int(round(17 + 18 * t))
        s.px(x, y, Y2)
        s.vl(x, y + 1, y + 4, Y1); s.px(x, y + 1, YH)
        s.vl(x, y + 5, y + 6, Y2)
        s.px(x, y + 7, T2)
    s.rect(46, 36, 46, 41, Y2)
    s.outline()
    c.blit(s)
    # framre stolpar
    f = C(48, 44)
    for x in (3, 26):
        f.rect(x, 21, x + 2, 42, T2); f.vl(x, 21, 42, T1); f.vl(x + 2, 21, 42, T3)
        f.rect(x, 19, x + 2, 20, R1); f.px(x, 19, O1); f.hl(x, x + 2, 20, R2)
    f.outline()
    c.blit(f)
    # stege
    l = C(48, 44)
    for x in (11, 19):
        l.vl(x, 25, 42, B2); l.vl(x + 1, 25, 42, B3)
    for y in (28, 32, 36, 40):
        l.hl(13, 18, y, B1); l.hl(13, 18, y + 1, B3)
    l.outline()
    c.blit(l)
    return c


def build():
    man = {}
    for name, fn, w, h in REG:
        cv = fn()
        assert (cv.w, cv.h) == (w, h), name
        cv.save('yard/%s.png' % name)
        man[name] = 'yard/%s.png' % name
    return man
