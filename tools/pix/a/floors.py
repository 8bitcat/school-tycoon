# -*- coding: utf-8 -*-
"""Golv 16x16, somlosa."""
import random
from pal import *


def speck(c, rnd, n, col):
    for _ in range(n):
        c.px(rnd.randrange(16), rnd.randrange(16), col)


def corridor(seed):
    c = C(16, 16, W2); r = random.Random(seed)
    speck(c, r, 12, W1); speck(c, r, 9, W3); speck(c, r, 3, TQ1); speck(c, r, 2, PK)
    return c


def wood(seed):
    SEAM, ALT, GRAIN = '#d9ad74', '#e8c28b', '#e2b981'
    c = C(16, 16, FL1); r = random.Random(seed)
    joints = [3, 11, 7, 15] if seed % 2 == 0 else [9, 1, 13, 5]
    for k in range(4):
        y = 4 * k
        j = joints[k]
        if (k + seed) % 2 == 0:
            c.rect(0, y, 15, y + 2, ALT)
        c.hl(0, 15, y + 3, SEAM)
        c.vl(j, y, y + 2, SEAM)
        gx = (j + 3 + r.randrange(9)) % 16; gy = y + r.randrange(3)
        for d in range(3):
            xx = (gx + d) % 16
            if c.get(xx, gy) != SEAM:
                c.px(xx, gy, GRAIN)
    return c


def carpet(seed, base, dark, light):
    c = C(16, 16, base); r = random.Random(seed)
    for y in range(16):
        for x in range(16):
            if (x + y) % 2 == 0 and r.random() < 0.13:
                c.px(x, y, dark)
            elif (x + y) % 2 == 1 and r.random() < 0.07:
                c.px(x, y, light)
    return c


def tile_white(seed):
    c = C(16, 16, W1); r = random.Random(seed)
    for i in range(16):
        for q in (7, 15):
            c.px(i, q, W2); c.px(q, i, W2)
    for a in (7, 15):
        for b in (7, 15):
            c.px(a, b, W3)
    # liten glans / skav
    if seed % 2 == 0:
        c.pts([(2, 2), (3, 1), (10, 10), (11, 9)], '#ffffff')
    else:
        c.pts([(10, 2), (11, 1), (2, 10), (3, 9)], '#ffffff')
        c.pts([(12, 12), (4, 4)], W2)
    return c


def tile_blue(seed):
    c = C(16, 16, B2); r = random.Random(seed)
    light = [(0, 1), (2, 3)] if seed % 2 == 0 else [(3, 0), (1, 2)]
    dark = [(3, 2)] if seed % 2 == 0 else [(0, 3)]
    for ty in range(4):
        for tx in range(4):
            col = B2
            if (tx, ty) in light: col = '#7dbde8'
            if (tx, ty) in dark: col = '#4f95d6'
            c.rect(tx * 4, ty * 4, tx * 4 + 2, ty * 4 + 2, col)
    for i in range(16):
        for q in (3, 7, 11, 15):
            c.px(i, q, B3); c.px(q, i, B3)
    return c


def checker(seed):
    c = C(16, 16, W1); r = random.Random(seed)
    for qy in range(2):
        for qx in range(2):
            x0, y0 = qx * 8, qy * 8
            if (qx + qy) % 2 == 0:
                c.rect(x0, y0, x0 + 7, y0 + 7, TQ2)
                c.hl(x0, x0 + 7, y0 + 7, TQ3); c.vl(x0 + 7, y0, y0 + 7, TQ3)
                c.px(x0 + 1, y0 + 1, TQ1)
            else:
                c.hl(x0, x0 + 7, y0 + 7, W2); c.vl(x0 + 7, y0, y0 + 7, W2)
    if seed % 2:
        c.pts([(11, 3), (3, 12)], W2); c.pts([(4, 5), (12, 11)], TQ3)
    return c


def lab(seed):
    c = C(16, 16, W3); r = random.Random(seed)
    speck(c, r, 12, '#b7b0a3'); speck(c, r, 7, W2); speck(c, r, 5, W4)
    if seed % 2 == 1:
        c.pts([(10, 4), (11, 4), (11, 5), (10, 5), (12, 5)], TQ1); c.px(10, 4, '#a9e6da'); c.px(8, 7, TQ1)
        c.pts([(3, 12), (4, 12)], G1)
    return c


def staff(seed):
    c = C(16, 16, OR0); r = random.Random(seed)
    speck(c, r, 11, '#e8944a'); speck(c, r, 8, '#f9bd7c'); speck(c, r, 3, Y1)
    return c


def grass(seed, flowers=False):
    c = C(16, 16, G2); r = random.Random(seed)
    speck(c, r, 7, G1)
    for _ in range(6):
        x, y = r.randrange(16), r.randrange(16)
        c.px(x, y, G3); c.px((x + 1) % 16, (y - 1) % 16, G3)
        if r.random() < 0.5:
            c.px((x - 1) % 16, (y - 1) % 16, G3)
    if flowers:
        def fl(x, y, col, mid):
            for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
                c.px((x + dx) % 16, (y + dy) % 16, col)
            c.px(x, y, mid)
        fl(4, 4, W1, Y1); fl(11, 10, PK, Y1)
        c.pts([(12, 3), (3, 12), (8, 7)], Y1)
    return c


def paving(seed):
    c = C(16, 16, W3); r = random.Random(seed)
    splits = [(7, 15), (3, 11)] if seed % 2 == 0 else [(4, 12), (0, 8)]
    for row in range(2):
        y0 = row * 8
        c.hl(0, 15, y0, W2)
        c.hl(0, 15, y0 + 7, W4)
        for sx in splits[row]:
            c.vl(sx, y0, y0 + 7, W4)
            c.vl((sx + 1) % 16, y0, y0 + 6, W2)
    speck(c, r, 6, '#b7b0a3')
    for _ in range(3):
        x, y = r.randrange(16), r.randrange(16)
        if c.get(x, y) == W3: c.px(x, y, W4)
    return c


def plot():
    c = C(16, 16, CONC); r = random.Random(5)
    speck(c, r, 8, '#a19a8e'); speck(c, r, 5, '#b3ac9f')
    for i in range(16):
        if i % 4 in (0, 1):
            c.px(i, 0, W4); c.px(0, i, W4)
    for i in range(16):
        if (i % 8) in (2, 3, 4):
            c.px(i, (11 - i) % 16, '#9d968a')
    return c


def build():
    out = {}
    def put(name, c):
        c.save('floors/%s.png' % name); out[name] = 'floors/%s.png' % name
    put('corridor_a', corridor(1)); put('corridor_b', corridor(2))
    put('wood_a', wood(2)); put('wood_b', wood(3))
    put('carpet_blue_a', carpet(1, B3, '#3463b4', '#4a80cf')); put('carpet_blue_b', carpet(2, B3, '#3463b4', '#4a80cf'))
    put('carpet_green_a', carpet(3, '#8fd0a3', '#76bf8e', '#a8dfb8')); put('carpet_green_b', carpet(4, '#8fd0a3', '#76bf8e', '#a8dfb8'))
    put('carpet_red_a', carpet(5, '#e0626a', '#d4525c', '#ea8089')); put('carpet_red_b', carpet(6, '#e0626a', '#d4525c', '#ea8089'))
    put('tile_white_a', tile_white(0)); put('tile_white_b', tile_white(1))
    put('tile_blue_a', tile_blue(0)); put('tile_blue_b', tile_blue(1))
    put('checker_a', checker(0)); put('checker_b', checker(1))
    put('lab_a', lab(0)); put('lab_b', lab(1))
    put('staff_a', staff(1)); put('staff_b', staff(2))
    put('grass_a', grass(1)); put('grass_b', grass(2)); put('grass_c', grass(3, True))
    put('paving_a', paving(0)); put('paving_b', paving(1))
    put('plot_a', plot())
    return out


if __name__ == '__main__':
    print(len(build()), 'golv')
