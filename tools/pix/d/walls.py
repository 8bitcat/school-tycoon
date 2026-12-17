# -*- coding: utf-8 -*-
"""Vaggframsidor 16x16 (somlosa i sidled) for Kunskapsons rum. Samma uppbyggnad som A:s:
oversta 3 px = ljus list, nedersta 2 px = golvlist."""
from pal import *


def base(wall, skirt_hi, skirt_lo, top=(W1, W2, W4)):
    c = C(16, 16, wall)
    c.hl(0, 15, 0, top[0]); c.hl(0, 15, 1, top[1]); c.hl(0, 15, 2, top[2])
    c.hl(0, 15, 14, skirt_hi); c.hl(0, 15, 15, skirt_lo)
    return c


def wall_music():
    """Vinrod/plommon vagg med ljuddampande paneler (tva per ruta)."""
    c = base(PL2, T3, T4)
    c.hl(0, 15, 3, PL3)
    for x0 in (0, 8):
        c.rect(x0 + 1, 5, x0 + 6, 12, PL3)
        c.hl(x0 + 1, x0 + 6, 5, PL1); c.vl(x0 + 1, 5, 12, PL1)
        c.hl(x0 + 2, x0 + 6, 12, R3); c.vl(x0 + 6, 6, 12, R3)
        for y in (7, 9):                         # perforering
            c.pts([(x0 + 3, y), (x0 + 5, y)], R3)
        c.pts([(x0 + 4, 8), (x0 + 4, 10)], R3)
    return c


def wall_art():
    """Vit vagg med fargklickar och en tejpad teckning."""
    c = base(W1, W3, W4)
    c.hl(0, 15, 3, W2)
    # teckningen (papper med sol och gras), tejp i hornen
    c.rect(2, 5, 8, 11, CREAM); c.hl(3, 8, 11, W2); c.vl(8, 6, 11, W2)
    c.rect(3, 9, 7, 10, G2); c.px(5, 8, G2)
    c.rect(5, 6, 6, 7, Y1); c.px(3, 7, B2); c.px(4, 6, B2)
    c.pts([(2, 5), (8, 5)], TQ1); c.pts([(1, 4), (9, 4)], TQ1)
    # fargklickar
    c.pts([(12, 6), (13, 6), (12, 7), (13, 7), (14, 7)], R1); c.px(12, 6, '#ea8089')
    c.pts([(11, 11), (12, 11)], B2); c.px(14, 10, Y1)
    return c


def wall_observatory():
    """Nattbla vagg med stjarnor och en rund ventil."""
    c = base(B4, NB1, NB2, top=(W2, W3, W5))
    c.hl(0, 15, 3, NB1)
    c.rect(0, 12, 15, 13, NB1); c.hl(0, 15, 12, '#33549a')
    # stjarnor
    c.pts([(2, 6), (1, 7), (3, 7), (2, 8)], Y2); c.px(2, 7, GD1)
    c.pts([(6, 5), (14, 10), (0, 10)], Y1); c.pts([(5, 10), (14, 5)], B2)
    # rund ventil
    c.ell(8, 5, 13, 10, W4)
    c.pts([(9, 5), (10, 5), (8, 6), (8, 7)], W2)
    c.pts([(12, 10), (11, 10), (13, 9), (13, 8)], W5)
    c.rect(9, 6, 12, 9, NB2)
    c.hl(9, 12, 7, W5); c.hl(9, 12, 9, W5); c.pts([(9, 6), (12, 6)], W4)
    return c


def wall_gym():
    """Gympasalen: ljusgra ovandel, rod rand och en panel av lonnribbor nertill."""
    c = base(W2, T3, T4)
    c.hl(0, 15, 3, W3)
    c.hl(0, 15, 6, R1); c.hl(0, 15, 7, R2)
    c.rect(0, 8, 15, 13, FL1)
    for x in (0, 4, 8, 12):
        c.vl(x, 8, 13, T1); c.vl(x + 1, 8, 13, '#f6dcae')
    c.hl(0, 15, 13, T2)
    return c


def wall_pool():
    """Simhallen: bla kakelvagg med vit fog och en vagrand."""
    c = base(B1, B3, B4)
    for y in range(3, 14, 3):
        c.hl(0, 15, y, W1)
    for x in range(0, 16, 4):
        for y in range(3, 14, 3):
            c.vl((x + (2 if (y // 3) % 2 else 0)) % 16, y, min(13, y + 2), W1)
    for x in range(16):
        y = 9 + (1 if (x // 2) % 2 else 0)
        c.px(x, y, B3); c.px(x, y + 1, B2)
    return c


def build():
    out = {}
    for fn in (wall_music, wall_art, wall_observatory, wall_gym, wall_pool):
        c = fn()
        assert (c.w, c.h) == (16, 16)
        c.save('walls/%s.png' % fn.__name__)
        out[fn.__name__] = 'walls/%s.png' % fn.__name__
    return out
