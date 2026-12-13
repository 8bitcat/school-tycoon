# -*- coding: utf-8 -*-
"""Mobler och foremal i 3/4-vy. Ljus uppifran vanster. Bredd = fotavtryck x 16."""
import random
from pal import *

REG = []  # (namn, funktion, fw, fh, wall, extra)
YH = '#ffe98a'  # ljus gul hogdager


def obj(fw, fh, wall=False, **extra):
    def deco(fn):
        REG.append((fn.__name__, fn, fw, fh, wall, extra))
        return fn
    return deco


# ---------- smadelar ----------
def chair_back(c, x, y, col, hi, dk, w=8):
    """Stol sedd bakifran (ryggstodet narmast betraktaren). 10 rader hog."""
    l = C(c.w, c.h)
    l.rect(x, y, x + w - 1, y + 4, col); l.hl(x, x + w - 1, y, hi); l.hl(x, x + w - 1, y + 4, dk)
    l.vl(x + w - 1, y + 1, y + 3, dk)
    l.rect(x, y + 6, x + w - 1, y + 7, dk); l.hl(x, x + w - 1, y + 6, col)
    l.px(x + 1, y + 5, W5); l.px(x + w - 2, y + 5, W5)
    l.vl(x, y + 8, y + 9, W5); l.vl(x + w - 1, y + 8, y + 9, W5)
    l.outline()
    c.blit(l)


def chair_side(c, x, y, col, hi, flip=False):
    """Stol fran sidan, 8 bred, 16 hog. Ryggstodet till vanster (flip = hoger)."""
    l = C(8, 16)
    l.rect(1, 1, 2, 9, T2); l.vl(1, 1, 9, T1)
    l.rect(1, 9, 6, 10, T2)
    l.rect(2, 7, 6, 8, col); l.hl(2, 6, 7, hi)
    l.vl(1, 11, 14, T3); l.vl(6, 11, 14, T3)
    l.outline()
    if flip:
        for row in l.p:
            row.reverse()
    c.blit(l, x, y)


def sofa(c, w, col, hi, dk, n=2):
    """Soffa/fatolj framifran. w = total bredd."""
    c.rect(3, 2, w - 4, 9, col); c.hl(3, w - 4, 2, hi); c.hl(4, w - 5, 3, hi)
    c.hl(3, w - 4, 9, dk)
    c.rect(4, 10, w - 5, 13, col); c.hl(4, w - 5, 10, hi)
    c.rect(4, 14, w - 5, 16, dk)
    if n == 2:
        m = w // 2
        c.vl(m - 1, 3, 9, dk); c.vl(m - 1, 10, 13, dk); c.px(m - 1, 14, OUT2)
    # armstod
    for x0 in (1, w - 5):
        c.rect(x0, 6, x0 + 3, 16, col); c.hl(x0, x0 + 3, 6, hi); c.hl(x0, x0 + 3, 7, hi)
        c.rect(x0, 10, x0 + 3, 16, dk); c.hl(x0, x0 + 3, 9, col)
    c.vl(1, 8, 16, col); c.vl(w - 5, 10, 16, col)
    c.rect(2, 17, 3, 18, T4); c.rect(w - 4, 17, w - 3, 18, T4)


def pillow(c, x, y, col, dk):
    c.rect(x, y, x + 4, y + 4, col); c.hl(x + 1, x + 4, y + 4, dk); c.vl(x + 4, y + 1, y + 4, dk)
    c.px(x + 1, y + 1, W1)


# =============== KLASSRUM ===============
@obj(1, 1)
def desk_student():
    c = C(16, 20)
    d = C(16, 20)
    d.rect(1, 2, 14, 7, T1); d.hl(1, 14, 2, FL1); d.vl(1, 2, 7, FL1)
    d.rect(1, 8, 14, 9, T2); d.hl(1, 14, 9, T3)
    d.rect(4, 3, 8, 6, W1); d.hl(5, 7, 4, W3); d.hl(5, 6, 5, W3)
    d.pts([(10, 3)], PK); d.pts([(11, 4), (12, 5)], Y2); d.px(13, 6, T4)
    d.vl(2, 10, 13, W5); d.vl(13, 10, 13, W5)
    d.outline()
    c.blit(d)
    chair_back(c, 4, 9, B2, B1, B3)
    return c


@obj(2, 1)
def teacher_desk():
    c = C(32, 22)
    c.rect(1, 7, 30, 11, T1); c.hl(1, 30, 7, FL1); c.vl(1, 7, 11, FL1)
    c.rect(1, 12, 30, 13, T2); c.hl(1, 30, 13, T3)
    c.rect(2, 14, 29, 19, T2); c.hl(2, 29, 14, T3)
    c.frame(4, 15, 12, 18, T3); c.hl(5, 11, 16, T1); c.px(8, 17, Y1)
    c.frame(19, 15, 27, 18, T3); c.hl(20, 26, 16, T1); c.px(23, 17, Y1)
    c.rect(14, 15, 17, 18, T3)
    c.rect(2, 20, 4, 20, T4); c.rect(27, 20, 29, 20, T4)
    c.vl(29, 14, 19, T3)
    # apple
    c.rect(5, 5, 8, 8, R1); c.px(5, 5, O1); c.px(6, 6, W1); c.hl(6, 8, 8, R2); c.vl(8, 6, 8, R2)
    c.px(6, 4, T4); c.px(7, 4, G2); c.px(8, 3, G2)
    # papper och penna
    c.rect(12, 8, 16, 10, W1); c.hl(13, 15, 9, W3); c.px(17, 9, B3); c.px(18, 10, B3)
    # bokhog
    c.rect(20, 7, 28, 9, B3); c.hl(21, 28, 8, W1); c.px(20, 8, B4)
    c.rect(21, 4, 28, 6, R1); c.hl(22, 28, 5, W1); c.px(21, 5, R2)
    c.rect(20, 1, 26, 3, G3); c.hl(21, 26, 2, W1); c.px(20, 2, G4)
    c.outline()
    return c


@obj(2, 0, wall=True)
def blackboard():
    c = C(32, 16)
    c.rect(1, 1, 30, 12, T2); c.hl(1, 30, 1, T1); c.vl(1, 1, 12, T1); c.hl(2, 30, 12, T3)
    c.rect(3, 3, 28, 10, CH1); c.hl(3, 28, 3, CH2); c.vl(3, 3, 10, CH2)
    text(c, 5, 5, 'ABC', W1)
    text(c, 18, 5, '1+2', '#cfe3d4')
    c.pts([(15, 4), (14, 5), (16, 5), (15, 6)], PK)
    c.hl(18, 27, 4, CH1)
    c.pts([(25, 4), (26, 4)], Y1)
    c.rect(4, 13, 27, 14, T3); c.hl(4, 27, 13, T1)
    c.hl(8, 9, 13, W1); c.px(12, 13, PK); c.rect(20, 13, 23, 13, W4); c.hl(20, 23, 12, B3)
    c.outline()
    return c


@obj(1, 1)
def globe():
    c = C(16, 22)
    # pall
    c.rect(3, 14, 12, 16, T1); c.hl(3, 12, 14, FL1); c.hl(3, 12, 16, T2)
    c.rect(4, 17, 5, 20, T3); c.rect(10, 17, 11, 20, T3); c.hl(6, 9, 18, T3)
    # fot
    c.rect(7, 11, 8, 12, Y2); c.rect(5, 13, 10, 13, Y2); c.px(5, 13, Y1)
    c.outline()
    g = C(16, 22)
    g.ell(3, 1, 12, 10, B2)
    g.pts([(5, 2), (6, 2), (4, 3), (5, 3), (4, 4)], B1)
    g.pts([(7, 3), (8, 3), (9, 3), (8, 4), (9, 4), (10, 4), (9, 5), (10, 5), (9, 6), (5, 5), (6, 5), (5, 6), (6, 6), (7, 6),
           (6, 7), (7, 7), (6, 8), (10, 8), (11, 7)], G2)
    g.pts([(7, 3), (5, 5)], G1)
    g.pts([(12, 5), (12, 6), (11, 8), (11, 9), (10, 9), (9, 10), (8, 10), (7, 10)], B3)
    g.pts([(10, 8)], G3)
    g.outline()
    g.pts([(13, 2), (14, 4), (14, 5), (14, 6), (14, 7), (13, 9), (12, 11)], Y2)
    g.px(8, 0, Y2)
    c.blit(g)
    return c


@obj(1, 1)
def shelf_low():
    c = C(16, 20); r = random.Random(11)
    c.rect(1, 3, 14, 5, T1); c.hl(1, 14, 3, FL1)
    c.rect(1, 6, 14, 18, T2); c.vl(1, 6, 18, T1); c.vl(14, 6, 18, T3)
    c.rect(2, 7, 13, 11, T4); c.rect(2, 13, 13, 17, T4); c.hl(2, 13, 12, T1)
    books(c, 2, 13, 11, 4, r); books(c, 2, 12, 17, 4, r)
    # liggande bok och liten kruka pa toppen
    c.rect(3, 2, 7, 3, R1); c.hl(4, 7, 3, W1)
    c.rect(10, 2, 12, 3, SK3); c.pts([(10, 1), (11, 1), (12, 1)], G2); c.px(12, 1, G3)
    c.outline()
    c.pts([(10, 0), (12, 0)], G2)
    return c


# =============== SKOLSKOTERSKAN ===============
@obj(1, 2)
def nurse_bed():
    c = C(16, 32)
    # huvudgavel
    c.rect(2, 1, 13, 4, W2); c.hl(2, 13, 1, W1); c.rect(4, 3, 11, 4, W4)
    # madrass
    c.rect(2, 5, 13, 25, TQ1); c.vl(13, 5, 25, TQ2); c.vl(2, 5, 25, '#a9e6da')
    c.rect(4, 6, 11, 10, W1); c.hl(4, 11, 10, W2); c.vl(11, 7, 10, W2); c.px(4, 6, TQ1); c.px(11, 6, TQ1)
    # pappersskydd
    c.rect(4, 12, 11, 25, W1); c.vl(11, 12, 25, W2)
    for y in (16, 21):
        c.hl(5, 10, y, W2)
    c.rect(2, 26, 13, 27, TQ2); c.rect(4, 26, 11, 26, W2)
    c.rect(2, 28, 13, 28, W3)
    c.rect(2, 29, 3, 30, W4); c.rect(12, 29, 13, 30, W4)
    c.outline()
    return c


@obj(1, 1)
def med_cabinet():
    c = C(16, 26)
    c.rect(1, 1, 14, 2, W1)
    c.rect(1, 3, 14, 22, W2); c.vl(1, 3, 22, W1); c.vl(14, 3, 22, W3)
    c.hl(1, 14, 3, W3)
    c.rect(3, 5, 12, 13, W1); c.frame(2, 4, 13, 14, W3)
    c.rect(7, 6, 8, 12, TQ2); c.rect(4, 8, 11, 10, TQ2); c.hl(4, 11, 10, TQ3); c.vl(8, 11, 12, TQ3); c.px(8, 6, TQ3); c.px(8, 7, TQ3)
    c.frame(2, 16, 13, 18, W3); c.hl(6, 9, 17, W4)
    c.frame(2, 19, 13, 21, W3); c.hl(6, 9, 20, W4)
    c.rect(2, 23, 3, 24, W4); c.rect(12, 23, 13, 24, W4)
    c.outline()
    return c


@obj(1, 1)
def sink():
    c = C(16, 20)
    m = C(16, 20)
    m.ell(4, 1, 11, 7, TQ2); m.pts([(5, 2), (6, 1), (7, 1), (4, 3)], TQ1)
    m.ell(5, 2, 10, 6, '#c6e8f8'); m.pts([(9, 5), (10, 4), (8, 6), (7, 6)], B1)
    m.pts([(6, 4), (7, 3)], W1)
    m.outline(); c.blit(m)
    b = C(16, 20)
    b.pts([(9, 9), (10, 9), (10, 10), (8, 9)], W4); b.px(9, 9, W2)
    b.rect(2, 11, 13, 14, W1); b.hl(2, 13, 14, W3); b.vl(13, 11, 14, W2)
    b.rect(4, 11, 11, 12, B1); b.hl(4, 11, 11, W4); b.px(8, 12, B2); b.px(6, 12, W1)
    b.rect(6, 15, 9, 18, W2); b.vl(9, 15, 18, W3); b.vl(6, 15, 18, W1)
    b.outline(); c.blit(b)
    return c


@obj(1, 0, wall=True)
def eye_chart():
    c = C(16, 16)
    c.rect(3, 1, 12, 14, W1); c.vl(12, 1, 14, W2); c.hl(3, 12, 14, W2)
    c.art(6, 2, ["###", "#..", "##.", "#..", "###"], {'#': OUT})
    for x in (4, 7, 10):
        c.rect(x, 8, x + 1, 9, OUT2)
    c.px(5, 8, W1); c.px(8, 9, W1); c.px(10, 8, W1)
    c.hl(4, 11, 11, R1)
    for x in (4, 6, 8, 10):
        c.px(x, 12, W5)
    for x in (4, 5, 7, 9, 10, 11):
        c.px(x, 13, W4)
    c.outline()
    c.px(7, 0, R1); c.px(8, 0, R1)
    return c


# =============== REKTORN ===============
@obj(2, 1)
def principal_desk():
    c = C(32, 24)
    c.rect(1, 9, 30, 13, T3); c.hl(1, 30, 9, T2); c.vl(1, 9, 13, T2)
    c.rect(9, 10, 22, 12, G3); c.hl(9, 22, 10, G2)
    c.rect(1, 14, 30, 15, T4)
    c.rect(2, 16, 29, 21, T3); c.vl(29, 16, 21, T4); c.vl(2, 16, 21, T2)
    c.frame(4, 17, 12, 20, T4); c.hl(5, 11, 18, T2)
    c.frame(19, 17, 27, 20, T4); c.hl(20, 26, 18, T2)
    c.rect(15, 18, 16, 19, Y1); c.px(16, 19, Y2); c.px(8, 19, Y1); c.px(23, 19, Y1)
    c.rect(2, 22, 4, 22, T4); c.rect(27, 22, 29, 22, T4)
    # namnskylt
    c.rect(12, 11, 19, 13, Y2); c.hl(12, 19, 11, Y1); c.pts([(13, 12), (14, 12), (16, 12), (17, 12), (18, 12)], T4)
    c.outline()
    it = C(32, 24)
    # lampa
    it.rect(3, 3, 9, 5, G2); it.hl(4, 8, 2, G1); it.px(3, 3, G1); it.hl(3, 9, 5, G3)
    it.hl(4, 8, 6, Y1)
    it.rect(6, 7, 6, 8, Y2); it.rect(4, 9, 8, 9, Y2); it.px(4, 9, Y1)
    # pokal
    it.rect(23, 2, 27, 4, Y1); it.px(23, 2, W1); it.vl(27, 2, 4, Y2)
    it.pts([(22, 2), (28, 2), (22, 3), (28, 3)], Y2)
    it.rect(24, 5, 26, 5, Y2); it.px(25, 6, Y2); it.rect(24, 7, 26, 7, Y2); it.rect(23, 8, 27, 9, T4); it.hl(23, 27, 8, T2)
    it.outline()
    c.blit(it)
    return c


@obj(1, 1)
def trophy_case():
    c = C(16, 28)
    c.rect(1, 1, 14, 2, T2); c.hl(1, 14, 1, T1)
    c.rect(1, 3, 14, 26, T3); c.vl(1, 3, 26, T2); c.vl(14, 3, 26, T4)
    c.rect(3, 4, 12, 18, B1); c.hl(3, 12, 4, B2); c.vl(3, 4, 18, '#c6e8f8')
    c.hl(3, 12, 9, T2); c.hl(3, 12, 14, T2)
    # hylla 1: stor pokal
    c.rect(6, 5, 9, 6, Y1); c.pts([(5, 5), (10, 5)], Y2); c.hl(7, 8, 7, Y2); c.hl(6, 9, 8, Y2); c.px(6, 5, W1)
    # hylla 2
    c.rect(4, 11, 5, 12, Y1); c.hl(4, 5, 13, Y2); c.px(4, 10, Y2)
    c.rect(9, 11, 11, 12, W2); c.hl(9, 11, 13, W4); c.px(10, 10, W2); c.px(9, 11, W1)
    # hylla 3: medalj och skold
    c.pts([(4, 15), (6, 15)], R1); c.px(5, 16, R1); c.rect(4, 17, 6, 18, Y1); c.px(6, 18, Y2)
    c.rect(9, 15, 11, 17, T2); c.px(10, 18, T2); c.px(10, 16, Y1)
    # glans
    c.pts([(11, 5), (12, 6), (11, 10), (12, 11)], W1)
    c.frame(3, 20, 7, 25, T4); c.frame(8, 20, 12, 25, T4); c.px(6, 22, Y1); c.px(9, 22, Y1)
    c.outline()
    return c


@obj(1, 1)
def flag_stand():
    c = C(16, 28)
    c.vl(3, 2, 24, Y2); c.hl(3, 14, 2, Y2); c.px(3, 1, Y1); c.px(2, 2, Y1); c.px(14, 2, Y1)
    c.hl(2, 5, 25, Y2); c.hl(1, 6, 26, Y2); c.px(1, 26, Y1); c.px(2, 25, Y1); c.hl(4, 6, 26, T3)
    c.outline()
    f = C(16, 28)
    f.rect(5, 3, 14, 14, B3); f.vl(14, 3, 14, B4); f.vl(5, 3, 14, B2)
    f.pts([(5, 15), (6, 15), (7, 15), (8, 15), (11, 15), (12, 15), (13, 15), (14, 15), (5, 16), (6, 16), (13, 16), (14, 16)], B3)
    f.pts([(14, 15), (14, 16)], B4)
    f.art(6, 4, [
        ".y....y.",
        ".yyyyyy.",
        ".woyywo.",
        ".yyOOyy.",
        "..yyyy..",
        "........",
        ".www.www",
        ".wwwrwww",
        "..ww.ww.",
    ], {'y': Y1, 'w': W1, 'o': OUT, 'O': O1, 'r': R1})
    f.hl(6, 13, 13, Y1)
    f.outline()
    c.blit(f)
    c.hl(4, 14, 2, Y2); c.px(14, 2, Y1)
    return c


@obj(1, 0, wall=True)
def diploma():
    c = C(16, 16)
    c.rect(1, 2, 14, 13, T2); c.hl(1, 14, 2, T1); c.vl(1, 2, 13, T1); c.hl(2, 14, 13, T3); c.vl(14, 3, 13, T3)
    c.rect(3, 4, 12, 11, W1)
    c.hl(5, 10, 5, B3); c.hl(4, 11, 7, W4); c.hl(4, 8, 9, W4)
    c.rect(10, 9, 11, 10, R1); c.px(10, 11, R2); c.px(11, 11, R1); c.px(10, 9, Y1)
    c.outline()
    return c


# =============== SKOLPSYKOLOGEN ===============
@obj(2, 1)
def couch():
    c = C(32, 20)
    sofa(c, 32, PU1, PU0, PU2)
    pillow(c, 6, 6, Y1, Y2); pillow(c, 21, 6, TQ1, TQ2)
    c.outline()
    return c


@obj(1, 1)
def armchair():
    c = C(16, 20)
    sofa(c, 16, PU1, PU0, PU2, n=1)
    c.rect(6, 7, 9, 10, Y1); c.hl(7, 9, 10, Y2); c.vl(9, 8, 10, Y2); c.px(7, 8, W1)
    c.outline()
    return c


@obj(1, 1)
def floor_lamp():
    c = C(16, 28)
    c.rect(5, 1, 10, 2, Y1); c.rect(4, 3, 11, 5, Y1); c.rect(3, 6, 12, 8, Y1)
    c.pts([(5, 2), (4, 4), (4, 5), (3, 7), (5, 3), (4, 6)], W1)
    c.pts([(10, 1), (10, 2), (11, 3), (11, 4), (11, 5), (12, 6), (12, 7), (12, 8), (11, 6), (11, 7)], Y2)
    c.hl(3, 12, 8, Y2); c.hl(5, 9, 1, YH)
    c.rect(7, 9, 8, 9, W1)
    c.rect(7, 10, 8, 24, W4); c.vl(8, 10, 24, W5)
    c.hl(5, 10, 25, W4); c.hl(4, 11, 26, W5); c.px(5, 25, W3)
    c.outline()
    return c


@obj(1, 0, wall=True)
def painting_calm():
    c = C(16, 16)
    c.rect(1, 2, 14, 13, Y2); c.hl(1, 14, 2, Y1); c.vl(1, 2, 13, Y1); c.hl(2, 14, 13, T2); c.vl(14, 3, 13, T2)
    c.rect(3, 4, 12, 7, B1); c.rect(3, 8, 12, 9, B2); c.rect(3, 10, 12, 11, B3)
    c.pts([(10, 5), (11, 5), (10, 4), (11, 4)], Y1)
    c.pts([(4, 5), (5, 5), (6, 5), (5, 4), (6, 6), (7, 6), (8, 6), (7, 5)], W1)
    c.pts([(4, 9), (5, 9), (9, 8), (10, 8), (7, 10), (8, 10), (11, 11)], W1)
    c.outline()
    return c


# =============== KURATORN ===============
@obj(2, 1)
def round_table():
    c = C(32, 24)
    chair_side(c, 1, 6, Y1, YH)
    chair_side(c, 23, 6, Y1, YH, flip=True)
    t = C(32, 24)
    t.ell(7, 9, 24, 17, T2)
    t.ell(7, 7, 24, 15, T1)
    t.pts([(10, 9), (11, 8), (12, 8), (13, 8), (9, 10)], FL1)
    t.rect(15, 18, 16, 20, T3); t.rect(12, 21, 19, 21, T3); t.hl(13, 18, 20, T3)
    # tekanna
    t.rect(14, 6, 17, 9, TQ2); t.hl(14, 17, 6, TQ1); t.px(15, 5, TQ2); t.px(16, 5, TQ2); t.px(18, 7, TQ2); t.px(13, 7, TQ2); t.px(13, 8, TQ2)
    t.vl(17, 7, 9, TQ3)
    # koppar
    t.rect(9, 10, 11, 11, W1); t.hl(9, 11, 10, SK3); t.hl(9, 11, 12, W2)
    t.rect(20, 11, 22, 12, W1); t.hl(20, 22, 11, SK3); t.hl(20, 22, 13, W2)
    t.pts([(13, 13), (14, 13)], PK); t.px(15, 13, W1)  # kaka
    t.outline()
    c.blit(t)
    return c


@obj(1, 1)
def beanbag():
    c = C(16, 16)
    c.ell(1, 5, 14, 14, B2)
    c.ell(3, 2, 12, 9, B2)
    c.rect(3, 13, 12, 14, B3)
    c.pts([(13, 9), (13, 10), (13, 11), (12, 12), (12, 13), (11, 13), (14, 9), (14, 10), (12, 11), (11, 12), (13, 12)], B3)
    c.pts([(5, 3), (6, 3), (4, 4), (4, 5), (5, 4), (2, 8), (2, 9), (3, 7)], B1)
    # sittgropen
    c.ell(5, 5, 11, 9, B3); c.hl(6, 10, 5, B4); c.px(5, 6, B4); c.px(11, 6, B4)
    c.pts([(6, 10), (7, 10), (8, 10), (9, 10)], B1)
    c.outline()
    return c


@obj(1, 1)
def toy_shelf():
    c = C(16, 24)
    c.rect(1, 8, 14, 9, T1); c.hl(1, 14, 8, FL1)
    c.rect(1, 10, 14, 22, T2); c.vl(1, 10, 22, T1); c.vl(14, 10, 22, T3)
    c.rect(2, 11, 13, 15, T4); c.rect(2, 17, 13, 21, T4); c.hl(2, 13, 16, T1)
    # spel
    c.rect(3, 14, 8, 15, R1); c.hl(4, 6, 14, W1); c.rect(3, 12, 7, 13, B2); c.px(4, 12, Y1); c.px(5, 12, W1)
    c.rect(10, 13, 12, 15, Y1); c.px(10, 13, W1); c.px(12, 15, O1); c.px(11, 14, O1)
    # kanin och klossar
    c.rect(3, 19, 5, 21, PK); c.px(3, 18, PK); c.px(5, 18, PK); c.px(3, 17, PK); c.px(5, 17, PK); c.px(4, 20, W1); c.px(3, 19, OUT); c.px(5, 19, OUT)
    c.rect(8, 20, 9, 21, G2); c.rect(10, 20, 11, 21, B2); c.rect(9, 18, 10, 19, R1); c.px(12, 21, Y1); c.px(12, 20, Y1)
    c.outline()
    b = C(16, 24)
    # nalle
    b.rect(5, 2, 10, 5, T2); b.px(5, 1, T2); b.px(10, 1, T2); b.px(4, 2, T2); b.px(11, 2, T2)
    b.rect(5, 6, 10, 8, T2); b.rect(7, 6, 8, 7, T1); b.px(4, 7, T2); b.px(11, 7, T2); b.px(4, 8, T2); b.px(11, 8, T2)
    b.px(6, 3, OUT); b.px(9, 3, OUT); b.px(7, 4, OUT2); b.px(8, 4, FL1); b.px(5, 2, T1)
    b.px(8, 5, FL1); b.px(7, 5, FL1)
    b.outline()
    c.blit(b)
    return c


# =============== LABBET ===============
def _lab(frame):
    c = C(32, 24)
    c.rect(1, 11, 30, 13, W2); c.hl(1, 30, 11, W1); c.hl(1, 30, 14, W3)
    c.rect(2, 15, 29, 21, W4); c.vl(2, 15, 21, W3); c.vl(29, 15, 21, W5)
    c.vl(10, 16, 21, W5); c.vl(21, 16, 21, W5); c.hl(3, 28, 15, W5)
    c.pts([(8, 18), (12, 18), (19, 18), (23, 18)], TQ1); c.pts([(8, 19), (12, 19), (19, 19), (23, 19)], TQ2)
    c.rect(3, 22, 28, 22, W5)
    c.outline()
    it = C(32, 24)
    # E-kolv med gron vatska
    it.rect(6, 3, 8, 5, B1); it.hl(5, 9, 3, W1)
    it.hl(6, 8, 6, B1); it.rect(5, 7, 9, 8, B1); it.rect(4, 9, 10, 11, G2)
    it.hl(5, 9, 8, G1)
    it.px(5, 7, W1); it.px(6, 4, W1); it.px(10, 10, G3); it.hl(5, 10, 11, G3)
    # provrorsstall
    for i, col in enumerate((PK, B2, Y1)):
        x = 14 + i * 2
        it.vl(x, 5, 6, B1); it.vl(x, 7, 10, col)
    it.rect(13, 9, 19, 9, T2); it.rect(13, 11, 19, 12, T2); it.hl(13, 19, 11, T1)
    # rundkolv pa brannare
    it.rect(24, 2, 26, 4, B1); it.hl(23, 27, 2, W1)
    it.ell(22, 5, 28, 10, B1); it.rect(22, 8, 28, 9, PU1); it.hl(23, 27, 10, PU2); it.hl(23, 27, 7, PU1)
    it.px(23, 6, W1); it.px(28, 8, PU2); it.px(28, 9, PU2)
    it.rect(23, 11, 27, 12, W5); it.hl(23, 27, 11, W4)
    if frame == 0:
        it.pts([(6, 9), (8, 10)], G1); it.px(7, 7, G1); it.pts([(24, 8), (26, 9)], PK); it.px(25, 6, PK)
        it.px(24, 7, PK)
    else:
        it.pts([(8, 9), (6, 10)], G1); it.px(7, 5, G1); it.pts([(26, 8), (24, 9)], PK); it.px(25, 4, PK)
        it.px(26, 7, PK); it.px(16, 6, W1)
    it.outline()
    if frame == 0:
        it.px(7, 1, G1); it.px(25, 0, PU1)
    else:
        it.px(8, 0, G1); it.px(7, 1, None); it.px(26, 0, PU1)
    c.blit(it)
    return c


@obj(2, 1, frames=['lab_bench', 'lab_bench_2'])
def lab_bench():
    return _lab(0)


def lab_bench_2():
    return _lab(1)


@obj(1, 1)
def computer_desk():
    c = C(16, 24)
    c.rect(1, 12, 14, 15, T1); c.hl(1, 14, 12, FL1); c.hl(1, 14, 16, T2)
    c.rect(1, 17, 2, 22, T2); c.rect(13, 17, 14, 22, T2); c.rect(3, 17, 12, 19, T3); c.vl(14, 17, 22, T3)
    c.rect(4, 13, 11, 14, W2); c.pts([(5, 13), (7, 13), (9, 13), (6, 14), (8, 14), (10, 14)], W4)
    c.px(13, 14, W3); c.px(13, 13, W2)
    c.outline()
    m = C(16, 24)
    m.rect(2, 1, 13, 10, W2); m.hl(2, 13, 1, W1); m.vl(2, 1, 10, W1); m.vl(13, 2, 10, W3); m.hl(3, 13, 10, W3)
    m.rect(4, 3, 11, 8, CH2); m.hl(5, 8, 4, G2); m.hl(5, 6, 6, G2); m.px(8, 6, G1)
    m.px(11, 3, CH1); m.px(4, 8, CH1)
    m.px(12, 9, G2); m.px(10, 9, W4)
    m.rect(5, 11, 10, 11, W3)
    m.outline()
    c.blit(m)
    return c


@obj(2, 0, wall=True)
def whiteboard():
    c = C(32, 16)
    c.rect(1, 1, 30, 12, W3); c.hl(1, 30, 1, W2); c.vl(1, 1, 12, W2); c.hl(2, 30, 12, W4); c.vl(30, 2, 12, W4)
    c.rect(3, 3, 28, 10, W1)
    text(c, 4, 5, 'E=mc', B3); c.px(20, 4, B3); c.px(20, 3, B3); c.px(19, 3, B3)
    c.line(23, 9, 27, 9, OUT2); c.line(23, 9, 23, 4, OUT2)
    c.pts([(24, 8), (25, 7), (26, 5), (27, 4), (26, 6)], R1)
    c.rect(5, 13, 26, 14, W4); c.hl(5, 26, 13, W2)
    c.hl(8, 9, 13, R1); c.hl(12, 13, 13, B3); c.hl(16, 17, 13, G3)
    c.outline()
    return c


@obj(1, 1)
def bookstack():
    c = C(16, 18)
    def bk(x0, x1, y, col, dk):
        c.rect(x0, y, x1, y + 2, col); c.hl(x0 + 2, x1, y + 1, W1); c.hl(x0, x1, y + 2, dk); c.px(x1, y + 1, W2)
    bk(2, 13, 14, B3, B4); bk(3, 14, 11, R1, R2); bk(2, 12, 8, G2, G3); bk(4, 13, 5, Y1, Y2); bk(3, 11, 2, PU1, PU2)
    c.px(5, 5, R1); c.px(5, 6, R1)
    c.outline()
    return c


# =============== PERSONALRUMMET ===============
@obj(2, 1)
def sofa_staff():
    c = C(32, 20)
    sofa(c, 32, G3, G2, G4)
    DK = '#357a40'
    # lappar och slitage
    c.rect(8, 4, 11, 7, Y2); c.pts([(8, 4), (11, 4), (8, 7), (11, 7)], T4); c.px(9, 5, Y1)
    c.pts([(22, 11), (23, 11), (23, 12)], DK); c.pts([(19, 5), (20, 6), (19, 7)], G4)
    c.px(20, 5, W1)
    c.rect(20, 14, 22, 15, R1); c.pts([(20, 14), (22, 15)], T4)
    c.pts([(6, 11), (7, 11), (8, 12), (12, 12), (13, 11)], DK)
    pillow(c, 22, 6, R1, R2); c.px(24, 8, W1); c.px(23, 9, W1)
    c.outline()
    return c


@obj(1, 1)
def coffee_machine():
    c = C(16, 26)
    c.rect(1, 12, 14, 14, W2); c.hl(1, 14, 12, W1); c.hl(1, 14, 15, W4)
    c.rect(1, 16, 14, 23, T2); c.vl(1, 16, 23, T1); c.vl(14, 16, 23, T3)
    c.frame(3, 17, 12, 22, T3); c.px(11, 19, Y1); c.px(11, 20, Y2)
    c.rect(2, 24, 13, 24, T4)
    c.outline()
    m = C(16, 26)
    m.rect(3, 2, 10, 12, W5); m.vl(3, 2, 12, W4); m.rect(3, 2, 10, 4, R1); m.hl(3, 10, 2, O1)
    m.px(9, 3, Y1); m.px(5, 3, W1); m.px(6, 3, W1)
    m.rect(4, 6, 9, 11, OUT2)
    m.rect(5, 7, 8, 11, B1); m.rect(5, 9, 8, 11, T4); m.px(5, 7, W1); m.hl(5, 8, 9, T3); m.px(9, 8, W3); m.px(9, 9, W3)
    m.rect(3, 12, 10, 12, W4)
    # mugg
    m.rect(12, 10, 13, 12, W1); m.px(12, 11, B2); m.px(13, 11, B2)
    m.outline()
    c.blit(m)
    return c


@obj(1, 1)
def fridge():
    c = C(16, 30)
    c.rect(1, 1, 14, 2, W1)
    c.rect(1, 3, 14, 26, W1); c.hl(1, 14, 3, W2); c.vl(14, 3, 26, W3); c.vl(13, 4, 26, W2)
    c.hl(1, 14, 10, W3); c.hl(1, 14, 11, W2)
    c.vl(12, 5, 8, W4); c.vl(12, 13, 18, W4)
    c.rect(1, 25, 14, 26, W3); c.hl(3, 6, 26, W4)
    c.rect(3, 5, 5, 7, G1); c.px(4, 5, R1)
    c.rect(3, 13, 5, 15, Y1); c.px(4, 14, T4); c.px(4, 13, B3)
    c.rect(7, 14, 9, 17, PK); c.px(8, 14, G3); c.px(8, 16, R2)
    c.rect(3, 18, 8, 22, B1); c.px(4, 19, Y1); c.hl(3, 8, 22, G2); c.px(6, 21, R1); c.px(6, 20, R1); c.px(5, 18, R1)
    c.px(8, 6, B3); c.px(9, 7, Y1)
    c.rect(2, 27, 3, 27, W5); c.rect(12, 27, 13, 27, W5)
    c.outline()
    return c


@obj(2, 1)
def staff_table():
    c = C(32, 22)
    t = C(32, 22)
    t.rect(2, 6, 29, 10, T1); t.hl(2, 29, 6, FL1); t.vl(2, 6, 10, FL1)
    t.rect(2, 11, 29, 12, T2); t.hl(2, 29, 12, T3)
    t.rect(3, 13, 4, 18, T3); t.rect(27, 13, 28, 18, T3)
    # kakburk
    t.rect(13, 3, 18, 8, B1); t.vl(13, 3, 8, W1); t.vl(18, 4, 8, B2)
    t.pts([(14, 6), (15, 5), (16, 7), (17, 6), (15, 7), (14, 8), (16, 8), (17, 8), (16, 5)], T2); t.pts([(15, 7), (17, 8)], T3)
    t.rect(13, 2, 18, 2, R1); t.rect(15, 1, 16, 1, R1); t.px(13, 2, O1)
    # mugg, tallrik
    t.rect(7, 6, 8, 8, W1); t.px(7, 7, R1); t.px(8, 7, R1); t.px(9, 7, W1)
    t.rect(22, 8, 26, 9, W1); t.hl(22, 26, 9, W2); t.px(23, 8, T2); t.px(24, 8, T2)
    t.outline()
    c.blit(t)
    chair_back(c, 5, 11, TQ2, TQ1, TQ3)
    chair_back(c, 19, 11, TQ2, TQ1, TQ3)
    return c


# =============== TOALETT ===============
@obj(1, 1)
def toilet_stall():
    c = C(16, 28)
    c.rect(1, 1, 14, 2, W1); c.hl(1, 14, 2, W2)
    c.rect(1, 3, 2, 25, W2); c.vl(1, 3, 25, W1); c.rect(13, 3, 14, 25, W2); c.vl(14, 3, 25, W3)
    c.rect(3, 3, 12, 4, W3)
    c.rect(3, 5, 12, 22, OUT2)
    # toastol i glipan
    c.rect(11, 14, 12, 17, W1); c.rect(10, 18, 12, 21, W2); c.hl(10, 12, 18, W1); c.px(12, 15, W3)
    # dorren
    c.rect(3, 5, 9, 22, Y1); c.vl(3, 5, 22, YH); c.vl(9, 5, 22, Y2); c.hl(3, 9, 22, Y2); c.hl(4, 8, 5, YH)
    c.frame(4, 7, 8, 12, Y2); c.frame(4, 15, 8, 20, Y2)
    c.rect(7, 13, 8, 14, W2); c.px(7, 13, G2); c.px(8, 14, W4)
    c.rect(1, 26, 2, 26, W4); c.rect(13, 26, 14, 26, W4)
    c.outline()
    return c


# =============== MATSALEN ===============
@obj(2, 1)
def cafe_table():
    c = C(32, 22)
    b = C(32, 22)
    b.rect(3, 2, 28, 4, T1); b.hl(3, 28, 2, FL1); b.hl(3, 28, 5, T2)
    b.outline(); c.blit(b)
    t = C(32, 22)
    t.rect(1, 6, 30, 12, W2); t.hl(1, 30, 6, W1); t.vl(1, 6, 12, W1)
    t.rect(1, 13, 30, 14, T2); t.hl(1, 30, 14, T3)
    t.rect(3, 15, 4, 17, W5); t.rect(27, 15, 28, 17, W5)
    # brickor
    t.rect(4, 7, 11, 11, TQ2); t.hl(4, 11, 7, TQ1); t.rect(5, 8, 8, 10, W1); t.px(6, 9, Y2); t.px(7, 9, G2); t.px(6, 8, R1)
    t.rect(10, 8, 10, 9, B1)
    t.rect(19, 8, 26, 12, O1); t.hl(19, 26, 8, '#f6a55c'); t.rect(20, 9, 23, 11, W1); t.px(21, 10, G2); t.px(22, 10, T3); t.px(22, 9, Y2)
    t.rect(25, 9, 25, 10, W1)
    # mjolkpaket
    t.rect(14, 5, 16, 9, W1); t.rect(14, 7, 16, 8, B2); t.hl(14, 16, 4, W2); t.vl(16, 5, 9, W2); t.px(16, 7, B3); t.px(16, 8, B3)
    t.outline(); c.blit(t)
    f = C(32, 22)
    f.rect(3, 15, 28, 17, T1); f.hl(3, 28, 15, FL1); f.hl(3, 28, 18, T2)
    f.rect(4, 19, 5, 20, W5); f.rect(26, 19, 27, 20, W5)
    f.outline(); c.blit(f)
    return c


@obj(2, 1)
def food_counter():
    c = C(32, 26)
    c.rect(1, 9, 30, 13, W2); c.hl(1, 30, 9, W1)
    foods = [(Y2, Y1, O1), (G2, G1, G3), (R1, O1, T3)]
    for i, (a, b, d) in enumerate(foods):
        x0 = 2 + i * 10
        c.frame(x0, 9, x0 + 7, 13, W4)
        c.rect(x0 + 1, 10, x0 + 6, 12, a)
        c.pts([(x0 + 2, 10), (x0 + 5, 11), (x0 + 3, 12)], b); c.pts([(x0 + 4, 10), (x0 + 1, 12), (x0 + 6, 12)], d)
    # brickbana
    c.rect(1, 14, 30, 14, W3); c.hl(1, 30, 15, W1); c.hl(1, 30, 16, W4)
    c.rect(2, 17, 29, 23, W3); c.vl(2, 17, 23, W2); c.vl(29, 17, 23, W4)
    c.rect(2, 19, 29, 20, R1); c.hl(2, 29, 20, R2)
    c.hl(4, 9, 22, W2); c.hl(22, 27, 22, W2)
    c.rect(3, 24, 28, 24, W5)
    c.outline()
    g = C(32, 26)
    g.rect(2, 2, 29, 2, W2); g.rect(2, 3, 29, 7, B1); g.hl(2, 29, 7, B2)
    g.vl(2, 2, 8, W3); g.vl(29, 2, 8, W4); g.vl(15, 2, 8, W3); g.vl(16, 2, 8, W4)
    g.pts([(5, 5), (6, 4), (7, 3), (9, 5), (10, 4), (20, 5), (21, 4), (22, 3), (25, 6), (26, 5)], W1)
    g.outline()
    c.blit(g)
    return c


# =============== BIBLIOTEK ===============
@obj(1, 1)
def bookshelf_tall():
    c = C(16, 30); r = random.Random(4)
    c.rect(1, 1, 14, 2, T2); c.hl(1, 14, 1, T1)
    c.rect(1, 3, 14, 28, T3); c.vl(1, 3, 28, T2); c.vl(14, 3, 28, T4)
    for y0 in (4, 10, 16, 22):
        c.rect(2, y0, 13, y0 + 4, T4)
        books(c, 2, 13, y0 + 4, 4, r)
        c.hl(2, 13, y0 + 5, T2)
    c.hl(1, 14, 28, T4)
    c.outline()
    return c


@obj(2, 1)
def reading_table():
    c = C(32, 20)
    c.rect(1, 7, 30, 11, T1); c.hl(1, 30, 7, FL1); c.vl(1, 7, 11, FL1)
    c.rect(1, 12, 30, 13, T2); c.hl(1, 30, 13, T3)
    c.rect(2, 14, 4, 18, T3); c.rect(27, 14, 29, 18, T3); c.vl(2, 14, 18, T2); c.vl(27, 14, 18, T2)
    c.hl(5, 26, 16, T3)
    # uppslagen bok
    c.rect(4, 8, 11, 10, W1); c.vl(7, 8, 10, W3); c.hl(4, 11, 11, B3); c.pts([(5, 9), (6, 9), (9, 9), (10, 9), (9, 8)], W4)
    # bokhog
    c.rect(22, 8, 28, 10, R1); c.hl(23, 28, 9, W1); c.hl(22, 28, 10, R2)
    c.rect(23, 5, 28, 7, B2); c.hl(24, 28, 6, W1); c.hl(23, 28, 7, B3)
    c.outline()
    l = C(32, 20)
    l.rect(12, 2, 19, 4, G2); l.hl(13, 18, 1, G1); l.px(12, 2, G1); l.hl(12, 19, 4, G3)
    l.hl(13, 18, 5, Y1)
    l.rect(15, 6, 16, 7, Y2); l.rect(13, 8, 18, 9, Y2); l.hl(13, 18, 8, Y1)
    l.outline()
    c.blit(l)
    return c


# =============== KORRIDOR OCH ENTRE ===============
def _locker(hi, mid, dk):
    c = C(16, 28)
    c.rect(1, 1, 14, 2, hi)
    c.rect(1, 3, 14, 25, mid); c.hl(1, 14, 3, dk)
    c.vl(1, 4, 23, hi); c.vl(8, 4, 23, hi); c.vl(7, 4, 25, dk); c.vl(14, 4, 25, dk)
    for x0 in (2, 9):
        for y in (6, 8, 10):
            c.hl(x0 + 1, x0 + 3, y, dk)
        c.rect(x0 + 1, 13, x0 + 2, 13, W1)
        c.px(x0 + 4, 15, W2); c.px(x0 + 4, 16, W4)
    c.rect(1, 24, 14, 25, dk)
    c.rect(1, 26, 2, 26, W5); c.rect(13, 26, 14, 26, W5)
    c.outline()
    return c


@obj(1, 1)
def locker_red():
    return _locker(O1, R1, R2)


@obj(1, 1)
def locker_blue():
    return _locker(B1, B2, B3)


@obj(1, 1)
def locker_green():
    return _locker(G1, G2, G3)


@obj(1, 1)
def plant():
    c = C(16, 24)
    p = C(16, 24)
    p.rect(4, 16, 11, 17, SK2); p.hl(4, 11, 16, SK1); p.rect(5, 18, 10, 21, SK3); p.rect(6, 22, 9, 22, SK3)
    p.vl(10, 18, 21, SK4); p.px(9, 22, SK4); p.vl(5, 18, 20, SK2)
    p.outline(); c.blit(p)
    l = C(16, 24)
    l.vl(7, 9, 15, G4); l.vl(8, 11, 15, G4)
    lump(l, 1, 8, 7, 14)
    lump(l, 8, 7, 14, 13)
    lump(l, 3, 1, 9, 8)
    lump(l, 7, 3, 13, 9)
    lump(l, 4, 9, 11, 15)
    l.pts([(4, 11), (10, 9), (6, 4), (8, 12)], G4)
    l.outline(); c.blit(l)
    return c


@obj(2, 1)
def bench():
    c = C(32, 16)
    c.rect(2, 1, 29, 5, T1); c.hl(2, 29, 1, FL1); c.hl(2, 29, 3, T3); c.hl(2, 29, 5, T2)
    c.rect(4, 6, 5, 6, W5); c.rect(26, 6, 27, 6, W5)
    c.rect(1, 7, 30, 10, T1); c.hl(1, 30, 7, FL1); c.hl(1, 30, 9, T2); c.hl(1, 30, 11, T3)
    c.rect(3, 12, 4, 14, W5); c.rect(27, 12, 28, 14, W5); c.px(3, 12, W4); c.px(27, 12, W4)
    c.outline()
    return c


@obj(1, 1)
def vending():
    c = C(16, 30)
    c.rect(1, 1, 14, 2, B2); c.hl(1, 14, 1, B1)
    c.rect(1, 3, 14, 27, B3); c.vl(1, 3, 27, B2); c.vl(14, 3, 27, B4); c.hl(1, 14, 3, B4)
    c.rect(2, 5, 10, 20, OUT2)
    items = [[R1, Y1, G2], [O1, B1, PK], [TQ1, R1, Y1], [PU1, G1, O1]]
    for j, row in enumerate(items):
        y = 6 + j * 4
        for i, col in enumerate(row):
            c.rect(3 + i * 3, y, 4 + i * 3, y + 1, col); c.px(3 + i * 3, y, W1)
        c.hl(2, 10, y + 2, W4)
    c.rect(12, 5, 13, 6, CH2); c.px(12, 5, G1)
    c.pts([(12, 8), (13, 8), (12, 10), (13, 10), (12, 12), (13, 12)], W2)
    c.rect(12, 14, 13, 15, W4); c.px(12, 14, OUT); c.px(13, 17, Y1)
    c.rect(2, 21, 13, 22, Y1); c.hl(2, 13, 22, Y2)
    c.rect(3, 24, 10, 26, OUT2); c.hl(3, 10, 24, W4)
    c.rect(2, 28, 3, 28, W5); c.rect(12, 28, 13, 28, W5)
    c.outline()
    return c


@obj(1, 1)
def water_fountain():
    c = C(16, 20)
    c.rect(3, 9, 12, 17, W3); c.vl(3, 9, 17, W2); c.vl(12, 9, 17, W4)
    c.hl(5, 10, 12, W4); c.hl(5, 10, 14, W4); c.px(11, 10, B2)
    c.rect(4, 18, 11, 18, W5)
    c.rect(2, 6, 13, 8, W2); c.hl(2, 13, 6, W1); c.hl(2, 13, 8, W4)
    c.rect(4, 6, 11, 7, B1); c.hl(4, 11, 6, W4); c.px(10, 7, B2)
    c.rect(4, 4, 5, 5, W4); c.px(4, 4, W2)
    c.outline()
    c.pts([(6, 3), (7, 2), (8, 2), (9, 3), (9, 4)], B1); c.px(7, 2, W1); c.px(9, 5, B1)
    return c


@obj(1, 1)
def trash_bin():
    c = C(16, 16)
    c.rect(3, 6, 12, 13, G3); c.rect(4, 14, 11, 14, G3); c.vl(3, 6, 13, G2); c.vl(4, 7, 14, G2); c.vl(12, 6, 13, G4); c.vl(11, 7, 14, G4)
    c.hl(4, 11, 10, W1); c.hl(4, 11, 11, W3)
    c.rect(2, 4, 13, 5, G2); c.hl(2, 13, 4, G1); c.rect(4, 4, 11, 4, OUT2)
    c.rect(5, 2, 7, 4, W1); c.px(7, 3, W3); c.rect(8, 3, 10, 4, W2); c.px(9, 3, W1); c.px(6, 1, W1)
    c.outline()
    return c


@obj(2, 1)
def reception_desk():
    c = C(32, 24)
    c.rect(1, 8, 30, 11, T1); c.hl(1, 30, 8, FL1); c.hl(1, 30, 12, T3)
    c.rect(1, 13, 30, 21, T2); c.vl(1, 13, 21, T1); c.vl(30, 13, 21, T3)
    c.rect(3, 14, 28, 19, B3); c.hl(3, 28, 14, B2); c.hl(3, 28, 19, B4)
    c.ell(13, 14, 18, 19, W1); c.rect(15, 15, 16, 15, B3); c.rect(15, 17, 16, 18, B3)
    c.hl(4, 10, 16, B2); c.hl(21, 27, 16, B2)
    c.rect(2, 22, 29, 22, T4)
    c.rect(13, 9, 17, 10, W1); c.hl(14, 16, 10, W3)
    c.outline()
    it = C(32, 24)
    # ringklocka
    it.rect(6, 7, 8, 8, Y1); it.px(7, 6, Y1); it.hl(5, 9, 9, Y2); it.px(7, 5, Y2); it.px(6, 7, W1)
    # skarm bakifran
    it.rect(20, 2, 27, 7, W3); it.hl(20, 27, 2, W2); it.vl(27, 3, 7, W4); it.rect(22, 4, 25, 5, W4)
    it.rect(23, 8, 24, 8, W4); it.rect(22, 9, 25, 9, W4)
    # liten vaxt
    it.rect(10, 7, 12, 9, SK3); it.hl(10, 12, 7, SK2)
    it.pts([(10, 5), (11, 4), (12, 5), (11, 5), (11, 6), (10, 6), (12, 6), (13, 4), (9, 4), (11, 3)], G2); it.pts([(12, 6), (12, 5)], G3)
    it.outline()
    c.blit(it)
    return c


@obj(1, 0, wall=True)
def noticeboard():
    c = C(16, 16)
    c.rect(1, 2, 14, 13, T3); c.hl(1, 14, 2, T2); c.vl(1, 2, 13, T2)
    c.rect(2, 3, 13, 12, T1); c.pts([(7, 8), (12, 7), (3, 8), (7, 4), (12, 12)], T2)
    c.rect(3, 4, 6, 7, W1); c.hl(4, 5, 6, W4); c.px(4, 4, R1)
    c.rect(8, 4, 11, 6, Y1); c.px(9, 4, B3); c.hl(9, 10, 6, Y2)
    c.rect(8, 8, 12, 11, B1); c.px(10, 8, R1); c.hl(9, 11, 10, B2)
    c.rect(3, 9, 6, 11, PK); c.px(5, 9, G3)
    c.outline()
    return c


@obj(1, 0, wall=True)
def clock():
    c = C(16, 16)
    c.ell(2, 2, 12, 12, R1)
    c.ell(3, 3, 11, 11, W1)
    c.pts([(10, 9), (9, 10), (8, 11), (10, 8), (11, 7)], W2)
    c.pts([(7, 4), (10, 7), (7, 10), (4, 7)], W4)
    c.pts([(7, 7), (7, 6), (7, 5), (8, 7), (9, 8)], OUT)
    c.pts([(11, 11), (12, 9), (12, 8), (9, 12), (10, 12)], R2)
    c.px(4, 3, O1); c.px(3, 4, O1)
    c.outline()
    return c


# =============== UTOMHUS ===============
@obj(2, 2)
def tree():
    c = C(32, 40)
    t = C(32, 40)
    t.rect(13, 24, 18, 37, T3); t.vl(13, 24, 37, T2); t.vl(14, 28, 36, T2); t.vl(18, 24, 37, T4); t.vl(17, 30, 37, T4)
    t.pts([(12, 37), (11, 38), (12, 38), (19, 37), (19, 38), (20, 38)], T3); t.rect(13, 38, 18, 38, T3)
    t.pts([(15, 31), (16, 33)], T4)
    t.outline(); c.blit(t)
    l = C(32, 40)
    lump(l, 9, 16, 24, 28)
    lump(l, 2, 12, 15, 25)
    lump(l, 17, 11, 29, 25)
    lump(l, 5, 4, 19, 17)
    lump(l, 14, 2, 27, 15)
    lump(l, 9, 9, 23, 22)
    l.pts([(8, 20), (9, 21), (20, 18), (21, 19), (24, 10), (12, 13), (13, 14), (18, 24), (25, 20), (6, 16)], G4)
    l.pts([(10, 6), (11, 5), (18, 4), (7, 15), (21, 13)], G1)
    l.outline(); c.blit(l)
    return c


@obj(1, 1)
def bush():
    c = C(16, 16)
    lump(c, 1, 6, 8, 14); lump(c, 7, 5, 14, 14); lump(c, 3, 2, 11, 10)
    c.pts([(5, 11), (10, 9), (11, 12)], R1); c.pts([(6, 13), (3, 12), (12, 13), (9, 12)], G4)
    c.hl(3, 12, 14, G4)
    c.outline()
    return c


BIKE = [
    "...........kk...",
    "...........k....",
    "....kkk....k....",
    ".....ccccccc....",
    ".....c....df....",
    "..ooc.c..d.foo..",
    ".oggcoc..dogfgo.",
    "oggcggocdoggfggo",
    "ogghdddy.ogghggo",
    "ogggggok.ogggggo",
    ".ogggo....ogggo.",
    "..ooo......ooo..",
]


def _bike(c, x, y, col, dk):
    l = C(c.w, c.h)
    l.art(x, y, BIKE, {'k': OUT2, 'c': col, 'd': dk, 'f': W4, 'o': W5, 'g': W2, 'h': W4, 'y': Y2})
    l.outline()
    c.blit(l)


@obj(2, 1)
def bike_rack():
    c = C(32, 18)
    r = C(32, 18)
    r.rect(1, 15, 30, 15, W3); r.hl(1, 30, 16, W4)
    for x in (2, 29):
        r.vl(x, 9, 14, W3); r.px(x, 9, W2)
    r.hl(2, 29, 9, W3); r.hl(3, 28, 9, W2)
    r.outline(); c.blit(r)
    _bike(c, 15, 4, B2, B3)
    _bike(c, 1, 5, R1, R2)
    return c


@obj(1, 1)
def flowerbed():
    c = C(16, 16)
    c.rect(1, 7, 14, 11, T4); c.pts([(3, 9), (8, 10), (12, 8), (6, 8)], T3)
    c.rect(1, 12, 14, 14, T2); c.hl(1, 14, 12, T1); c.vl(5, 13, 14, T3); c.vl(10, 13, 14, T3)
    c.pts([(3, 7), (3, 8), (7, 6), (7, 7), (7, 8), (11, 7), (11, 8), (5, 9), (5, 10), (9, 9), (9, 10), (13, 9)], G3)
    c.pts([(2, 8), (4, 7), (6, 7), (8, 7), (10, 8), (12, 7), (4, 10), (6, 10), (10, 10), (8, 9), (13, 10), (2, 10)], G2)
    def fl(x, y, col):
        c.pts([(x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)], col); c.px(x, y, Y1)
    fl(3, 5, R1); fl(7, 4, W1); fl(11, 5, PK)
    c.pts([(5, 8), (9, 8)], Y1); c.px(13, 8, PU1); c.px(2, 9, PU1)
    c.outline()
    return c


@obj(2, 1, textRect=[3, 5, 26, 7])
def school_sign():
    c = C(32, 26)
    c.rect(5, 3, 6, 24, T3); c.vl(5, 3, 24, T2); c.rect(25, 3, 26, 24, T3); c.vl(25, 3, 24, T2)
    c.px(5, 2, Y1); c.px(6, 2, Y2); c.px(25, 2, Y1); c.px(26, 2, Y2)
    c.outline()
    b = C(32, 26)
    b.rect(1, 3, 30, 14, G3); b.hl(1, 30, 3, G2); b.vl(1, 3, 14, G2); b.hl(2, 30, 14, G4); b.vl(30, 4, 14, G4)
    b.rect(3, 5, 28, 12, W1); b.hl(3, 28, 12, W2); b.vl(28, 5, 12, W2)
    b.pts([(2, 4), (29, 4), (2, 13), (29, 13)], Y1)
    b.outline(); c.blit(b)
    return c


@obj(1, 1)
def flagpole():
    c = C(16, 40)
    c.rect(7, 3, 8, 36, W2); c.vl(8, 3, 36, W3); c.vl(7, 3, 20, W1)
    c.rect(7, 1, 8, 2, Y1); c.px(8, 2, Y2)
    c.rect(5, 37, 10, 38, W4); c.hl(5, 10, 37, W3)
    c.outline()
    f = C(16, 40)
    rows = {4: 10, 5: 12, 6: 14, 7: 14, 8: 12, 9: 10}
    for y, x1 in rows.items():
        f.hl(9, x1, y, B3)
    f.hl(9, 14, 6, Y1); f.hl(9, 13, 7, Y1); f.hl(9, 10, 4, B2); f.hl(9, 12, 5, B2); f.px(14, 7, Y2); f.hl(9, 10, 9, B4)
    f.outline(); c.blit(f)
    return c


def build():
    out = {}
    for name, fn, fw, fh, wall, extra in REG:
        c = fn()
        c.save('objects/%s.png' % name)
        e = {'file': 'objects/%s.png' % name, 'w': c.w, 'h': c.h, 'fw': fw, 'fh': fh}
        if wall:
            e['wall'] = True
        if 'frames' in extra:
            e['frames'] = ['objects/%s.png' % f for f in extra['frames']]
        if 'textRect' in extra:
            e['textRect'] = extra['textRect']
        out[name] = e
    lab_bench_2().save('objects/lab_bench_2.png')
    return out


if __name__ == '__main__':
    print(len(build()), 'foremal')
