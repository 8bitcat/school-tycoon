# -*- coding: utf-8 -*-
"""Foremal for Kunskapson i 3/4-vy (grafiker D). Ljus uppifran vanster. Bredd = fotavtryck x 16.
Bildens nederkant = fotavtryckets nederkant; nedersta raden ar konturen."""
import math
from pal import *

REG = []  # (namn, funktion, w, h, fw, fh, wall, frames)


def obj(w, h, fw, fh, wall=False, frames=None):
    def deco(fn):
        REG.append((fn.__name__, fn, w, h, fw, fh, wall, frames))
        return fn
    return deco


def glint(c, x, y):
    """Liten glimt (ritas efter konturen)."""
    c.pts([(x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)], GD1)
    c.px(x, y, '#ffffff')


def pedestal(c, h):
    """Marmorsockel, 8 rader hog, star pa y = h-9 .. h-2 (konturen hamnar pa h-1)."""
    y = h - 9
    c.rect(3, y, 12, y + 1, W1); c.hl(3, 12, y + 1, W2); c.px(12, y, W2)
    c.rect(4, y + 2, 11, y + 5, W2); c.vl(4, y + 2, y + 5, W1); c.vl(11, y + 2, y + 5, W3); c.vl(10, y + 3, y + 5, W3)
    c.hl(4, 11, y + 2, W3)
    c.pts([(6, y + 3), (7, y + 4), (8, y + 4)], W3)                 # adring i marmorn
    c.rect(3, y + 6, 12, y + 7, W3); c.hl(3, 12, y + 6, W2); c.px(3, y + 6, W1); c.hl(10, 12, y + 7, W4)


# =============== MUSIKSALEN ===============
@obj(32, 24, 2, 1)
def piano():
    c = C(32, 24)
    c.rect(2, 2, 29, 3, T2); c.hl(2, 29, 2, T1); c.hl(2, 29, 3, T3)                 # locket
    c.rect(2, 4, 29, 11, T3); c.vl(2, 4, 11, T2); c.vl(29, 4, 11, T4)               # overdelen
    c.frame(4, 5, 27, 10, T4); c.hl(5, 26, 6, T2)
    c.rect(11, 5, 20, 10, T4)                                                       # notstall
    c.rect(12, 4, 15, 9, W1); c.rect(16, 4, 19, 9, W1); c.vl(15, 5, 9, W2); c.vl(19, 5, 9, W2)
    for y in (6, 8):
        c.hl(12, 14, y, W3); c.hl(16, 18, y, W3)
    c.pts([(13, 5), (17, 7), (14, 7), (18, 5)], OUT2)
    c.pts([(6, 8), (25, 8)], Y2)                                                    # ljusstakar i massing
    c.pts([(6, 7), (25, 7)], Y1)
    # klaviaturen (skjuter ut)
    c.rect(1, 12, 30, 12, T1); c.hl(1, 30, 12, FL1)
    c.rect(1, 13, 30, 15, T2); c.vl(1, 13, 15, T1); c.vl(30, 13, 15, T3)
    c.rect(3, 13, 28, 14, W1)
    for x in range(4, 29, 2):
        c.px(x, 14, W3)
    for x in (4, 6, 10, 12, 14, 18, 20, 24, 26):
        c.px(x, 13, OUT)
    c.hl(1, 30, 15, T4); c.hl(3, 28, 15, T3)
    # underdelen
    c.rect(2, 16, 29, 21, T3); c.vl(2, 16, 21, T2); c.vl(29, 16, 21, T4); c.hl(2, 29, 16, T4)
    c.frame(4, 17, 27, 20, T4); c.hl(5, 26, 18, T2)
    c.rect(13, 20, 18, 21, T4); c.pts([(14, 21), (17, 21)], Y2)                     # pedaler
    c.rect(2, 22, 4, 22, T4); c.rect(27, 22, 29, 22, T4)
    c.outline()
    return c


OWL = [
    "Y....Y",
    "YYYYYY",
    "YoYYoY",
    "YYnnYY",
    ".YYYY.",
]


@obj(32, 24, 2, 1)
def drum_kit():
    c = C(32, 24)
    s = C(32, 24)                                                    # stativ
    s.vl(26, 5, 21, W4); s.pts([(25, 22), (24, 22), (27, 22), (28, 22)], W5); s.px(26, 21, W5)
    s.vl(5, 16, 21, W4); s.pts([(4, 22), (3, 22), (6, 22), (7, 22)], W5)
    s.vl(3, 4, 12, W4)
    s.outline(); c.blit(s)
    cy = C(32, 24)                                                   # cymbaler
    cy.ell(21, 3, 30, 5, Y2); cy.hl(22, 29, 3, Y1); cy.hl(23, 26, 3, GD1); cy.hl(25, 26, 2, Y2)
    cy.ell(0, 5, 7, 7, Y2); cy.hl(1, 6, 5, Y1); cy.hl(2, 3, 5, GD1); cy.hl(3, 4, 4, Y2)
    cy.outline(); c.blit(cy)
    t = C(32, 24)                                                    # hangpuka ovanpa bastrumman
    t.rect(12, 4, 19, 9, R1); t.vl(19, 5, 9, R2); t.vl(12, 5, 9, O1)
    t.hl(12, 19, 3, W1); t.hl(12, 19, 4, W2); t.hl(13, 18, 3, W1); t.hl(12, 19, 5, W4)
    t.pts([(14, 7), (17, 7)], Y1)
    t.outline(); c.blit(t)
    b = C(32, 24)                                                    # bastrumma
    b.ell(9, 9, 22, 22, R1)
    b.pts([(11, 10), (12, 9), (13, 9), (10, 11), (9, 13), (10, 12)], O1)
    b.pts([(21, 18), (20, 20), (19, 21), (22, 16), (21, 19), (18, 22)], R2)
    b.ell(11, 11, 20, 20, W1)
    b.pts([(19, 17), (18, 19), (17, 20), (16, 20), (19, 18), (20, 15), (20, 16)], W2)
    b.art(13, 13, OWL, {'Y': Y2, 'o': OUT, 'n': O1})
    b.pts([(15, 18), (16, 18)], Y2); b.pts([(14, 19), (15, 19), (16, 19), (17, 19)], B3)   # bok under ugglan
    b.outline()
    b.pts([(8, 22), (23, 22)], W5)                                   # stodben
    c.blit(b)
    sn = C(32, 24)                                                   # virvel
    sn.rect(1, 12, 9, 15, W2); sn.hl(1, 9, 11, W1); sn.hl(2, 8, 10, W1); sn.hl(1, 9, 12, W4)
    sn.hl(1, 9, 15, W4); sn.vl(9, 13, 14, W3); sn.pts([(3, 13), (6, 14), (3, 14), (6, 13)], R1)
    sn.outline(); c.blit(sn)
    return c


@obj(16, 24, 1, 1)
def music_stand():
    c = C(16, 24)
    s = C(16, 24)
    s.rect(7, 11, 8, 20, W4); s.vl(7, 11, 20, W3)
    s.line(7, 19, 3, 22, W5); s.line(8, 19, 12, 22, W5); s.px(7, 22, W5); s.px(8, 22, W5); s.vl(7, 21, 22, W5)
    s.rect(6, 14, 9, 14, W5)
    s.outline(); c.blit(s)
    d = C(16, 24)
    d.rect(1, 2, 14, 10, W5); d.hl(1, 14, 11, W4); d.hl(1, 14, 2, W4)
    d.rect(2, 1, 7, 9, W1); d.rect(8, 1, 13, 9, W1); d.vl(7, 2, 9, W2); d.vl(13, 2, 9, W2)
    for y in (3, 5, 7):
        d.hl(3, 6, y, W3); d.hl(9, 12, y, W3)
    d.pts([(4, 2), (4, 3), (5, 5), (5, 4), (10, 6), (10, 7), (11, 3), (11, 2), (3, 7), (3, 6)], OUT2)
    d.pts([(5, 2), (11, 4)], OUT2)
    d.outline(); c.blit(d)
    return c


@obj(16, 26, 1, 1)
def guitar_stand():
    c = C(16, 26)
    s = C(16, 26)                                                    # stallet (bakom)
    s.line(6, 13, 2, 23, W5); s.line(9, 13, 13, 23, W5)
    s.hl(1, 4, 24, W5); s.hl(11, 14, 24, W5)
    s.outline(); c.blit(s)
    g = C(16, 26)
    g.rect(6, 1, 9, 4, T4); g.pts([(6, 1), (9, 3)], T3)              # huvud
    g.pts([(5, 2), (10, 2), (5, 4), (10, 4)], W2)                    # stamskruvar
    g.rect(7, 5, 8, 11, T3); g.vl(7, 5, 11, T2)                      # hals
    for y in (6, 8, 10):
        g.hl(7, 8, y, T4)
    g.ell(4, 10, 11, 16, T1)                                         # ovre kroppen
    g.ell(2, 13, 13, 23, T1)                                         # nedre kroppen
    g.pts([(4, 12), (5, 11), (3, 15), (3, 16), (4, 14), (2, 17)], FL1)
    g.pts([(12, 20), (11, 21), (10, 22), (13, 18), (13, 19), (12, 21), (9, 23), (10, 23), (11, 22), (11, 14)], T2)
    g.ell(6, 14, 9, 17, T4); g.pts([(6, 14), (9, 14), (6, 17), (9, 17)], T3)   # ljudhal
    g.rect(5, 20, 10, 20, T4); g.hl(5, 10, 21, T3)                   # stall
    g.vl(7, 5, 19, W2); g.vl(8, 12, 19, W3)                          # strangar
    g.pts([(7, 14), (7, 15), (7, 16), (7, 17)], W4); g.pts([(8, 14), (8, 15), (8, 16), (8, 17)], W5)
    g.outline(); c.blit(g)
    return c


def _jukebox(f):
    c = C(16, 28)
    c.ell(2, 1, 13, 14, R1); c.rect(2, 8, 13, 24, R1)
    c.pts([(4, 2), (5, 2), (3, 3), (3, 4), (2, 6), (2, 7)], O1); c.vl(2, 8, 24, O1)
    c.vl(13, 8, 24, R2); c.pts([(12, 4), (13, 6), (13, 7), (12, 5)], R2)
    # lysror i bagen
    c.ell(3, 2, 12, 13, Y1); c.rect(3, 8, 12, 12, Y1)
    c.ell(5, 4, 10, 11, NB2); c.rect(5, 8, 10, 11, NB2)
    # skivan
    c.ell(6, 6, 9, 9, OUT2); c.px(7, 7, R1); c.px(8, 8, W4); c.pts([(6, 10), (7, 10)], W4); c.px(9, 10, Y1)
    lamps = [(3, 3), (5, 2), (8, 2), (10, 2), (12, 3), (3, 6), (12, 6), (3, 9), (12, 9), (3, 12), (12, 12)]
    cols = [TQ1, PK, Y1]
    for i, (x, y) in enumerate(lamps):
        c.px(x, y, cols[(i + f) % 3] if (i + f) % 3 != 2 else GD1)
    # hogtalargaller
    c.rect(4, 14, 11, 21, T2); c.hl(4, 11, 14, T3)
    for x in (5, 7, 9, 11):
        c.vl(x, 15, 21, T4)
    c.vl(3, 14, 21, TQ1 if f == 0 else PK); c.vl(12, 14, 21, PK if f == 0 else TQ1)
    c.rect(7, 16, 8, 19, Y1 if f == 0 else GD1); c.px(7, 16, GD1)
    # sockel
    c.rect(2, 22, 13, 24, R2); c.hl(2, 13, 22, R3); c.hl(3, 12, 23, Y2); c.px(2, 23, R1)
    c.rect(2, 25, 4, 26, T4); c.rect(11, 25, 13, 26, T4); c.hl(5, 10, 25, R3)
    c.outline()
    return c


@obj(16, 28, 1, 1, frames=['jukebox', 'jukebox_2'])
def jukebox():
    return _jukebox(0)


def jukebox_2():
    return _jukebox(1)


@obj(16, 16, 1, 0, wall=True)
def music_poster():
    c = C(16, 16)
    c.rect(3, 1, 12, 14, PU2); c.vl(12, 2, 14, PU3); c.hl(3, 12, 14, PU3)
    c.hl(3, 12, 1, Y1); c.hl(3, 12, 2, Y2)
    # stor not
    c.rect(6, 4, 10, 5, W1); c.vl(6, 4, 10, W1); c.vl(10, 4, 9, W1)
    c.rect(4, 10, 6, 11, W1); c.px(5, 12, W1); c.px(5, 9, W1)
    c.rect(8, 9, 10, 10, W1); c.px(9, 11, W1); c.px(9, 8, W1)
    c.pts([(4, 5), (11, 12), (4, 7)], Y1); c.px(11, 7, PK)
    c.hl(4, 11, 13, PK)
    c.outline()
    c.px(7, 0, R1); c.px(8, 0, R1)
    return c


# =============== BILDSALEN ===============
@obj(16, 28, 1, 1)
def easel():
    c = C(16, 28)
    l = C(16, 28)                                                    # benen
    l.rect(7, 1, 8, 3, T2)
    l.line(6, 16, 2, 26, T2); l.line(9, 16, 13, 26, T3)
    l.vl(7, 17, 23, T4); l.vl(8, 17, 23, T4)
    l.outline(); c.blit(l)
    k = C(16, 28)                                                    # duken
    k.rect(2, 3, 13, 15, W1); k.vl(13, 4, 15, W3); k.hl(2, 13, 15, W3)
    k.rect(3, 4, 12, 14, B1)
    k.rect(3, 11, 12, 14, G2); k.hl(3, 12, 11, G1); k.pts([(3, 10), (4, 10), (11, 10), (12, 10), (12, 9)], G2)
    k.rect(9, 5, 11, 7, Y1); k.px(9, 5, GD1); k.pts([(8, 6), (12, 6), (10, 4), (10, 8)], Y2)   # sol
    k.pts([(4, 6), (5, 6), (5, 5), (6, 6)], W1)                      # moln
    k.vl(5, 9, 12, G3); k.pts([(4, 8), (6, 8), (5, 7), (5, 9)], R1); k.px(5, 8, Y1)            # blomma
    k.pts([(9, 12), (8, 13), (10, 13)], PK); k.px(9, 13, Y1)
    k.outline(); c.blit(k)
    t = C(16, 28)                                                    # hyllan under duken
    t.rect(1, 17, 14, 18, T1); t.hl(1, 14, 17, FL1); t.hl(1, 14, 18, T3)
    t.pts([(4, 16), (5, 16)], R1); t.px(10, 16, B2); t.px(11, 16, W1)
    t.outline(); c.blit(t)
    return c


@obj(16, 20, 1, 1)
def pottery_wheel():
    c = C(16, 20)
    b = C(16, 20)                                                    # motorladan
    b.rect(2, 12, 13, 17, W4); b.vl(2, 12, 17, W3); b.vl(13, 12, 17, W5); b.hl(2, 13, 17, W5)
    b.rect(10, 14, 11, 15, R1); b.px(4, 15, G2)
    b.rect(2, 18, 3, 18, W5); b.rect(12, 18, 13, 18, W5)
    b.outline(); c.blit(b)
    w = C(16, 20)                                                    # skivan
    w.ell(1, 8, 14, 13, W3); w.hl(3, 12, 8, W2); w.hl(2, 6, 9, W2); w.hl(2, 13, 12, W4); w.hl(4, 11, 13, W4)
    w.pts([(3, 11), (12, 10), (11, 11)], SK3)                        # lerstank
    w.outline(); c.blit(w)
    p = C(16, 20)                                                    # krukan
    p.art(4, 1, [
        "..kSSk..",
        ".kK..Kk.",
        ".SkkkkK.",
        "..SkkK..",
        ".SSkkkK.",
        "sSkkkkkK",
        "sSkkkkkK",
        "SSkkkkKK",
        ".SkkkKK.",
        "..kkKK..",
    ], {'s': SK1, 'S': SK2, 'k': SK3, 'K': SK4})
    p.outline(); c.blit(p)
    return c


@obj(32, 22, 2, 1)
def art_table():
    c = C(32, 22)
    c.rect(1, 8, 30, 12, T1); c.hl(1, 30, 8, FL1); c.vl(1, 8, 12, FL1)
    c.rect(1, 13, 30, 14, T2); c.hl(1, 30, 14, T3)
    c.rect(2, 15, 29, 16, T3)
    c.rect(2, 15, 4, 20, T2); c.vl(4, 17, 20, T3); c.rect(27, 15, 29, 20, T2); c.vl(29, 15, 20, T3)
    c.rect(7, 17, 8, 18, T4); c.rect(23, 17, 24, 18, T4)             # bakre ben
    # papper med malning
    c.rect(12, 9, 19, 12, W1); c.hl(13, 19, 12, W2)
    c.pts([(13, 10), (14, 10), (14, 11)], R1); c.pts([(16, 10), (17, 11), (17, 10)], B2); c.px(15, 11, Y1); c.px(18, 10, G2)
    # fargflackar pa bordet
    c.pts([(9, 11), (10, 11)], PK); c.px(22, 12, TQ2); c.px(6, 12, Y1)
    # palett
    c.rect(21, 9, 26, 11, T2); c.hl(22, 25, 8, T2); c.px(21, 9, T1); c.px(22, 8, T1)
    c.px(22, 10, R1); c.px(24, 9, Y1); c.px(25, 10, B2); c.px(23, 11, G2); c.px(26, 11, T3)
    c.outline()
    it = C(32, 22)
    # fargburkar
    for x, col, dk in ((2, R1, R2), (6, B2, B3), (27, Y1, Y2)):
        it.rect(x, 5, x + 2, 8, W2); it.vl(x + 2, 5, 8, W3)
        it.hl(x, x + 2, 4, col); it.px(x + 2, 4, dk); it.px(x, 6, col); it.px(x, 7, col); it.px(x + 1, 7, col)
    # penselburk
    it.rect(10, 5, 12, 8, TQ2); it.vl(12, 5, 8, TQ3); it.px(10, 5, TQ1)
    it.vl(10, 1, 4, T2); it.px(10, 1, R1); it.vl(11, 2, 4, T1); it.px(11, 2, B2); it.px(11, 1, B2)
    it.vl(12, 0, 4, T2); it.px(12, 0, Y1); it.px(12, 1, Y1)
    it.outline(); c.blit(it)
    return c


@obj(16, 28, 1, 1)
def sculpture():
    c = C(16, 28)
    pedestal(c, 28)
    c.outline()
    s = C(16, 28)
    # slingrande form med hal
    s.ell(2, 7, 12, 18, TQ2)
    s.rect(4, 15, 10, 18, TQ2)
    s.ell(4, 8, 9, 12, TQ1); s.pts([(3, 10), (3, 11), (4, 12), (3, 12)], TQ1)
    s.pts([(11, 15), (12, 14), (12, 13), (11, 16), (10, 17), (9, 18), (10, 18), (12, 12), (11, 17)], TQ3)
    for y in range(11, 16):                                          # halet
        for x in range(6, 10):
            if not ((x, y) in ((6, 11), (9, 15))):
                s.p[y][x] = None
    s.pts([(9, 11), (9, 12), (9, 13), (9, 14), (8, 15), (7, 15), (6, 15)], TQ3)
    # horn/arm at vanster
    s.pts([(2, 4), (2, 5), (3, 5), (3, 6), (4, 6), (4, 7), (3, 7), (2, 3)], Y1); s.px(2, 3, GD1); s.pts([(4, 6), (4, 7)], Y2)
    # rod kula overst till hoger
    s.ell(8, 1, 13, 6, R1); s.pts([(9, 2), (10, 2), (9, 3)], '#ea8089'); s.pts([(12, 5), (11, 6), (13, 4), (12, 6)], R2)
    s.pts([(10, 7), (11, 7)], PU2)                                   # liten hals
    s.outline()
    c.blit(s)
    return c


@obj(16, 16, 1, 0, wall=True)
def painting_sun():
    c = C(16, 16)
    c.rect(2, 2, 13, 13, Y2); c.hl(2, 13, 2, Y1); c.vl(2, 2, 13, Y1); c.hl(3, 13, 13, T2); c.vl(13, 3, 13, T2)
    c.rect(4, 4, 11, 11, B1)
    c.vl(7, 8, 11, G3); c.vl(8, 9, 11, G3)
    c.pts([(5, 10), (6, 9), (9, 10), (10, 10)], G2)
    c.rect(6, 5, 9, 8, Y1)
    c.pts([(5, 6), (5, 7), (10, 6), (10, 7), (7, 4), (8, 4), (7, 9)], Y2); c.pts([(6, 5), (9, 5), (6, 8), (9, 8)], Y2)
    c.rect(7, 6, 8, 7, T3); c.px(7, 6, T2)
    c.outline()
    c.px(7, 1, W4); c.px(8, 1, W4)
    return c


# =============== OBSERVATORIET ===============
@obj(16, 32, 1, 1)
def telescope():
    c = C(16, 32)
    t = C(16, 32)                                                    # stativet
    t.line(7, 15, 3, 29, T3); t.line(8, 15, 12, 29, T4); t.vl(7, 15, 28, T3); t.vl(8, 15, 28, T4)
    t.hl(5, 10, 22, T4)
    t.pts([(2, 30), (3, 30), (7, 29), (8, 29), (12, 30), (13, 30)], W5)
    t.rect(6, 13, 9, 15, Y2); t.px(6, 13, Y1); t.hl(6, 9, 15, GD4)   # faste i massing
    t.outline(); c.blit(t)
    b = C(16, 32)                                                    # tuben, pekar snett uppat hoger
    b.line(2, 11, 9, 4, Y2, 4)
    b.line(2, 11, 9, 4, Y1, 2); b.line(2, 11, 9, 4, GD1, 1)
    b.line(5, 14, 12, 7, GD4, 1)
    # objektivet (bredare ring)
    b.line(9, 2, 14, 7, Y2, 2); b.line(9, 2, 13, 6, Y1, 1); b.px(9, 2, GD1)
    b.line(10, 2, 14, 6, B1, 1); b.pts([(11, 3), (12, 4)], GLASS)
    # ring mitt pa tuben
    b.line(5, 8, 8, 11, GD4, 1); b.line(4, 8, 8, 12, Y2, 1)
    # okular
    b.rect(1, 13, 2, 15, W4); b.px(1, 13, W3); b.rect(0, 15, 1, 16, OUT2)
    b.outline(); c.blit(b)
    return c


@obj(16, 26, 1, 1)
def orrery():
    c = C(16, 26)
    t = C(16, 26)                                                    # litet bord
    t.rect(2, 16, 13, 17, T1); t.hl(2, 13, 16, FL1); t.hl(2, 13, 18, T3)
    t.rect(7, 19, 8, 22, T3); t.vl(7, 19, 22, T2)
    t.rect(4, 23, 11, 24, T3); t.hl(5, 10, 23, T2); t.px(4, 24, T4); t.px(11, 24, T4)
    t.outline(); c.blit(t)
    a = C(16, 26)                                                    # armar och fot i massing
    a.rect(5, 14, 10, 15, Y2); a.hl(6, 9, 13, Y2); a.px(6, 13, Y1); a.hl(5, 10, 15, GD4)
    a.vl(7, 6, 12, GD4); a.vl(8, 6, 12, Y2)
    a.hl(2, 7, 11, Y2); a.vl(2, 9, 11, Y2)                           # vanster arm
    a.hl(8, 13, 9, Y2); a.vl(13, 7, 9, Y2)                           # hoger arm, lang
    a.hl(8, 11, 12, GD4); a.vl(11, 12, 12, GD4)                      # kort arm
    a.outline(); c.blit(a)
    p = C(16, 26)
    p.ell(5, 1, 10, 6, Y1); p.pts([(6, 2), (7, 2), (6, 3)], GD1); p.pts([(9, 5), (8, 6), (10, 4)], Y2)   # solen
    p.outline(); c.blit(p)
    q = C(16, 26)
    q.ell(0, 6, 3, 9, B2); q.px(1, 7, B1); q.px(2, 8, G2); q.px(3, 8, B3)        # bla planet
    q.outline(); c.blit(q)
    q = C(16, 26)
    q.ell(12, 3, 14, 6, R1); q.px(12, 4, O1); q.px(14, 5, R2)                    # rod planet
    q.outline(); c.blit(q)
    q = C(16, 26)
    q.rect(11, 11, 12, 12, PU1); q.px(11, 11, PK)                               # liten lila
    q.outline(); c.blit(q)
    return c


@obj(16, 32, 1, 1)
def rocket_model():
    c = C(16, 32)
    s = C(16, 32)                                                    # stallet
    s.rect(7, 24, 8, 27, W4); s.vl(7, 24, 27, W3)
    s.rect(3, 28, 12, 29, T2); s.hl(3, 12, 28, T1); s.hl(3, 12, 30, T3); s.px(12, 29, T3)
    s.outline(); c.blit(s)
    r = C(16, 32)
    r.art(2, 1, [
        ".....rr.....",
        "....nrrR....",
        "....nrrR....",
        "...nrrrrR...",
        "...nrrrrR...",
        "...wwwwwg...",
        "...wwwwwg...",
        "...wNNNwg...",
        "...wNcbNg...",
        "...wNbbNg...",
        "...wNNNwg...",
        "...wwwwwg...",
        "...rrrrrR...",
        "...rrrrrR...",
        "...wwwwwg...",
        "...wwwwwg...",
        "..nwwwwwgR..",
        ".nrwwwwwgrR.",
        ".nrwwwwwgrR.",
        "nrrwwwwwgrrR",
        "nrR.WGGG.rRR",
        "nR...GG...RR",
        ".....dd.....",
    ])
    r.outline(); c.blit(r)
    return c


@obj(16, 30, 1, 1)
def astronaut_statue():
    c = C(16, 30)
    pedestal(c, 30)
    c.outline()
    a = C(16, 30)
    a.art(1, 1, [
        "....wwwwww....",
        "...wwwwwwwW...",
        "..wwjyyyyYwW..",
        "..wjyyyyyYYW..",
        "..wyjyyyyYYW..",
        "..wyyyyyYYDW..",
        "..wwYYYYYDWW..",
        "...wwwwwwWW...",
        ".ww.WWWWWW....",
        ".wwwwwwwwwWww.",
        ".wWwwbrywwWwW.",
        "..WwwwwwwwWwW.",
        "...wwwwwwwWwW.",
        "...wWWWWWWW.g.",
        "...www.wwW....",
        "...wwW.wwW....",
        "...wwW.wwW....",
        "..gggG.gggG...",
        "..GGGG.GGGG...",
    ])
    a.pts([(1, 8), (2, 8), (1, 7), (2, 7), (1, 6), (2, 6)], W1); a.px(2, 6, W2); a.px(2, 7, W2)   # vinkande arm
    a.pts([(1, 5), (2, 5)], W3)
    a.outline(); c.blit(a)
    return c


def _console(f):
    c = C(32, 24)
    # skarmpanelen
    c.rect(1, 1, 30, 10, W4); c.hl(1, 30, 1, W3); c.vl(1, 1, 10, W3); c.vl(30, 2, 10, W5)
    c.rect(3, 3, 10, 8, CH2); c.rect(12, 3, 19, 8, NB2); c.rect(21, 3, 28, 8, NB2)
    c.pts([(3, 3), (12, 3), (21, 3)], W5)
    # skarm 1: kurva
    wave = [6, 5, 4, 5, 6, 7, 6, 5]
    for i in range(8):
        c.px(3 + i, wave[(i + 2 * f) % 8], G2)
    c.px(3 + (5 if f else 2), wave[((5 if f else 2) + 2 * f) % 8], G1)
    # skarm 2: planet med ring + stjarnor
    c.rect(15, 5, 16, 6, O1); c.px(15, 5, Y1); c.pts([(13, 6), (14, 6), (17, 5), (18, 5)], PK)
    c.pts([(13, 4), (18, 7)] if f == 0 else [(17, 4), (13, 7)], W1)
    # skarm 3: radar
    c.pts([(24, 4), (25, 4), (23, 5), (26, 5), (23, 6), (26, 6), (24, 7), (25, 7)], TQ2)
    c.px(24 + f, 5 + f, R1)
    c.px(22, 8 if f else 3, TQ1); c.px(27, 3 if f else 8, TQ1)
    # bordsskivan med knappar (lutar mot betraktaren)
    c.rect(1, 11, 30, 14, W2); c.hl(1, 30, 11, W1); c.vl(1, 11, 14, W1); c.hl(1, 30, 15, W4)
    btn = [R1, Y1, G2, B2, PK]
    for i, x in enumerate((3, 5, 7, 9, 11)):
        c.px(x, 12, btn[(i + 2 * f) % 5])
    for i, x in enumerate((4, 6, 8, 10)):
        c.px(x, 13, W4)
    c.rect(14, 12, 18, 13, W5); c.px(15 + 2 * f, 12, G1); c.px(17 - 2 * f, 13, R1)
    c.rect(21, 12, 22, 13, R1); c.px(21, 12, '#ea8089')              # stor rod knapp
    c.vl(25, 12, 13, W5); c.px(25, 12 if f == 0 else 13, Y1)         # reglage
    c.vl(27, 12, 13, W5); c.px(27, 13 if f == 0 else 12, Y1)
    c.px(29, 12, G2 if f == 0 else W5)
    # underdelen
    c.rect(2, 16, 29, 21, W3); c.vl(2, 16, 21, W2); c.vl(29, 16, 21, W4); c.hl(2, 29, 16, W4)
    c.frame(4, 17, 13, 20, W4); c.frame(18, 17, 27, 20, W4)
    for y in (18, 19):
        c.hl(20, 25, y, W5)
    c.px(6, 18, TQ1); c.px(8, 18, TQ1); c.rect(15, 17, 16, 20, B3); c.px(15, 17, B2)
    c.rect(2, 22, 4, 22, W5); c.rect(27, 22, 29, 22, W5)
    c.outline()
    return c


@obj(32, 24, 2, 1, frames=['space_console', 'space_console_2'])
def space_console():
    return _console(0)


def space_console_2():
    return _console(1)


@obj(32, 16, 2, 0, wall=True)
def star_map():
    c = C(32, 16)
    c.rect(1, 1, 30, 13, T2); c.hl(1, 30, 1, T1); c.vl(1, 1, 13, T1); c.hl(2, 30, 13, T3); c.vl(30, 2, 13, T3)
    c.rect(3, 3, 28, 11, NB1); c.hl(3, 28, 3, NB2); c.vl(3, 3, 11, NB2)
    # stjarnbild 1: karlavagnen
    st = [(5, 5), (8, 6), (11, 6), (14, 8), (14, 10), (18, 10), (18, 7)]
    for (x0, y0), (x1, y1) in zip(st, st[1:] + [st[3]]):
        c.line(x0, y0, x1, y1, B3)
    for x, y in st:
        c.px(x, y, Y1)
    c.px(5, 5, GD1)
    # stjarnbild 2: liten triangel + polstjarnan
    tr = [(22, 9), (26, 10), (25, 6)]
    for (x0, y0), (x1, y1) in zip(tr, tr[1:] + tr[:1]):
        c.line(x0, y0, x1, y1, B3)
    for x, y in tr:
        c.px(x, y, W1)
    c.pts([(22, 4), (21, 5), (23, 5), (22, 6)], Y2); c.px(22, 5, GD1)
    c.pts([(9, 9), (27, 4), (6, 10), (16, 4)], B2)
    c.outline()
    c.px(15, 0, W4); c.px(16, 0, W4)
    return c


# =============== SKOLDJUREN ===============
def _aquarium(f):
    c = C(32, 26)
    # skapet
    c.rect(1, 15, 30, 16, T1); c.hl(1, 30, 15, FL1); c.hl(1, 30, 16, T3)
    c.rect(2, 17, 29, 23, T2); c.vl(2, 17, 23, T1); c.vl(29, 17, 23, T3)
    c.frame(4, 18, 14, 22, T3); c.frame(17, 18, 27, 22, T3); c.hl(5, 13, 19, T1); c.hl(18, 26, 19, T1)
    c.px(13, 20, Y1); c.px(18, 20, Y1)
    c.rect(2, 24, 4, 24, T4); c.rect(27, 24, 29, 24, T4)
    # karet
    c.rect(2, 2, 29, 14, B2)
    c.hl(2, 29, 2, W5); c.hl(2, 29, 14, W5); c.px(2, 2, W4); c.px(3, 2, W4)
    c.hl(3, 28, 3, GLASS); c.hl(3, 28, 4, B1)                        # vattenytan
    c.vl(2, 3, 13, B1); c.vl(29, 3, 13, B3)
    c.rect(3, 12, 28, 13, SAND2); c.pts([(5, 12), (11, 12), (12, 12), (20, 12), (26, 12)], SAND1)
    c.pts([(8, 13), (17, 13), (23, 13)], SAND3)
    # sten och snacka
    c.rect(22, 10, 25, 11, W4); c.hl(22, 24, 10, W3); c.px(25, 11, W5); c.px(15, 12, PK); c.px(16, 12, W1)
    # vaxter (vajar)
    s = f
    for x, top in ((5, 6), (8, 8), (27, 7)):
        for y in range(top, 12):
            dx = (1 if ((y + s) // 2) % 2 == 0 else 0)
            c.px(x + dx, y, G3 if y % 2 else G2)
        c.px(x + (1 if ((top + s) // 2) % 2 == 0 else 0), top, G1)
    # fiskar
    def fish(x, y, col, dk, right=True):
        d = 1 if right else -1
        c.rect(x, y, x + 2, y + 1, col); c.px(x + (2 if right else 0), y + 1, dk)
        c.px(x + 1 - 2 * d, y, dk); c.px(x + 1 - 3 * d, y, col); c.px(x + 1 - 3 * d, y + 1, col)      # stjart
        c.px(x + 1 + d, y, OUT)
    fish(12 + 2 * f, 6, O1, R1, True)
    fish(20 - 2 * f, 9, Y1, Y2, False)
    c.px(17 + f, 5 + f, TQ1); c.px(18 + f, 5 + f, TQ1)               # liten stimfisk
    # bubblor
    for x, y in ((10, 9 - 2 * f), (10, 5 + f), (24, 7 - f)):
        c.px(x, y, W1)
    # glasglans
    c.pts([(4, 6), (5, 5), (4, 8), (5, 7), (6, 6)], GLASS)
    c.outline()
    return c


@obj(32, 26, 2, 1, frames=['aquarium', 'aquarium_2'])
def aquarium():
    return _aquarium(0)


def aquarium_2():
    return _aquarium(1)


@obj(16, 14, 1, 1)
def pet_bed():
    c = C(16, 14)
    c.ell(1, 2, 14, 12, B3)
    c.rect(1, 7, 14, 9, B3)
    c.pts([(3, 3), (4, 3), (5, 2), (6, 2), (2, 4), (2, 5), (1, 6), (1, 7)], B2)       # ljus kant uppe till vanster
    c.ell(3, 3, 12, 9, CREAM)                                                          # kudden
    c.pts([(5, 4), (6, 4), (4, 5), (7, 3)], W1)
    c.pts([(11, 7), (10, 8), (9, 9), (8, 9), (12, 6), (11, 8)], '#e0cfa4')
    c.hl(4, 11, 3, B4); c.pts([(3, 4), (12, 4)], B4)                                  # innerkantens skugga
    c.rect(2, 10, 13, 11, B3); c.hl(4, 11, 12, B4); c.pts([(13, 9), (13, 10), (12, 11), (14, 8)], B4)
    c.hl(3, 12, 10, B2)
    # tass pa framkanten
    c.pts([(7, 11), (8, 11)], W1); c.pts([(6, 10), (9, 10)], B3)
    c.outline()
    return c


# =============== GULDSTATYER ===============
def _gold(rows, x, y, gx, gy, extra=None):
    c = C(16, 28)
    pedestal(c, 28)
    c.hl(6, 9, 20, GD3)                                              # liten guldskylt pa sockeln -> pa framsidan
    c.pts([(6, 22), (7, 22), (8, 22), (9, 22)], GD3); c.px(6, 22, GD2); c.hl(6, 9, 20, W2)
    c.outline()
    g = C(16, 28)
    g.art(x, y, rows, {'j': GD1, 'y': GD2, 'Y': GD3, 'D': GD4, 'X': '#8f6420', 'r': R1, 'R': R2, 'b': B2, 'B': B3, 'n': O1})
    g.outline()
    if extra:
        extra(g)
    c.blit(g)
    glint(c, gx, gy)
    return c


@obj(16, 28, 1, 1)
def golden_note():
    return _gold([
        "...yyyyyyy",
        "...yjjjjYY",
        "...yyYYYYD",
        "...yY...yD",
        "...yY...yD",
        "...yY...yD",
        "...yY...yD",
        "...yY...yD",
        "...yY...yD",
        ".jyyY.jyyD",
        "jyyyYjyyYD",
        "yyyYYyyYYD",
        ".YYD..YDD.",
    ], 3, 6, 12, 4)


@obj(16, 28, 1, 1)
def golden_brush():
    return _gold([
        "....rr....",
        "...rrrr...",
        "...nrrR...",
        "..jnrrRY..",
        "..jyyyYY..",
        "..jyyyYD..",
        "..yyyyYD..",
        "..DDDDDD..",
        "..jyyYYD..",
        "...jyYD...",
        "...jyYD...",
        "...jyYD...",
        "...jyYD...",
        "...jyYD...",
        "...jyYD...",
        "b...yD....",
        "bB..yD..r.",
    ], 3, 2, 12, 9)


@obj(16, 28, 1, 1)
def golden_rocket():
    return _gold([
        "....jy....",
        "....jyY...",
        "...jyyY...",
        "...jyyYD..",
        "...jXXYD..",
        "...XjyXD..",
        "...jXXYD..",
        "...jyyYD..",
        "...jyyYD..",
        "..XjyyYDX.",
        ".jyXyyYXYD",
        "jyY.XXX.YD",
        "jY...Y...D",
    ], 3, 6, 12, 5)


@obj(16, 28, 1, 1)
def golden_paw():
    return _gold([
        "....jy..jy....",
        "...jyyYjyyY...",
        "...yyYDyyYD...",
        ".jy.YD..YD.jy.",
        "jyyY......jyyY",
        "yyYD.jyyy.yyYD",
        ".YD.jyyyyY.YD.",
        "...jyyyyyyY...",
        "...yyyyyyYD...",
        "...yyyyYYDD...",
        "....YYYDDD....",
        "......YD......",
        "......YD......",
    ], 1, 6, 13, 5)


# =============== ON, UTOMHUS ===============
@obj(32, 40, 2, 2)
def palm():
    c = C(32, 40)
    t = C(32, 40)                                                    # stammen, svagt bojd
    for y in range(13, 39):
        k = (38 - y) / 25.0
        x = int(round(15 - 2.5 * math.sin(k * 1.6)))
        w = 4 if y > 30 else 3
        t.rect(x, y, x + w - 1, y, T2)
        t.px(x, y, T1); t.px(x + w - 1, y, T3)
        if y % 3 == 0:
            t.hl(x, x + w - 1, y, T3); t.px(x + w - 1, y, T4)
    t.pts([(13, 38), (19, 38), (14, 38)], T3)
    t.outline(); c.blit(t)

    def frond(a0, L, droop, col=G2, dk=G3, hi=G1, front=True):
        f = C(32, 40)
        cx, cy = 14.0, 12.0
        prev = None
        n = int(L * 2)
        for i in range(n + 1):
            k = i / float(n)
            x = cx + math.cos(a0) * L * k
            y = cy - math.sin(a0) * L * k + droop * k * k
            xi, yi = int(round(x)), int(round(y))
            if (xi, yi) == prev:
                continue
            prev = (xi, yi)
            th = 4 if k < 0.55 else (3 if k < 0.85 else 2)
            f.rect(xi, yi, xi, yi + th - 1, col)
            f.px(xi, yi + th - 1, dk)
            if front:
                f.px(xi, yi, hi)
            if xi % 2 == 0 and k > 0.15:                             # flikar
                f.vl(xi, yi + th, yi + th + (1 if k < 0.8 else 0), dk)
        f.outline()
        c.blit(f)
    frond(math.radians(100), 9, 3, G3, G4, G2, False)                # bakre blad
    frond(math.radians(55), 13, 9, G3, G4, G2, False)
    frond(math.radians(125), 12, 8, G3, G4, G2, False)
    frond(math.radians(20), 15, 12)
    frond(math.radians(160), 14, 12)
    frond(math.radians(-5), 13, 16)
    frond(math.radians(185), 12, 16)
    frond(math.radians(75), 11, 4)
    k = C(32, 40)                                                    # kokosnotter
    k.rect(12, 13, 13, 14, T4); k.px(12, 13, T3); k.rect(15, 14, 16, 15, T4); k.px(15, 14, T3)
    k.outline(); c.blit(k)
    return c


@obj(16, 16, 1, 1)
def rock():
    c = C(16, 16)
    c.ell(1, 4, 14, 15, W4); c.rect(2, 11, 13, 14, W4); c.hl(1, 14, 15, None)
    c.ell(2, 4, 11, 11, W3)
    c.pts([(4, 5), (5, 5), (6, 5), (3, 6), (4, 6), (3, 7)], W2)
    c.pts([(12, 12), (11, 13), (10, 14), (13, 11), (12, 13), (11, 14), (12, 14), (9, 14)], W5)
    c.pts([(8, 9), (9, 10), (9, 11), (10, 12)], W5)                  # spricka
    c.pts([(6, 12), (5, 13)], W5)
    # mossa
    c.pts([(7, 4), (8, 4), (9, 4), (8, 5), (9, 5), (10, 5), (11, 6), (10, 6), (11, 5)], G2)
    c.pts([(9, 6), (10, 7), (11, 7), (12, 7)], G3); c.pts([(8, 4), (9, 5)], G1)
    c.pts([(2, 12), (3, 13), (2, 13)], G3); c.px(2, 12, G2)
    c.outline()
    return c


@obj(16, 16, 1, 1)
def shell_bed():
    c = C(16, 16)
    # stenkant runt en sandbadd
    c.rect(1, 7, 14, 11, SAND2); c.pts([(3, 9), (8, 10), (12, 8), (6, 8)], SAND3); c.pts([(4, 10), (10, 9)], SAND1)
    c.rect(1, 12, 14, 14, W3); c.hl(1, 14, 12, W2); c.vl(5, 12, 14, W4); c.vl(10, 12, 14, W4); c.hl(1, 14, 14, W4)
    c.px(1, 12, W1); c.px(6, 12, W1); c.px(11, 12, W1)
    # strandblommor
    c.pts([(3, 7), (3, 8), (11, 6), (11, 7), (11, 8)], G3); c.pts([(2, 8), (4, 7), (10, 7), (12, 7)], G2)

    def fl(x, y, col):
        c.pts([(x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)], col); c.px(x, y, Y1)
    fl(3, 5, PK); fl(11, 4, W1)
    # stor snacka i mitten
    c.art(5, 4, ["..ww..", ".wpwp.", "wpwwpw", "wpwpww", ".WWWW."], {'w': W1, 'p': PK, 'W': W2})
    # sma snackor och sjostjarna
    c.pts([(13, 10), (12, 10)], PK); c.px(13, 9, W1)
    c.pts([(2, 10), (1, 10), (3, 10), (2, 9), (2, 11)], O1); c.px(2, 10, Y1)
    c.pts([(9, 10)], TQ1)
    c.outline()
    return c


# =============== LYXPAKETET (köpet lyx, apprapporten 17 dec p8) ===============
@obj(32, 24, 2, 1)
def lyx_bank():
    """Regnbagsbank: ryggstod med sex fargade ribbor bakom en sits i ljust tra."""
    c = C(32, 24)
    ramp = [(R1, R2), (O1, OD), (Y1, Y2), (G2, G3), (B2, B3), (PU1, PU2)]
    for i, (lj, mo) in enumerate(ramp):                       # ribborna, 4 px breda
        x0 = 3 + i * 4 + (1 if i >= 3 else 0)
        c.rect(x0, 3, x0 + 3, 12, lj); c.vl(x0 + 3, 4, 12, mo); c.hl(x0, x0 + 3, 3, YH if lj == Y1 else lj)
        c.px(x0, 4, W1)
    c.rect(2, 2, 29, 2, T3); c.rect(2, 13, 29, 13, T3)       # ramen runt ryggstodet
    c.vl(2, 2, 13, T3); c.vl(29, 2, 13, T4)
    c.rect(1, 14, 30, 17, FL1); c.hl(1, 30, 14, CREAM); c.hl(1, 30, 17, T2)   # sitsen
    for x in (8, 16, 24):
        c.vl(x, 15, 16, T1)
    c.rect(3, 18, 5, 22, T3); c.rect(26, 18, 28, 22, T3); c.vl(5, 18, 22, T4); c.vl(28, 18, 22, T4)   # benen
    c.rect(14, 18, 17, 19, T4)
    c.outline()
    glint(c, 5, 5)
    return c


@obj(32, 32, 2, 2)
def lyx_fontan():
    """Marmorfontan: rund bassang med vatten, pelare och en liten skal med en strale som faller tillbaka."""
    c = C(32, 32)
    c.ell(1, 17, 30, 30, W3)                                  # bassangens kant
    c.ell(1, 16, 30, 28, W2)
    c.ell(2, 16, 29, 26, W1)
    c.ell(4, 18, 27, 25, B2)                                  # vattnet
    c.ell(5, 18, 26, 23, B1)
    c.pts([(8, 20), (9, 20), (20, 21), (21, 21), (14, 23), (15, 23)], W1)   # krusningar
    c.hl(3, 28, 28, W4); c.hl(5, 26, 29, W4)
    c.rect(14, 8, 17, 20, W2); c.vl(14, 8, 20, W1); c.vl(17, 8, 20, W3)      # pelaren
    c.ell(9, 6, 22, 10, W2); c.hl(10, 21, 6, W1); c.hl(10, 21, 10, W3)        # skalen
    c.ell(11, 6, 20, 8, B1)
    c.rect(15, 1, 16, 5, B1); c.px(15, 0, W1); c.px(16, 1, W1)                # stralen
    for x, y in ((12, 4), (19, 4), (10, 8), (21, 8), (9, 12), (22, 12), (9, 16), (22, 16)):
        c.px(x, y, B1)                                                     # dropparna faller i bassangen
    c.pts([(11, 3), (20, 3)], B2)
    c.outline()
    glint(c, 7, 19); glint(c, 15, 2)
    return c


# =============== IDROTTSON (apprapporten 17 dec, s9) ===============
@obj(16, 32, 1, 1)
def basket_hoop():
    """Basketkorg pa stolpe: vit tavla med rod ram, orange ring och vitt nat."""
    c = C(16, 32)
    c.rect(7, 12, 8, 28, W4); c.vl(7, 12, 28, W3); c.vl(8, 13, 28, W5)           # stolpen
    c.rect(4, 28, 11, 30, W5); c.hl(4, 11, 28, W4)                                # fotplattan
    c.rect(1, 1, 14, 10, W1); c.hl(1, 14, 10, W3); c.vl(14, 2, 10, W2)            # tavlan
    c.frame(1, 1, 14, 10, R1); c.frame(5, 4, 10, 9, R1)
    c.hl(2, 13, 2, '#ffffff')
    c.hl(4, 11, 11, O1); c.hl(4, 11, 12, OD); c.pts([(4, 11), (11, 11)], R2)     # ringen
    for y, (a, b) in enumerate(((5, 10), (5, 10), (6, 9))):
        for x in range(a, b + 1):
            if (x + y) % 2 == 0:
                c.px(x, 13 + y, W1)
        c.pts([(a, 13 + y), (b, 13 + y)], W2)
    c.outline()
    return c


@obj(32, 16, 2, 1)
def gym_mat():
    """Tjock bla gymnastikmatta med sommar och handtag."""
    c = C(32, 16)
    c.rect(1, 5, 30, 10, B2); c.hl(1, 30, 5, B1); c.vl(1, 5, 10, B1)
    c.rect(1, 11, 30, 14, B3); c.hl(1, 30, 14, B4)
    for x in range(3, 29, 3):
        c.px(x, 7, B3); c.px(x, 9, B3)
    c.hl(4, 7, 12, W2); c.hl(24, 27, 12, W2)                                     # handtagen
    c.outline()
    return c


@obj(32, 16, 2, 1)
def gym_bench():
    """Lang svensk gymnastikbank i tra med metallfotter."""
    c = C(32, 16)
    c.rect(1, 6, 30, 8, FL1); c.hl(1, 30, 6, '#f6dcae'); c.hl(1, 30, 8, T1)
    c.rect(1, 9, 30, 9, T2)
    for x in (3, 26):
        c.rect(x, 10, x + 2, 13, T2); c.vl(x, 10, 13, T1); c.rect(x - 1, 14, x + 3, 14, W5)
    c.rect(7, 11, 24, 11, T3)
    c.outline()
    return c


@obj(16, 20, 1, 1)
def ball_cart():
    """Bollvagn med basketbollar, en rod och en bla boll."""
    c = C(16, 20)
    c.rect(2, 9, 13, 16, W4); c.frame(2, 9, 13, 16, W5); c.hl(2, 13, 9, W3)
    for x in range(4, 13, 3):
        c.vl(x, 10, 15, W5)
    def ball(x, y, col, hi, lo):
        c.rect(x, y, x + 3, y + 3, col); c.pts([(x, y), (x + 3, y), (x, y + 3), (x + 3, y + 3)], None)
        c.px(x + 1, y + 1, hi); c.px(x + 2, y + 3, lo); c.px(x + 3, y + 2, lo)
    ball(2, 5, O1, Y1, OD); ball(6, 4, R1, '#ea8089', R2); ball(10, 5, O1, Y1, OD)
    ball(4, 7, B2, B1, B3); ball(8, 7, O1, Y1, OD)
    c.pts([(3, 18), (12, 18)], OUT2); c.pts([(3, 17), (12, 17)], W5)              # hjulen
    c.outline()
    return c


@obj(16, 16, 1, 0, wall=True)
def wall_bars():
    """Ribbstol pa vaggen."""
    c = C(16, 16)
    c.rect(1, 2, 2, 15, T2); c.vl(1, 2, 15, T1); c.rect(13, 2, 14, 15, T2); c.vl(13, 2, 15, T1)
    for y in range(3, 15, 2):
        c.hl(3, 12, y, FL1); c.px(3, y, '#f6dcae')
    c.outline()
    return c


def _pool(f):
    """Bassang 4x2 rutor: kakelkant, vatten med vagglans och tva banlinor."""
    c = C(64, 32)
    c.rect(0, 2, 63, 30, W1); c.hl(0, 63, 2, '#ffffff'); c.hl(0, 63, 30, W3)    # kanten
    c.rect(3, 5, 60, 28, B2); c.hl(3, 60, 5, B3); c.hl(3, 60, 6, B3)             # vattnet, skugga under kanten
    c.vl(3, 5, 28, B3)
    r = [(6, 9), (20, 13), (38, 8), (50, 16), (12, 22), (30, 24), (46, 25), (56, 10)]
    for i, (x, y) in enumerate(r):
        x = (x + f * 3) % 52 + 5
        c.hl(x, x + 3, y, B1); c.px(x + 1, y - 1, '#d4eefa')
    for y in (12, 20):                                                           # banlinor
        for x in range(4, 60):
            c.px(x, y, R1 if (x // 2) % 2 else W1)
        c.px(3, y, W4); c.px(60, y, W4)
    c.rect(54, 3, 54, 9, W4); c.rect(58, 3, 58, 9, W4)                           # stegen
    for y in (5, 7, 9):
        c.hl(55, 57, y, W3)
    c.outline()
    return c


@obj(64, 32, 4, 2, frames=['pool', 'pool_2'])
def pool():
    return _pool(0)


def pool_2():
    return _pool(1)


@obj(16, 30, 1, 1)
def lifeguard_chair():
    """Hog vit livraddarstol med rod sits och en livboj."""
    c = C(16, 30)
    c.vl(3, 10, 28, W2); c.vl(12, 10, 28, W3); c.vl(4, 12, 28, W1)
    for y in (14, 19, 24):
        c.hl(4, 11, y, W3)
    c.rect(2, 6, 13, 9, R1); c.hl(2, 13, 6, '#ea8089'); c.hl(2, 13, 9, R2)       # sitsen
    c.rect(2, 1, 3, 6, R1); c.rect(12, 1, 13, 6, R1)
    c.ell(5, 16, 10, 21, R1); c.rect(7, 18, 8, 19, None)                         # livbojen
    c.pts([(5, 18), (10, 19), (7, 16), (8, 21)], W1)
    c.outline()
    return c


@obj(32, 24, 2, 1)
def football_goal():
    """Fotbollsmal pa gardsplanen: vita stolpar och nat."""
    c = C(32, 24)
    c.rect(1, 2, 30, 3, W1); c.hl(1, 30, 3, W3)                                  # ribban
    c.rect(1, 2, 2, 21, W1); c.rect(29, 2, 30, 21, W1); c.vl(2, 4, 21, W3); c.vl(30, 4, 21, W3)
    for y in range(5, 21, 3):
        c.hl(4, 27, y, W2)
    for x in range(4, 28, 3):
        c.vl(x, 4, 20, W2)
    c.outline()
    return c


@obj(16, 12, 1, 1)
def swim_ring():
    """Livboj pa golvet (inredning)."""
    c = C(16, 12)
    c.ell(2, 1, 13, 10, R1); c.ell(5, 3, 10, 8, None)
    c.pts([(2, 5), (2, 6), (13, 5), (13, 6), (7, 1), (8, 1), (7, 10), (8, 10)], W1)
    c.hl(4, 6, 2, '#ea8089')
    c.outline()
    return c


def build():
    out = {}
    extra = {'jukebox_2': jukebox_2, 'space_console_2': space_console_2, 'aquarium_2': aquarium_2, 'pool_2': pool_2}
    sizes = {}
    for name, fn, w, h, fw, fh, wall, frames in REG:
        c = fn()
        assert (c.w, c.h) == (w, h), '%s: %dx%d != %dx%d' % (name, c.w, c.h, w, h)
        c.save('objects/%s.png' % name)
        sizes['objects/%s.png' % name] = (w, h)
        e = {'file': 'objects/%s.png' % name, 'w': w, 'h': h, 'fw': fw, 'fh': fh}
        if wall:
            e['wall'] = True
        if frames:
            e['frames'] = ['objects/%s.png' % f for f in frames]
            c2 = extra[frames[1]]()
            assert (c2.w, c2.h) == (w, h)
            c2.save('objects/%s.png' % frames[1])
            sizes['objects/%s.png' % frames[1]] = (w, h)
        out[name] = e
    return out, sizes
