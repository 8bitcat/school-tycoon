# -*- coding: utf-8 -*-
"""Golv 16x16, somlosa (grafiker D): parkett, bildsalens betong, stjarngolv och strandsand."""
import random
from pal import *


def speck(c, rnd, n, col):
    for _ in range(n):
        c.px(rnd.randrange(16), rnd.randrange(16), col)


def parquet(seed):
    """Fiskbensparkett: stavar 4x8 px. Rutnatet i 4 px-enheter upprepas var 4:e enhet = 16 px."""
    HZ, VT, SEAM, HI, GR = '#cf9358', '#c08348', T3, T1, '#b0763f'
    c = C(16, 16, HZ)
    off = 0 if seed % 2 == 0 else 2
    for j in range(4):
        for i in range(4):
            k = (i - j + off) % 4
            x, y = i * 4, j * 4
            if k in (0, 1):                      # liggande stav (k 0 = vanster halva)
                c.rect(x, y, x + 3, y + 3, HZ)
                c.hl(x, x + 3, y + 3, SEAM)
                c.hl(x, x + 3, y, HI)
                if k == 1:
                    c.vl(x + 3, y, y + 3, SEAM)
            else:                                # staende stav (k 3 = ovre halva)
                c.rect(x, y, x + 3, y + 3, VT)
                c.vl(x + 3, y, y + 3, SEAM)
                c.vl(x, y, y + 3, HZ)
                if k == 2:
                    c.hl(x, x + 3, y + 3, SEAM)
    r = random.Random(40 + seed)
    for _ in range(5):                           # lite adring
        x, y = r.randrange(16), r.randrange(16)
        if c.get(x, y) in (HZ, VT) and c.get((x + 1) % 16, y) in (HZ, VT):
            c.px(x, y, GR); c.px((x + 1) % 16, y, GR)
    return c


def paint(seed):
    BASE, LO, HI = '#d8d3c8', W3, W2
    c = C(16, 16, BASE); r = random.Random(60 + seed)
    speck(c, r, 9, HI); speck(c, r, 6, LO)

    def splat(x, y, col, hi, big=True):
        pts = [(0, 0), (1, 0), (0, 1), (1, 1)] + ([(2, 1), (-1, 0), (1, 2), (0, -1)] if big else [])
        for dx, dy in pts:
            c.px((x + dx) % 16, (y + dy) % 16, col)
        c.px(x, y, hi)
        c.px((x + 3) % 16, (y + 3) % 16, col)
        if big:
            c.px((x - 2) % 16, (y + 2) % 16, col)
    if seed % 2 == 0:
        splat(10, 9, B2, B1, False); c.px(4, 4, Y1)
    else:
        splat(4, 5, R1, '#ea8089'); c.px(12, 12, TQ2); c.px(13, 3, Y1)
    return c


def starfloor(seed):
    BASE, LO, HI = B4, '#27427c', '#33549a'
    c = C(16, 16, BASE)
    for i in range(16):                          # svagt rutmonster (diagonalt)
        c.px(i, (i + 8) % 16, LO); c.px(i, (7 - i) % 16, LO)

    def star(x, y):
        c.pts([((x + dx) % 16, (y + dy) % 16) for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1))], Y2)
        c.px(x, y, GD1)
    if seed % 2 == 0:
        star(4, 4)
        c.px(12, 11, Y2); c.pts([(8, 8), (0, 0)], HI)
    else:
        star(11, 12)
        c.px(3, 5, Y2); c.pts([(8, 8), (0, 0)], HI); c.px(13, 3, B2)
    return c


def sand(seed, extra=False):
    c = C(16, 16, SAND1); r = random.Random(80 + seed)
    speck(c, r, 10, W1); speck(c, r, 7, SAND2)
    for _ in range(3):                           # sma vagmonster i sanden
        x, y, n = r.randrange(16), r.randrange(16), r.choice([3, 4])
        for d in range(n):
            c.px((x + d) % 16, y, SAND2)
        c.px((x + n) % 16, (y + 1) % 16, SAND2)
    speck(c, r, 2, SAND3)
    if extra:
        # snacka
        c.art(3, 3, ["Xwwp.", "wpwwp", "wwpwp", "XwwpX", ".XXX."], {'w': W1, 'p': PK, 'X': SAND3})
        # sjostjarna
        c.art(9, 9, ["..n..", "nnrnn", ".nnn.", ".n.n.", "X...X"], {'n': O1, 'r': Y1, 'X': SAND3})
    return c


def gymfloor(seed):
    """Idrottsons gympasal: ljus lonnparkett i liggande brador, skarvarna forskjutna."""
    BASE, SEAM, HI, GR = FL1, T1, '#f6dcae', '#e2b97e'
    c = C(16, 16, BASE)
    r = random.Random(120 + seed)
    for j, y in enumerate(range(0, 16, 4)):
        c.hl(0, 15, y, HI); c.hl(0, 15, y + 3, SEAM)
        x = (j * 6 + seed * 5) % 16
        c.vl(x, y, y + 3, SEAM); c.px((x + 1) % 16, y + 1, HI)
    for _ in range(6):
        x, y = r.randrange(16), r.randrange(16)
        if c.get(x, y) == BASE and c.get((x + 1) % 16, y) == BASE:
            c.px(x, y, GR); c.px((x + 1) % 16, y, GR)
    return c


def pooltile(seed):
    """Simhallens kakel: ljusbla 4x4-plattor med vita fogar, nagra vattenblanka."""
    BASE, GROUT, HI, LO = '#cfeaf4', W1, '#e8f6fb', B1
    c = C(16, 16, BASE)
    for k in range(0, 16, 4):
        c.hl(0, 15, k, GROUT); c.vl(k, 0, 15, GROUT)
    r = random.Random(140 + seed)
    for _ in range(3):
        tx, ty = r.randrange(4) * 4, r.randrange(4) * 4
        c.px(tx + 1, ty + 1, HI); c.px(tx + 2, ty + 1, HI)
    if seed % 2:
        tx, ty = 8, 4
        c.rect(tx + 1, ty + 1, tx + 3, ty + 3, LO); c.px(tx + 1, ty + 1, HI)
    return c


def build():
    out = {}

    def put(name, c):
        assert (c.w, c.h) == (16, 16), name
        c.save('floors/%s.png' % name); out[name] = 'floors/%s.png' % name
    put('parquet_a', parquet(0)); put('parquet_b', parquet(1))
    put('paint_a', paint(0)); put('paint_b', paint(1))
    put('starfloor_a', starfloor(0)); put('starfloor_b', starfloor(1))
    put('sand_a', sand(1)); put('sand_b', sand(2)); put('sand_c', sand(3, True))
    put('gymfloor_a', gymfloor(0)); put('gymfloor_b', gymfloor(1))
    put('pooltile_a', pooltile(0)); put('pooltile_b', pooltile(1))
    return out
