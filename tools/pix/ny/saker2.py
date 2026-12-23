# -*- coding: utf-8 -*-
"""Mobler och foremal, del 2: musik, konst, idrott, bad, rymd, lyx, horsalen, garden och gatan."""
from kit import Pix, P, C, mix, h, INK, ramp
import saker1
from saker1 import o, O, ben, lada, ram, bokrad, lov, skap_tra, soffa


# ================================================================ akvariet
def akvarium(p, f):
    b = P['blue']; q = P['sand']; s = P['steel']
    p.rect(1, 14, 30, 11, P['wood'][3]); p.vl(1, 14, 11, P['wood'][1]); p.vl(30, 14, 11, P['wood'][4]); p.skiva(1, 14, 30, 3, 'wood'); p.hl(2, 17, 28, P['wood'][4])
    lada(p, 3, 18, 12, 6, 'wood'); lada(p, 17, 18, 12, 6, 'wood'); p.rect(2, 25, 3, 1, P['wood'][4]); p.rect(27, 25, 3, 1, P['wood'][4])
    p.rect(1, 1, 30, 13, b[2]); p.rect(1, 9, 30, 3, b[3]); p.rect(1, 3, 30, 3, b[1]); p.hl(1, 3, 30, P['sky'][0]); p.rect(1, 1, 30, 2, s[1]); p.hl(1, 1, 30, s[0]); p.hl(1, 2, 30, s[3])
    p.rect(1, 12, 30, 2, q[1]); p.hl(1, 12, 30, q[0]); p.vl(1, 3, 11, s[1]); p.vl(30, 3, 11, s[3])
    for x in (6, 14, 25, 20):
        p.px(x, 13, q[3])
    g = P['green']
    for x, n in ((4, 6), (6, 4), (26, 7), (28, 5)):
        for i in range(n):
            p.px(x + ((i + f) // 2 % 2), 12 - i, g[2 if i % 2 else 1])
    p.rect(17, 9, 5, 3, P['stone'][3]); p.hl(18, 8, 3, P['stone'][2]); p.hl(17, 9, 2, P['stone'][1]); p.px(19, 11, P['stone'][5]); p.px(19, 10, P['stone'][5])
    def fisk(x, y, r, vand):
        r = P[r]
        pts = ((0, 1, 3), (1, 0, 1), (1, 1, 2), (1, 2, 3), (2, 0, 1), (2, 1, 1), (2, 2, 3), (3, 1, 2), (-1, 0, 2), (-1, 2, 3))
        for a, c, t in pts:
            p.px(x + (a if not vand else 3 - a), y + c, r[t])
        p.px(x + (2 if not vand else 1), y + 1, INK) if False else p.px(x + (3 if not vand else 0), y + 1, INK)
    fisk(9 + f, 5, 'orange', False); fisk(21 - f, 4 + f, 'yellow', True); fisk(12 - f, 9, 'pink', True)
    for x, y in ((16, 7 - f), (17, 5 - f), (25, 5 - f)):
        p.px(x, y, '#ffffff')
    for i in range(4):
        p.px(6 - i, 4 + i, P['sky'][0])
    p.kontur()


o('aquarium', 32, 26, 0)(akvarium)
o('aquarium_2', 32, 26, 1)(akvarium)


@o('art_table', 32, 22)
def _(p):
    p.skiva(1, 8, 30, 5, 'wood'); p.rect(1, 13, 30, 2, P['wood'][3]); p.hl(1, 14, 30, P['wood'][4]); ben(p, (2, 28), 15, 6, 'wood'); p.hl(4, 18, 24, P['wood'][4])
    for x, f, y in ((3, 'red', 4), (7, 'yellow', 5), (11, 'teal', 3)):
        q = P[f]; w = P['white']
        p.rect(x, y, 3, 10 - y, w[1]); p.rect(x, y + 2, 3, 3, q[2]); p.vl(x, y, 10 - y, w[0]); p.vl(x, y + 2, 3, q[1]); p.vl(x + 2, y, 10 - y, w[3]); p.vl(x + 2, y + 2, 3, q[3]); p.hl(x, y, 3, q[1])
    p.vl(12, 0, 3, P['oak'][1]); p.vl(13, 1, 2, P['oak'][3]); p.px(12, 0, P['red'][2]); p.px(13, 0, P['blue'][2])
    w = P['white']
    p.rect(17, 8, 9, 4, w[0]); p.hl(17, 11, 9, w[2])
    for x, y, f in ((18, 9, 'green'), (19, 9, 'green'), (20, 10, 'green'), (22, 9, 'yellow'), (23, 9, 'yellow'), (22, 10, 'orange'), (24, 10, 'blue'), (18, 10, 'blue')):
        p.px(x, y, P[f][2])
    p.line(26, 9, 29, 7, P['oak'][3]); p.px(26, 9, P['red'][2]); p.px(5, 12, P['red'][2]); p.px(28, 11, P['blue'][2]); p.px(15, 11, P['pink'][2])
    p.kontur()


def sockel(p, y=19, w=12):
    s = P['white']; x = 8 - w // 2
    p.rect(x, y, w, 2, s[1]); p.hl(x, y, w, s[0]); p.rect(x + 1, y + 2, w - 2, 5, s[2]); p.vl(x + 1, y + 2, 5, s[1]); p.vl(x + w - 2, y + 2, 5, s[4]); p.vl(x + w - 3, y + 2, 5, s[3]); p.hl(x + 1, y + 2, w - 2, s[4]); p.rect(x, y + 6, w, 2, s[1]); p.hl(x, y + 7, w, s[3])


@o('astronaut_statue', 16, 30)
def _(p):
    w = P['white']; q = P['gold']; s = P['steel']
    p.rect(2, 9, 12, 7, s[3]); p.vl(2, 9, 7, s[2])                                 # ryggsacken
    p.ell(7.5, 5, 5, 4.6, w[1]); p.ell(7, 4.4, 3.8, 3.4, w[0]); p.rect(5, 3, 6, 5, q[2]); p.hl(5, 3, 6, q[1]); p.rect(6, 4, 2, 2, q[0]); p.vl(10, 4, 4, q[3]); p.px(12, 6, w[3]); p.px(11, 8, w[3])
    p.rect(4, 10, 8, 7, w[1]); p.vl(4, 10, 7, w[0]); p.vl(11, 10, 7, w[3]); p.rect(6, 11, 4, 3, s[2]); p.px(6, 11, P['red'][2]); p.px(8, 11, P['green'][1]); p.hl(6, 13, 4, P['blue'][2])
    p.vl(2, 10, 5, w[1]); p.vl(3, 10, 5, w[2]); p.vl(13, 10, 5, w[3]); p.vl(12, 10, 5, w[2]); p.rect(2, 14, 2, 2, P['red'][2]); p.rect(12, 14, 2, 2, P['red'][3])
    p.rect(4, 17, 3, 4, w[1]); p.rect(9, 17, 3, 4, w[2]); p.hl(4, 19, 3, w[3]); p.hl(9, 19, 3, w[4]); p.vl(8, 17, 4, None); p.vl(7, 17, 4, w[4]); p.vl(8, 17, 4, w[4])
    sockel(p, 21, 12); p.hl(6, 25, 4, q[2]); p.kontur()


@o('ball_cart', 16, 20)
def _(p):
    s = P['steel']; r = P['orange']
    for cx, cy, f in ((4, 5, 'orange'), (11, 5, 'red'), (7.5, 3.5, 'orange'), (3.5, 7, 'white'), (8, 7, 'yellow'), (12, 7.5, 'orange')):
        p.boll(cx, cy, 2.9, 2.9, f, 1, 4)
    p.px(7, 2, r[4]); p.px(7, 3, r[4]); p.px(8, 4, r[4])
    p.rect(1, 9, 14, 7, s[4]); p.hl(1, 9, 14, s[0]); p.hl(1, 10, 14, s[2]); p.hl(1, 15, 14, s[2])
    for x in range(1, 15, 3):
        p.vl(x, 9, 7, s[1])
    p.vl(14, 9, 7, s[3]); p.rect(2, 16, 2, 2, P['iron'][3]); p.rect(12, 16, 2, 2, P['iron'][3]); p.px(2, 17, P['iron'][1]); p.px(12, 17, P['iron'][1])
    p.kontur()


def korg(p, x, y, W, H):
    """basketkorg: tavla W x H med ring och nat"""
    w = P['white']; r = P['red']
    p.rect(x, y, W, H, w[0]); p.vl(x + W - 1, y, H, w[2]); p.hl(x, y + H - 1, W, w[3])
    m = x + W // 2
    a = W // 4
    p.hl(m - a, y + 3, a * 2, r[2]); p.vl(m - a, y + 3, H - 5, r[2]); p.vl(m + a - 1, y + 3, H - 5, r[2]); p.hl(m - a, y + H - 3, a * 2, r[2])


@o('basket_hoop', 16, 32)
def _(p):
    s = P['steel']; w = P['white']; q = P['orange']
    p.vl(7, 9, 21, s[1]); p.vl(8, 9, 21, s[3]); p.rect(3, 28, 10, 3, P['iron'][2]); p.hl(3, 28, 10, P['iron'][1]); p.hl(3, 30, 10, P['iron'][4])
    korg(p, 1, 1, 14, 10)
    p.rect(4, 11, 8, 2, q[2]); p.hl(4, 11, 8, q[1]); p.px(11, 12, q[4])
    for j in range(4):
        for i in range(4 + j % 2, 12 - (j > 1), 2):
            if 4 + j // 2 <= i <= 11 - j // 2:
                p.px(i, 13 + j, w[1])
    p.kontur()


@o('drum_kit', 32, 24)
def _(p):
    r = P['red']; q = P['gold']; s = P['steel']; w = P['white']
    for x in (5, 26):
        p.vl(x, 5, 17, s[2]); p.line(x, 18, x - 3, 22, s[3]); p.line(x, 18, x + 3, 22, s[4])
    p.ell(5, 4, 4, 1.4, q[2]); p.hl(3, 3, 4, q[0]); p.ell(26, 3, 4.3, 1.4, q[2]); p.hl(24, 2, 4, q[0]); p.hl(23, 4, 7, q[4]); p.hl(2, 5, 7, q[4])
    p.rect(12, 2, 9, 7, r[2]); p.vl(12, 2, 7, r[1]); p.vl(20, 2, 7, r[4]); p.hl(12, 2, 9, w[0]); p.hl(12, 3, 9, w[2]); p.hl(12, 8, 9, s[3])
    p.ell(16.5, 15.5, 7.3, 7.3, r[2]); p.ell(16.5, 15.5, 5.6, 5.6, w[0])
    for x, y in ((10, 12), (11, 11), (12, 10), (13, 9), (14, 9)):
        p.px(x, y, r[0])
    p.ell(16.5, 15.5, 3.6, 3.4, q[1]); p.px(15, 14, INK); p.px(18, 14, INK); p.hl(16, 16, 2, P['orange'][3]); p.hl(15, 17, 4, INK); p.px(13, 12, q[1]); p.px(20, 12, q[2])
    p.rect(2, 11, 9, 5, w[1]); p.hl(2, 11, 9, w[0]); p.vl(10, 11, 5, w[3]); p.hl(2, 12, 9, s[3]); p.hl(2, 15, 9, s[3]); p.vl(4, 16, 6, s[2]); p.vl(9, 16, 6, s[4])
    p.line(3, 9, 8, 11, P['wood'][1]); p.kontur()


@o('easel', 16, 28)
def _(p):
    r = P['wood']; w = P['white']; g = P['green']
    p.line(4, 17, 2, 26, r[2]); p.line(5, 17, 3, 26, r[3]); p.line(11, 17, 13, 26, r[3]); p.line(12, 17, 14, 26, r[4]); p.vl(7, 0, 26, r[1]); p.vl(8, 0, 25, r[3])
    p.rect(2, 3, 12, 14, w[0]); p.vl(13, 3, 14, w[3]); p.hl(2, 16, 12, w[3]); p.rect(3, 4, 10, 6, P['sky'][1]); p.rect(3, 10, 10, 6, g[2]); p.hl(3, 10, 5, g[1]); p.hl(8, 9, 5, g[1]); p.hl(3, 14, 10, g[3])
    p.rect(4, 5, 2, 2, P['yellow'][1]); p.px(10, 5, '#ffffff'); p.hl(9, 6, 3, '#ffffff')
    for x, y, f in ((5, 12, 'red'), (8, 13, 'pink'), (11, 12, 'yellow')):
        p.px(x, y, P[f][2]); p.px(x - 1, y, P[f][1]); p.px(x, y - 1, P[f][1]); p.px(x + 1, y, P[f][2])
    p.rect(1, 17, 14, 2, r[1]); p.hl(1, 18, 14, r[4]); p.px(4, 17, P['red'][2]); p.px(6, 17, P['blue'][2]); p.px(10, 17, P['yellow'][2]); p.kontur()


@o('football_goal', 32, 24)
def _(p):
    w = P['white']; s = P['steel']
    for y in range(4, 22):
        for x in range(4, 28):
            if (x + y) % 4 == 0 or (x - y) % 4 == 0:
                p.px(x, y, w[2])
    p.kontur(k=.0) if False else None
    p.rect(1, 1, 30, 3, w[0]); p.hl(1, 3, 30, w[3]); p.rect(1, 1, 3, 22, w[0]); p.vl(3, 4, 19, w[3]); p.rect(28, 1, 3, 22, w[1]); p.vl(30, 1, 22, w[3]); p.hl(4, 21, 24, s[2])
    for a in ((0, 0, 32, 1), (0, 0, 1, 24), (31, 0, 1, 24), (0, 23, 5, 1), (27, 23, 5, 1)):
        p.rect(*a, P['iron'][5])
    p.vl(4, 4, 19, P['iron'][4]); p.vl(27, 4, 19, P['iron'][4]); p.hl(4, 4, 24, P['iron'][4])


def guldglans(p, x, y):
    p.px(x, y, '#ffffff'); p.px(x - 1, y, P['yellow'][0]); p.px(x + 1, y, P['yellow'][0]); p.px(x, y - 1, P['yellow'][0]); p.px(x, y + 1, P['yellow'][0])


@o('golden_brush', 16, 28)
def _(p):
    q = P['gold']; r = P['red']
    sockel(p); p.rect(6, 9, 4, 10, q[2]); p.vl(6, 9, 10, q[0]); p.vl(9, 9, 10, q[4]); p.rect(5, 6, 6, 3, P['steel'][1]); p.hl(5, 7, 6, P['steel'][3]); p.vl(5, 6, 3, P['steel'][0])
    p.rect(6, 2, 4, 4, r[2]); p.vl(6, 3, 3, r[1]); p.vl(9, 3, 3, r[3]); p.px(7, 1, r[1]); p.px(9, 2, None); p.px(6, 2, r[1]); p.px(8, 1, r[2]) if False else None
    p.kontur(); guldglans(p, 12, 6)


@o('golden_note', 16, 28)
def _(p):
    q = P['gold']
    sockel(p); p.rect(5, 2, 8, 3, q[1]); p.hl(5, 2, 8, q[0]); p.hl(5, 4, 8, q[3]); p.rect(5, 5, 2, 9, q[1]); p.vl(6, 5, 9, q[3]); p.rect(11, 5, 2, 7, q[1]); p.vl(12, 5, 7, q[3]); p.boll(4.5, 15, 2.6, 2, 'gold', 0, 3); p.boll(10.5, 13, 2.6, 2, 'gold', 0, 3); p.rect(7, 17, 2, 2, q[3])
    p.kontur(); guldglans(p, 3, 5)


@o('golden_paw', 16, 28)
def _(p):
    q = P['gold']
    sockel(p); p.rect(6, 16, 4, 3, q[3]); p.vl(6, 16, 3, q[1])
    p.art(1, 2, ['...AA....AA...', '..AABC..AABC..', '..ABBC..ABBC..', '..ABBC..ABBC..', '...BC....BC...', 'AA..........AA', 'ABC........ABC', 'ABC..AAAA..ABC', '.C..AABBBC..C.', '...AABBBBCC...', '..AABBBBBBCC..', '..ABBBBBBBCC..', '..ABBBCCBBCC..', '...CCC..CCC...'], {'A': q[0], 'B': q[1], 'C': q[3]})
    p.kontur(); guldglans(p, 13, 3)


@o('golden_rocket', 16, 28)
def _(p):
    q = P['gold']
    sockel(p); p.rect(6, 4, 4, 11, q[2]); p.vl(6, 4, 11, q[0]); p.vl(7, 4, 11, q[1]); p.vl(9, 4, 11, q[3]); p.rect(7, 1, 2, 3, q[1]); p.px(8, 2, q[3]); p.rect(7, 6, 2, 2, P['blue'][2]); p.px(7, 6, P['sky'][0]); p.rect(4, 12, 2, 4, q[1]); p.px(4, 11, None); p.rect(10, 12, 2, 4, q[4]); p.px(4, 12, None); p.px(11, 12, None); p.rect(6, 15, 4, 1, q[4]); p.rect(6, 16, 4, 2, P['orange'][2]); p.rect(7, 17, 2, 2, P['yellow'][1])
    p.kontur(); guldglans(p, 13, 6)


@o('guitar_stand', 16, 26)
def _(p):
    r = P['wood']; d = P['dark']
    p.rect(6, 1, 4, 3, d[2]); p.px(5, 1, P['steel'][1]); p.px(10, 1, P['steel'][2]); p.px(5, 3, P['steel'][1]); p.px(10, 3, P['steel'][2]); p.rect(7, 4, 2, 8, d[2]); p.vl(7, 4, 8, d[1])
    p.boll(7.5, 12.2, 3.8, 3.2, 'wood', 1, 4); p.boll(7.5, 17.6, 5.6, 4.6, 'wood', 1, 4); p.rect(5, 13, 6, 2, r[2]); p.ell(7.5, 15.5, 1.9, 1.9, d[4]); p.rect(6, 19, 4, 1, d[3]); p.vl(7, 4, 15, P['white'][1]); p.vl(8, 13, 6, P['white'][3])
    p.line(4, 21, 2, 24, P['iron'][1]); p.line(11, 21, 13, 24, P['iron'][3]); p.hl(4, 22, 8, P['iron'][2]); p.kontur()


@o('gym_bench', 32, 16)
def _(p):
    r = P['wood']
    p.skiva(1, 5, 30, 4, 'wood'); p.hl(2, 6, 28, r[0]); p.hl(1, 9, 30, r[4])
    for x in (4, 24):
        p.rect(x, 10, 4, 4, r[3]); p.vl(x, 10, 4, r[2]); p.hl(x - 1, 14, 6, r[3]); p.hl(x, 9, 4, r[5])
    p.hl(8, 12, 16, r[4]); p.hl(8, 11, 16, r[3]); p.kontur()


@o('gym_mat', 32, 16)
def _(p):
    b = P['blue']
    p.rect(1, 3, 30, 9, b[2]); p.hl(1, 3, 30, b[0]); p.vl(1, 3, 9, b[1])
    for x in (10, 20):
        p.vl(x, 4, 8, b[3]); p.vl(x + 1, 4, 8, b[1])
    p.rect(1, 12, 30, 3, b[3]); p.hl(1, 14, 30, b[4]); p.rect(4, 12, 3, 2, P['white'][1]); p.rect(25, 12, 3, 2, P['white'][2]); p.kontur()


def jukebox(p, f):
    r = P['red']; q = P['gold']; k = [P[x] for x in ('yellow', 'green', 'sky', 'pink')]
    p.rect(2, 6, 12, 19, r[2]); p.ell(7.5, 6.5, 6.3, 5.6, r[2]); p.vl(2, 6, 19, r[1]); p.vl(13, 6, 19, r[4])
    for j in range(6, 24):
        c = k[(j // 3 + f) % 4]
        p.px(3, j, c[1]); p.px(12, j, c[2])
    p.ell(7.5, 7, 4.2, 4, q[1]); p.rect(4, 7, 8, 4, q[1]); p.ell(7.5, 7.2, 3.2, 3, '#33244a'); p.rect(5, 7, 6, 3, '#33244a'); p.ell(7.5, 7.5, 2, 1.6, INK); p.px(7, 7, P['red'][1]); p.px(8, 7, P['red'][2]); p.px(6 + f, 5, '#8a78c8')
    p.rect(4, 11, 8, 3, P['white'][0]); p.hl(4, 13, 8, P['white'][3])
    for x in range(4, 12, 2):
        p.px(x, 12, k[(x // 2 + f) % 4][3])
    p.rect(5, 15, 6, 8, q[3])
    for y in range(15, 23, 2):
        p.hl(5, y, 6, q[1])
    p.rect(2, 24, 12, 2, r[3]); p.hl(2, 24, 12, q[2]); p.rect(3, 26, 2, 1, P['iron'][3]); p.rect(11, 26, 2, 1, P['iron'][4]); p.kontur()


o('jukebox', 16, 28, 0)(jukebox)
o('jukebox_2', 16, 28, 1)(jukebox)


@o('lifeguard_chair', 16, 30)
def _(p):
    w = P['white']; r = P['red']
    p.rect(3, 1, 10, 7, r[2]); p.hl(3, 1, 10, r[0]); p.vl(3, 1, 7, r[1]); p.hl(3, 4, 10, r[3]); p.hl(3, 5, 10, r[1]); p.vl(12, 1, 7, r[3]); p.rect(2, 9, 12, 3, r[1]); p.hl(2, 9, 12, r[0]); p.hl(2, 11, 12, r[3])
    p.rect(2, 12, 2, 17, w[0]); p.vl(3, 12, 17, w[3]); p.rect(12, 12, 2, 17, w[1]); p.vl(13, 12, 17, w[3]); p.rect(3, 8, 1, 1, w[1]); p.rect(12, 8, 1, 1, w[3])
    for y in (14, 24, 27):
        p.hl(4, y, 8, w[1]); p.hl(4, y + 1, 8, w[4]) if y < 27 else None
    p.ell(7.5, 19, 3.8, 3.8, r[2]); p.ell(7.5, 19, 1.5, 1.5, None)
    for x, y in ((7, 15), (8, 15), (7, 16), (8, 16), (7, 22), (8, 22), (7, 21), (8, 21), (4, 19), (5, 19), (10, 19), (11, 19)):
        p.px(x, y, w[0])
    p.kontur()


@o('lyx_bank', 32, 24)
def _(p):
    r = P['wood']
    for i, f in enumerate(('red', 'orange', 'yellow', 'green', 'blue', 'purple')):
        x = 2 + i * 5 - (i > 3) * 0; q = P[f]; x = 1 + i * 5
        p.rect(x, 2, 5, 11, q[2]); p.vl(x, 2, 11, q[1]); p.hl(x, 2, 5, q[0]); p.vl(x + 4, 2, 11, q[3]); p.hl(x, 12, 5, q[4])
    p.rect(1, 1, 30, 1, r[1]); p.hl(1, 1, 30, r[0]); p.skiva(1, 13, 30, 4, 'wood'); p.hl(1, 17, 30, r[4])
    for x in (3, 25):
        p.rect(x, 18, 4, 4, P['gold'][2]); p.vl(x, 18, 4, P['gold'][1]); p.vl(x + 3, 18, 4, P['gold'][4]); p.hl(x, 21, 4, P['gold'][3])
    p.vl(31, 1, 1, None); p.kontur()


@o('lyx_fontan', 32, 32)
def _(p):
    w = P['white']; b = P['blue']; k = P['sky']; q = P['gold']
    p.ell(15.5, 23.5, 14.6, 6.8, w[3]); p.rect(1, 20, 30, 4, w[2]); p.ell(15.5, 20.5, 14.6, 6.4, w[1]); p.ell(15.5, 20.3, 12.6, 5, b[3]); p.ell(15.5, 21, 12, 4.2, b[2]); p.ell(15.5, 21, 7, 2.6, b[1])
    p.vl(1, 20, 4, w[1]); p.vl(2, 20, 6, w[0]); p.vl(30, 20, 4, w[3])
    p.rect(13, 12, 6, 10, w[1]); p.vl(13, 12, 10, w[0]); p.vl(18, 12, 10, w[4]); p.vl(17, 12, 10, w[3]); p.hl(12, 21, 8, w[2])
    p.ell(15.5, 11.5, 7.6, 2.8, w[2]); p.ell(15.5, 10.6, 7.6, 2.4, w[0]); p.ell(15.5, 10.5, 6, 1.5, b[2]); p.rect(14, 6, 4, 5, w[1]); p.vl(14, 6, 5, w[0]); p.vl(17, 6, 5, w[3]); p.rect(14, 5, 4, 1, q[1]); p.px(17, 5, q[3])
    p.kontur()
    for x, y in ((15, 2), (16, 2), (14, 1), (17, 1), (13, 2), (18, 2), (12, 4), (19, 4), (11, 6), (20, 6), (15, 4), (16, 4), (15, 3), (16, 3), (8, 13), (8, 15), (7, 17), (23, 13), (23, 15), (24, 17), (11, 14), (11, 16), (20, 14), (20, 16), (9, 18), (22, 18)):
        p.px(x, y, k[0] if (x + y) % 2 else k[1])
    p.hl(6, 19, 4, k[0]); p.hl(21, 20, 4, k[0]); p.hl(11, 24, 5, k[1])


@o('music_poster', 16, 16)
def _(p):
    u = P['purple']; q = P['yellow']
    p.rect(2, 1, 12, 14, u[3]); p.hl(2, 1, 12, u[1]); p.vl(2, 1, 14, u[2]); p.hl(2, 14, 12, u[4]); p.rect(3, 2, 10, 2, q[2]); p.hl(3, 2, 10, q[1])
    p.rect(6, 6, 5, 1, '#ffffff'); p.vl(6, 6, 5, '#ffffff'); p.vl(10, 6, 4, '#ffffff'); p.rect(4, 10, 3, 2, '#ffffff'); p.rect(8, 9, 3, 2, '#ffffff'); p.px(12, 5, q[1]); p.px(4, 7, P['pink'][1]); p.px(12, 12, P['pink'][1]); p.kontur()


@o('music_stand', 16, 24)
def _(p):
    s = P['iron']; w = P['white']
    p.rect(1, 2, 14, 9, s[2]); p.hl(1, 2, 14, s[0]); p.rect(2, 1, 6, 8, w[0]); p.rect(8, 1, 6, 8, w[1]); p.vl(8, 1, 8, w[4]); p.vl(13, 1, 8, w[2])
    for y in (3, 6):
        p.hl(3, y, 4, w[4]); p.hl(9, y, 4, w[4])
    for x, y in ((4, 2), (5, 5), (10, 2), (12, 5), (3, 5), (11, 6)):
        p.px(x, y, INK); p.px(x, y + 1, INK)
    p.rect(1, 9, 14, 2, s[1]); p.hl(1, 10, 14, s[3]); p.vl(7, 11, 9, s[1]); p.vl(8, 11, 9, s[3]); p.line(7, 18, 3, 22, s[2]); p.line(8, 18, 12, 22, s[3]); p.vl(7, 19, 4, s[2]); p.kontur()


@o('orrery', 16, 26)
def _(p):
    q = P['gold']
    p.hl(2, 9, 12, q[2]); p.hl(3, 13, 9, q[3]); p.vl(7, 6, 15, q[1]); p.vl(8, 6, 15, q[3]); p.vl(2, 7, 3, q[2]); p.vl(13, 5, 5, q[3]); p.vl(11, 11, 3, q[3]); p.vl(4, 11, 3, q[2])
    p.boll(7.5, 4, 3.4, 3.2, 'yellow', 0, 3); p.boll(2.2, 6, 1.6, 1.6, 'blue', 0, 3); p.boll(13, 4, 1.9, 1.9, 'red', 1, 3); p.rect(11, 10, 2, 2, P['purple'][1]); p.px(12, 11, P['purple'][3]); p.rect(4, 10, 2, 2, P['green'][1]); p.px(5, 11, P['green'][3])
    p.skiva(2, 20, 12, 2, 'oak'); p.rect(3, 22, 10, 2, P['oak'][3]); p.hl(3, 23, 10, P['oak'][4]); p.kontur()


@o('painting_sun', 16, 16)
def _(p):
    ram(p, 1, 1, 14, 14, 'gold'); g = P['green']; q = P['yellow']
    p.rect(3, 3, 10, 10, P['sky'][2]); p.rect(3, 11, 10, 2, g[2]); p.vl(7, 8, 4, g[3]); p.px(6, 10, g[2]); p.px(9, 9, g[2]); p.px(8, 10, g[2]); p.ell(7.5, 6.3, 2.9, 2.6, q[2]); p.px(6, 4, q[0]); p.px(5, 5, q[1]); p.rect(7, 6, 2, 2, P['oak'][3]); p.kontur()


@o('palm', 32, 40)
def _(p):
    r = P['wood']; g = P['green']
    xs = [14, 14, 14, 15, 15, 15, 15, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 15, 15, 15, 15, 15, 15]
    for i, x in enumerate(xs):
        y = 14 + i; w = 3 if i < 16 else 4
        p.hl(x, y, w, r[2]); p.px(x, y, r[1]); p.px(x + w - 1, y, r[4])
        if i % 4 == 3:
            p.hl(x, y, w, r[4]); p.px(x, y, r[3])
    p.hl(14, 38, 7, r[3])
    # bladen som bagar ut fran kronan
    import math
    for a, L, d in ((200, 13, 1), (-20, 13, 1), (232, 11, .8), (-52, 11, .8), (165, 13, 1.5), (15, 13, 1.5), (140, 11, 1.7), (40, 11, 1.7), (270, 9, .5)):
        ar = math.radians(a)
        for i in range(L * 2):
            t = i / 2
            x = 15.5 + math.cos(ar) * t; y = 11 + math.sin(ar) * t * .8 + d * t * t / 22
            b = 2.2 * (1 - t / L) + .8
            for q in range(-3, 4):
                if abs(q) <= b:
                    ti = 1 if q < 0 else 2 if q == 0 else 3
                    if a in (140, 40, 165, 15):
                        ti = min(4, ti + 1)
                    if (i // 2) % 3 == 2 and abs(q) >= b - .9 and t > 3:
                        continue
                    p.px(round(x), round(y + q), g[ti])
            p.px(round(x), round(y), g[1 if a > 180 or a < 0 else 2])
    for x, y in ((14, 13), (17, 14), (15, 15)):
        p.rect(x, y, 2, 2, P['oak'][3]); p.px(x, y, P['oak'][1])
    p.kontur()


@o('pet_bed', 16, 14)
def _(p):
    b = P['royal']; w = P['white']
    p.ell(7.5, 8, 7, 5, b[3]); p.ell(7.5, 7, 7, 5, b[2]); p.ell(7, 6.3, 6, 4.2, b[1]); p.ell(7.5, 7, 4.6, 2.9, w[2]); p.ell(7.5, 7.5, 4.2, 2.4, w[0]); p.px(6, 11, P['yellow'][1]); p.px(8, 11, P['yellow'][1]); p.px(7, 12, P['yellow'][2]); p.kontur()


@o('piano', 32, 24)
def _(p):
    r = P['oak']; w = P['white']; q = P['gold']
    p.rect(2, 1, 28, 10, r[2]); p.skiva(1, 1, 30, 2, 'oak'); p.vl(2, 3, 8, r[1]); p.vl(29, 3, 8, r[4]); p.rect(4, 4, 6, 6, r[3]); p.rect(22, 4, 6, 6, r[3]); p.hl(4, 9, 6, r[1]); p.hl(22, 9, 6, r[1])
    p.rect(12, 3, 8, 6, w[0]); p.vl(15, 3, 6, w[3]); p.vl(16, 3, 6, w[1]); p.vl(19, 3, 6, w[2])
    for x, y in ((13, 4), (14, 6), (17, 5), (18, 4), (13, 7), (18, 7)):
        p.px(x, y, INK)
    p.hl(11, 9, 10, r[1]); p.rect(1, 11, 30, 4, w[0]); p.hl(1, 14, 30, w[3])
    for x in range(3, 30, 2):
        if (x // 2) % 7 not in (2, 6):
            p.vl(x, 11, 2, INK)
        else:
            p.vl(x, 11, 3, w[2])
    p.rect(1, 11, 1, 4, r[1]); p.rect(30, 11, 1, 4, r[4]); p.rect(1, 15, 30, 2, r[1]); p.hl(1, 16, 30, r[4]); p.rect(3, 17, 26, 5, r[3]); p.hl(3, 17, 26, r[5]); p.rect(2, 17, 2, 6, r[2]); p.rect(28, 17, 2, 6, r[4]); p.hl(14, 21, 4, q[1]); p.px(14, 22, q[3]); p.px(17, 22, q[3]); p.px(5, 5, q[1]); p.px(26, 5, q[1])
    p.kontur()


def bassang(p, f):
    w = P['white']; b = P['blue']; k = P['sky']; r = P['red']
    p.rect(0, 0, 64, 32, w[1]); p.hl(0, 0, 64, w[0]); p.vl(0, 0, 32, w[0]); p.vl(63, 0, 32, w[3]); p.rect(0, 30, 64, 2, w[3])
    for x in range(7, 64, 8):
        p.vl(x, 0, 32, w[2])
    p.hl(0, 31, 64, w[4]); p.rect(3, 3, 58, 26, b[2]); p.rect(3, 3, 58, 2, P['steel'][2]); p.hl(3, 3, 58, w[4])
    for x in range(3, 61, 4):
        p.vl(x, 3, 2, P['steel'][1])
    p.rect(3, 5, 58, 2, b[3]); p.vl(3, 5, 24, b[3]); p.hl(3, 28, 58, b[1])
    for x, y in ((7, 9), (22, 11), (41, 8), (52, 13), (12, 17), (30, 18), (47, 19), (9, 25), (24, 26), (38, 25), (54, 26)):
        x += 2 * f
        p.hl(x, y, 4, k[1]); p.hl(x + 1, y + 1, 5, b[1]); p.px(x + 4, y - 1, k[1]); p.px(x - 1, y + 1, k[1])
    for y in (13, 21):
        for x in range(4, 60):
            t = (x // 3) % 2
            p.px(x, y + ((x // 6 + f) % 2) * 0, r[2] if t else w[0]); p.px(x, y + 1, b[3])
    for x in (53, 57):
        p.vl(x, 1, 7, P['steel'][0]); p.vl(x + 1, 1, 7, P['steel'][3])
    for y in (4, 6):
        p.hl(54, y, 3, P['steel'][1])


o('pool', 64, 32, 0)(bassang)
o('pool_2', 64, 32, 1)(bassang)


@o('pottery_wheel', 16, 20)
def _(p):
    r = P['wood']; q = P['orange']; s = P['steel']
    p.boll(7.5, 7, 4.2, 3.6, ('#f8c49a', '#eba06c', '#d07c4c', '#ae5c3c', '#844034', '#5c2c30'), 1, 4); p.rect(6, 2, 4, 2, '#d07c4c'); p.hl(5, 1, 6, '#eba06c'); p.hl(6, 1, 4, '#844034'); p.hl(4, 7, 7, '#ae5c3c'); p.hl(4, 6, 6, '#f8c49a')
    p.ell(7.5, 11, 6.5, 1.6, s[1]); p.hl(2, 12, 12, s[3]); p.rect(6, 13, 4, 2, s[3]); p.skiva(1, 14, 14, 2, 'wood'); ben(p, (2, 12), 16, 3, 'wood'); p.kontur()


@o('rock', 16, 16)
def _(p):
    s = P['stone']
    p.boll(7.5, 10, 7, 5, 'stone', 1, 4); p.boll(6, 7.5, 4.6, 4, 'stone', 0, 3); p.line(9, 6, 11, 9, s[3]); p.line(11, 9, 10, 12, s[4]); p.hl(3, 14, 9, s[4]); g = P['green']; p.hl(2, 12, 3, g[2]); p.hl(2, 13, 4, g[3]); p.px(3, 11, g[1]); p.px(12, 13, g[2]); p.px(13, 13, g[3]); p.kontur()


@o('rocket_model', 16, 32)
def _(p):
    w = P['white']; r = P['red']; s = P['steel']
    p.rect(5, 6, 6, 15, w[1]); p.vl(5, 6, 15, w[0]); p.vl(10, 6, 15, w[3]); p.vl(9, 6, 15, w[2]); p.rect(6, 3, 4, 3, r[2]); p.rect(7, 1, 2, 2, r[1]); p.vl(9, 3, 3, r[3]); p.hl(5, 6, 6, r[2]); p.px(6, 3, r[0])
    p.ell(7.5, 10, 2.1, 2.1, s[2]); p.rect(7, 9, 2, 2, P['blue'][2]); p.px(7, 9, P['sky'][0]); p.hl(5, 15, 6, r[2]); p.hl(5, 16, 6, r[3])
    p.rect(2, 17, 3, 5, r[2]); p.px(2, 17, None); p.px(3, 17, None); p.px(2, 18, None); p.vl(3, 18, 4, r[1]); p.rect(11, 17, 3, 5, r[3]); p.px(13, 17, None); p.px(12, 17, None); p.px(13, 18, None); p.rect(6, 21, 4, 2, s[3]); p.rect(6, 23, 4, 2, P['orange'][2]); p.rect(7, 23, 2, 4, P['yellow'][1])
    p.skiva(2, 27, 12, 2, 'wood'); p.rect(3, 29, 10, 2, P['wood'][3]); p.kontur()


@o('sculpture', 16, 28)
def _(p):
    t = P['teal']; r = P['red']
    sockel(p); p.boll(6.5, 11, 5.2, 7, 'teal', 0, 4); p.ell(6.5, 11, 1.9, 2.8, None); p.vl(5, 9, 4, t[4]); p.boll(11, 4, 3.4, 3.2, 'red', 0, 3); p.rect(5, 17, 4, 2, t[3]); p.kontur()


@o('shell_bed', 16, 16)
def _(p):
    r = P['sand']; q = P['pink']; w = P['white']
    p.rect(1, 8, 14, 6, w[1]); p.hl(1, 8, 14, w[0]); p.hl(1, 13, 14, w[3]); p.vl(14, 8, 6, w[3]); p.rect(2, 6, 12, 3, r[2]); p.hl(2, 6, 12, r[1])
    for x in (4, 8, 12):
        p.vl(x, 9, 4, w[3])
    p.boll(4.5, 4.8, 2.7, 2.7, 'pink', 0, 3); p.vl(4, 3, 4, q[3]); p.boll(10.5, 5, 3, 2.9, 'white', 0, 3); p.vl(9, 4, 4, P['orange'][1]); p.vl(11, 3, 4, P['orange'][1]); p.px(7, 6, P['orange'][2]); p.px(7, 7, P['orange'][3]); p.kontur()


def konsol(p, f):
    s = P['steel']; g = P['green']; w = P['white']
    p.rect(1, 1, 30, 11, s[3]); p.hl(1, 1, 30, s[1]); p.vl(1, 1, 11, s[2])
    for x in (3, 12, 21):
        p.rect(x, 3, 8, 7, '#1c2440'); p.hl(x, 3, 8, '#101428')
    for i, y in enumerate((7, 6, 4, 6, 8, 7, 5, 6)):
        p.px(3 + (i + f) % 8, y, g[1])
    p.px(13, 8, P['yellow'][1]); p.px(18, 4, w[0]); p.px(14, 5, w[0]); p.rect(15 + f, 5 - f, 2, 3, w[1]); p.px(15 + f, 8 - f, P['orange'][1]); p.px(16 + f, 5 - f, P['red'][2])
    p.boll(24.5, 6.5, 2.4, 2.4, 'teal', 0, 3); p.px(27 - f, 4 + f, w[0])
    p.rect(1, 12, 30, 5, w[1]); p.hl(1, 12, 30, w[0]); p.hl(1, 16, 30, w[3])
    for i, x in enumerate(range(3, 29, 2)):
        p.px(x, 13, P[('red', 'yellow', 'green', 'blue', 'orange')[(i + f) % 5]][2]); p.px(x, 14, P[('blue', 'green', 'red', 'yellow')[(i + 2 * f) % 4]][2 if i % 3 else 1])
    p.rect(2, 17, 28, 5, s[2]); p.hl(2, 17, 28, s[4]); p.vl(29, 17, 5, s[4])
    for x in (4, 13, 22):
        p.rect(x, 18, 6, 3, s[3]); p.hl(x, 20, 6, s[1])
    p.rect(3, 22, 3, 1, s[5]); p.rect(26, 22, 3, 1, s[5]); p.kontur()


o('space_console', 32, 24, 0)(konsol)
o('space_console_2', 32, 24, 1)(konsol)


@o('star_map', 32, 16)
def _(p):
    ram(p, 1, 1, 30, 14, 'wood'); p.rect(3, 3, 26, 10, '#24305e'); p.hl(3, 3, 26, '#182044'); y1 = P['yellow'][0]
    for a in ((6, 10, 9, 7), (9, 7, 13, 8), (13, 8, 15, 5), (20, 5, 24, 6), (24, 6, 26, 10)):
        p.line(*a, '#5a70b0')
    for x, y in ((6, 10), (9, 7), (13, 8), (15, 5), (20, 5), (24, 6), (26, 10)):
        p.px(x, y, '#ffffff'); p.px(x + 1, y, y1)
    for x, y in ((5, 5), (11, 11), (18, 10), (27, 4), (17, 7), (22, 11)):
        p.px(x, y, '#9ab0e8')
    p.kontur()


@o('swim_ring', 16, 12)
def _(p):
    p.boll(7.5, 5.5, 6.4, 4.9, 'red', 1, 4); w = P['white']
    for a in ((6, 1, 4, 3), (6, 8, 4, 3), (1, 5, 4, 2), (11, 5, 4, 2)):
        for y in range(a[1], a[1] + a[3]):
            for x in range(a[0], a[0] + a[2]):
                if p.get(x, y):
                    p.px(x, y, w[0] if y < 7 else w[2])
    p.ell(7.5, 5.5, 2.6, 1.6, None); p.kontur()


@o('telescope', 16, 32)
def _(p):
    q = P['gold']; r = P['oak']
    p.vl(7, 16, 4, P['iron'][1]); p.vl(8, 16, 4, P['iron'][3])
    for a, b, t in ((7, 2, 1), (8, 13, 4)):
        p.line(a, 19, b, 30, r[t]); p.line(a + (1 if b < 7 else -1), 19, b + 1 if b < 7 else b - 1, 30, r[3])
    p.vl(7, 19, 11, r[2]); p.hl(5, 25, 6, r[3])
    # tuben snett uppat hoger
    for i in range(12):
        x = 2 + i; y = 14 - i
        c = 3 if i > 8 else 2
        for k in range(-c, c + 1):
            t = 0 if k == -c else 1 if k < 0 else 2 if k == 0 else 3 if k < c else 4
            p.px(x + (k + 1) // 2 + 0, y + k // 2 + 1 + 0, q[t]); p.px(x + k // 2 + 1, y + (k + 1) // 2 + 1, q[t])
    p.line(11, 2, 14, 5, P['sky'][1]); p.line(12, 2, 14, 4, P['sky'][0]); p.rect(1, 14, 3, 3, P['iron'][3]); p.px(1, 14, P['iron'][1]); p.kontur()


@o('wall_bars', 16, 16)
def _(p):
    r = P['wood']; p.rect(2, 1, 12, 14, P['wood'][5])
    for y in range(2, 15, 3):
        p.hl(3, y, 10, r[0]); p.hl(3, y + 1, 10, r[2])
    for x in (1, 13):
        p.rect(x, 1, 2, 14, r[2]); p.vl(x, 1, 14, r[1]); p.vl(x + 1, 1, 14, r[3])
    p.kontur()


# ================================================================ horsalen
@o('lectern', 16, 24)
def _(p):
    r = P['wood']; w = P['white']
    p.skiva(1, 5, 14, 4, 'wood'); p.rect(4, 3, 7, 4, w[0]); p.hl(5, 4, 5, w[3]); p.hl(5, 5, 4, w[3]); p.hl(4, 6, 7, w[2]); p.vl(13, 1, 4, P['iron'][1]); p.rect(12, 1, 2, 2, P['iron'][3]); p.px(12, 1, P['iron'][1])
    p.rect(3, 9, 10, 12, r[3]); p.vl(3, 9, 12, r[1]); p.vl(12, 9, 12, r[4]); p.hl(3, 9, 10, r[4]); p.rect(5, 11, 6, 7, r[2]); p.hl(5, 11, 6, r[4]); p.vl(5, 11, 7, r[4]); p.hl(5, 17, 6, r[1]); p.rect(7, 13, 2, 3, P['gold'][1]); p.vl(8, 13, 3, P['gold'][3]); p.rect(2, 21, 12, 2, r[2]); p.hl(2, 22, 12, r[4]); p.kontur()


def stortavla(p, text):
    r = P['wood']; b = P['board']; w = P['white']
    ram(p, 1, 1, 62, 21, 'wood'); saker1.griffel(p, 3, 3, 58, 17)
    if text:
        for i, n in enumerate((13, 10, 12, 9, 11)):
            p.hl(6, 6 + i * 2 + (i > 0), n, w[1] if i else P['yellow'][1])
        saker1.skriv(p, 24, 5, 'E=mc', w[0]); p.px(40, 4, w[0]); p.px(41, 5, w[0]); p.px(40, 6, w[0]); p.px(41, 6, w[0]); p.hl(23, 11, 20, P['yellow'][1])
        saker1.skriv(p, 25, 13, 'a+b=x', w[1]); p.vl(47, 5, 13, w[0]); p.hl(47, 17, 12, w[0])
        for i, y in enumerate((15, 14, 12, 9, 7, 6, 7, 9, 12)):
            p.px(48 + i, y, P['pink'][1]); p.px(48 + i, y + 1, P['pink'][2])
        p.px(58, 16, w[0]); p.px(48, 5, w[0])
    else:
        p.hl(10, 8, 10, b[2]); p.hl(13, 9, 10, b[2]); p.hl(36, 14, 14, b[2]); p.hl(34, 15, 10, b[2])
    p.rect(2, 22, 60, 2, r[1]); p.hl(2, 23, 60, r[4]); p.hl(8, 22, 4, w[0]); p.hl(14, 22, 3, P['yellow'][1]); p.hl(19, 22, 2, P['pink'][1]); p.hl(48, 22, 6, P['royal'][2]); p.kontur()


o('lecture_board', 64, 26, True)(stortavla)
o('lecture_board_clean', 64, 26, False)(stortavla)


def stolar(p, y):
    b = P['royal']; s = P['iron']
    for x in (4, 19, 34):
        p.rect(x, y, 10, 6, b[2]); p.hl(x, y, 10, b[0]); p.vl(x, y + 1, 5, b[1]); p.vl(x + 9, y + 1, 5, b[3]); p.hl(x + 1, y + 5, 8, b[3]); p.hl(x + 2, y + 2, 6, b[3]); p.rect(x + 1, y + 6, 8, 2, b[3]); p.hl(x + 1, y + 7, 8, b[4]); p.rect(x + 4, y + 8, 2, 2, s[3]); p.hl(x + 2, y + 10, 6, s[2]) if y < 11 else p.hl(x + 2, y + 9, 6, s[2])


@o('lecture_row', 48, 22)
def _(p):
    r = P['wood']; w = P['white']
    p.skiva(1, 1, 46, 7, 'wood'); p.rect(1, 8, 46, 3, r[3]); p.hl(1, 10, 46, r[4]); p.rect(2, 11, 2, 8, r[3]); p.rect(44, 11, 2, 8, r[4])
    for x, f in ((6, 'blue'), (21, 'red'), (36, 'green')):
        p.rect(x, 3, 6, 4, w[0]); p.hl(x + 1, 4, 4, w[3]); p.hl(x, 6, 6, w[2]); p.vl(x + 7, 3, 3, P[f][2])
    p.rect(30, 3, 3, 3, P['yellow'][2]); p.hl(30, 3, 3, P['yellow'][0]); p.hl(4, 19, 40, P['iron'][2]); stolar(p, 11); p.kontur()


@o('lecture_row_back', 48, 22)
def _(p):
    p.hl(2, 19, 44, P['iron'][2]); p.hl(2, 20, 44, P['iron'][4]); stolar(p, 11); p.kontur()


@o('projector_screen', 48, 26)
def _(p):
    s = P['steel']; w = P['white']
    p.rect(1, 1, 46, 3, s[2]); p.hl(1, 1, 46, s[0]); p.hl(1, 3, 46, s[4]); p.rect(3, 4, 42, 18, w[0]); p.vl(3, 4, 18, INK); p.vl(44, 4, 18, INK); p.rect(3, 22, 42, 2, s[3]); p.hl(3, 22, 42, s[1]); p.hl(23, 24, 2, P['iron'][2]); p.hl(4, 4, 40, w[3])
    p.rect(7, 6, 16, 2, P['royal'][2])
    for i, n in enumerate((13, 10, 12, 8)):
        p.px(7, 11 + i * 2 + 0, P['orange'][2]); p.hl(9, 11 + i * 2, n, w[4])
    p.vl(27, 7, 12, w[4]); p.hl(27, 19, 15, w[4])
    for x, y, f in ((29, 14, 'blue'), (33, 11, 'green'), (37, 8, 'red')):
        p.rect(x, y, 3, 19 - y, P[f][2]); p.vl(x, y, 19 - y, P[f][1])
    p.kontur()


# ================================================================ garden
@o('climber', 48, 44)
def _(p):
    r = P['wood']; b = P['blue']; q = P['yellow']; d = P['red']
    # rutschkanan
    for i in range(23):
        x = 27 + round(i * .78); y = 18 + i
        if y > 39:
            break
        p.rect(x, y, 6, 3, q[2]); p.hl(x, y, 2, q[0]); p.px(x + 5, y, q[4]); p.px(x + 5, y + 1, q[4]); p.px(x + 4, y + 1, q[3])
    p.rect(42, 38, 5, 4, q[2]); p.hl(42, 38, 5, q[1]); p.hl(42, 41, 5, q[4])
    for x in (2, 24):                                        # stolpar
        p.rect(x, 4, 4, 38, r[2]); p.vl(x, 4, 38, r[1]); p.vl(x + 3, 4, 38, r[4])
        p.rect(x, 1, 4, 3, d[2]); p.hl(x, 1, 4, d[1]); p.vl(x + 3, 1, 3, d[3])
    p.rect(6, 7, 18, 9, b[3]); p.hl(6, 7, 18, b[1]); p.hl(6, 8, 18, b[2]); p.hl(6, 14, 18, b[1]); p.hl(6, 15, 18, b[4])
    for x in range(8, 24, 4):
        p.rect(x, 9, 2, 5, b[1]); p.vl(x + 1, 9, 5, b[2])
    p.rect(1, 17, 28, 6, r[2]); p.hl(1, 17, 28, r[0]); p.hl(1, 18, 28, r[1]); p.hl(1, 22, 28, r[4])
    for x in (8, 15, 22):
        p.vl(x, 18, 4, r[3])
    p.rect(7, 23, 16, 2, r[5])
    for x in (9, 19):                                        # stegen
        p.rect(x, 23, 2, 19, b[1]); p.vl(x + 1, 23, 19, b[3])
    for y in (26, 30, 34, 38):
        p.rect(11, y, 8, 2, b[2]); p.hl(11, y, 8, b[0]); p.hl(11, y + 1, 8, b[3])
    p.kontur()


@o('goal', 14, 36)
def _(p):
    w = P['white']
    for y in range(1, 35):
        x0 = max(1, 9 - y // 2) if y < 16 else 1
        for x in range(x0, 11):
            if (x + y) % 3 == 0 or (x - y) % 3 == 0 or x == x0:
                p.px(x, y, w[2] if x > x0 else P['steel'][2])
    p.hl(1, 34, 10, w[3]); p.rect(10, 1, 3, 34, w[0]); p.vl(12, 1, 34, w[3]); p.vl(13, 0, 36, P['iron'][5]); p.hl(9, 0, 5, P['iron'][5]); p.hl(9, 35, 5, P['iron'][5]); p.vl(9, 1, 34, P['iron'][4])


@o('hoop', 20, 44)
def _(p):
    s = P['steel']; w = P['white']; q = P['orange']
    p.rect(8, 12, 3, 29, s[2]); p.vl(8, 12, 29, s[0]); p.vl(10, 12, 29, s[4]); p.rect(4, 40, 12, 3, P['iron'][2]); p.hl(4, 40, 12, P['iron'][1]); p.hl(4, 42, 12, P['iron'][4]); korg(p, 1, 1, 18, 13)
    p.rect(5, 14, 10, 2, q[2]); p.hl(5, 14, 10, q[1]); p.px(14, 15, q[4])
    for j in range(7):
        for i in range(5 + j // 3, 15 - j // 3):
            if (i + j) % 2 == 0:
                p.px(i, 16 + j, w[1])
    p.kontur()


@o('sandbox', 48, 48)
def _(p):
    r = P['wood']; q = P['sand']
    p.rect(1, 1, 46, 46, r[2]); p.rect(1, 1, 46, 4, r[1]); p.hl(1, 1, 46, r[0]); p.vl(1, 1, 41, r[1]); p.rect(44, 5, 3, 37, r[2]); p.vl(46, 1, 41, r[3]); p.rect(4, 5, 40, 36, q[1]); p.rect(4, 5, 40, 3, q[3]); p.vl(4, 5, 36, q[2]); p.vl(43, 5, 36, q[0]); p.rect(1, 41, 46, 3, r[1]); p.hl(1, 41, 46, r[0]); p.rect(1, 44, 46, 3, r[3]); p.hl(1, 44, 46, r[4])
    for x, y in ((3, 2), (44, 2), (3, 42), (44, 42), (24, 2), (24, 42)):
        p.px(x, y, r[4])
    for y in (16, 30):
        p.hl(1, y, 3, r[4]); p.hl(44, y, 3, r[4])
    n = 7
    for i in range(44):
        n = (n * 1103 + 377) % 65521
        x, y = 5 + n % 38, 9 + (n // 38) % 31
        p.px(x, y, q[0] if i % 2 else q[2])
    p.hl(26, 22, 8, q[2]); p.hl(27, 23, 9, q[0]); p.hl(8, 36, 7, q[2]); p.hl(9, 37, 7, q[0])
    # slottet
    x, y = 8, 11
    p.rect(x - 1, y + 10, 16, 2, q[3]); p.rect(x, y + 3, 14, 8, q[2]); p.vl(x, y + 3, 8, q[1]); p.rect(x, y, 4, 11, q[2]); p.vl(x, y, 11, q[0]); p.vl(x + 3, y, 11, q[4]); p.rect(x + 10, y, 4, 11, q[2]); p.vl(x + 10, y, 11, q[0]); p.vl(x + 13, y, 11, q[4]); p.hl(x + 4, y + 3, 6, q[0]); p.rect(x + 5, y + 6, 4, 5, q[4]); p.rect(x + 6, y + 7, 2, 4, q[5])
    for a in (0, 2, 3, 10, 12, 13):
        p.px(x + a, y - 1, q[1])
    p.vl(x + 11, y - 5, 5, r[3]); p.rect(x + 12, y - 5, 3, 2, P['red'][2])
    # hinken, spaden och formen
    d = P['red']; b = P['blue']
    p.ell(33, 14, 4, 1.8, d[4]); p.hl(30, 13, 7, q[3]); p.rect(29, 14, 9, 2, d[2]); p.hl(29, 14, 9, d[0]); p.rect(30, 16, 7, 5, d[2]); p.vl(30, 16, 5, d[1]); p.vl(36, 16, 5, d[4]); p.hl(31, 21, 5, d[4]); p.hl(31, 18, 5, P['yellow'][1])
    p.hl(29, 22, 9, q[3])
    p.line(11, 27, 16, 32, P['yellow'][2]); p.line(11, 28, 16, 33, P['yellow'][4]); p.rect(10, 26, 2, 2, P['yellow'][1]); p.rect(16, 32, 5, 5, b[2]); p.hl(17, 32, 4, b[0]); p.vl(20, 33, 4, b[3]); p.px(16, 36, None) if False else p.px(16, 36, q[1])
    p.boll(33, 33, 4, 3.4, 'pink', 0, 4)
    for a in (31, 33, 35):
        p.vl(a, 31, 5, P['pink'][3])
    p.hl(30, 37, 8, q[3]); p.kontur()


@o('swings', 48, 40)
def _(p):
    r = P['red']; s = P['steel']
    for x0, x1 in ((4, 1), (43, 44)):
        for i in range(34):
            x = round(x0 + (x1 - x0) * i / 33)
            p.rect(x, 5 + i, 3, 1, r[2]); p.px(x, 5 + i, r[1]); p.px(x + 2, 5 + i, r[4])
    for x0, x1 in ((6, 10), (40, 36)):
        for i in range(21):
            x = round(x0 + (x1 - x0) * i / 20)
            p.rect(x, 6 + i, 2, 1, r[3]); p.px(x + 1, 6 + i, r[4])
    p.rect(2, 1, 44, 4, r[2]); p.hl(2, 1, 44, r[0]); p.hl(2, 2, 44, r[1]); p.hl(2, 4, 44, r[4])
    for x in (14, 20, 27, 33):
        p.rect(x, 4, 2, 2, s[1]); p.px(x + 1, 5, s[3])
    p.kontur()


# ================================================================ gatan
def bara_cykel(p, f):
    saker1.cykel(p, 0, 0, f)
    p.kontur()


for n_, f_ in (('bike', 'red'), ('bike_red', 'red'), ('bike_blue', 'blue')):
    o(n_, 20, 16, f_)(bara_cykel)


@o('bike_rack_full', 40, 22)
def _(p):
    s = P['steel']
    p.hl(1, 5, 38, s[1]); p.hl(1, 6, 38, s[3]); p.vl(2, 6, 14, s[1]); p.vl(37, 6, 14, s[3])
    for i, f in enumerate(('red', 'blue', 'green')):
        q = Pix(20, 16); saker1.cykel(q, 0, 0, f); q.kontur(); p.blit(q, i * 10, 1 + i * 2)


@o('bus_stop', 12, 32)
def _(p):
    b = P['royal']; w = P['white']; s = P['steel']; k = P['sky']
    p.rect(5, 12, 2, 18, s[2]); p.vl(5, 12, 18, s[0]); p.vl(6, 12, 18, s[4]); p.rect(2, 29, 8, 2, s[3]); p.hl(2, 29, 8, s[1])
    p.rect(1, 1, 10, 11, b[2]); p.hl(1, 1, 10, b[0]); p.vl(1, 1, 11, b[1]); p.vl(10, 1, 11, b[4]); p.hl(1, 11, 10, b[4]); p.rect(3, 3, 6, 6, P['yellow'][2]); p.hl(3, 3, 6, P['yellow'][0]); p.rect(4, 4, 4, 2, b[4]); p.px(4, 4, k[1]); p.hl(3, 8, 6, P['yellow'][3]); p.px(4, 9, INK); p.px(7, 9, INK)
    p.rect(2, 15, 8, 8, w[0]); p.vl(9, 15, 8, w[3]); p.hl(2, 22, 8, w[3]); p.hl(3, 16, 6, P['red'][2])
    for y in (18, 20):
        p.hl(3, y, 5, w[4])
    p.kontur()


@o('puff', 18, 6)
def _(p):
    s = P['stone']
    p.boll(2, 3, 1.6, 1.6, 'stone', 0, 2); p.boll(8.6, 2.6, 2.4, 2.4, 'stone', 0, 2); p.px(6, 5, s[1])
    for x, y in ((13, 1), (15, 0), (16, 2), (13, 4), (17, 4), (15, 4)):
        p.px(x, y, s[1])


def buss(p, oppen):
    y = P['yellow']; q = P['gold']; b = P['royal']; r = P['red']; k = P['iron']; w = P['white']
    Y = [y[0], y[1], '#ffc93c', '#eda42c', '#c67826', P['yellow'][5]]
    # karossen
    p.rect(1, 3, 82, 29, Y[2]); p.rect(3, 1, 78, 3, Y[1]); p.hl(4, 1, 76, w[0]); p.hl(3, 2, 78, Y[0]); p.hl(1, 4, 82, Y[3]); p.hl(1, 5, 82, Y[3]); p.vl(1, 3, 29, Y[1])
    p.px(1, 3, None)
    # huven
    p.rect(82, 17, 13, 15, Y[2]); p.rect(82, 16, 11, 1, Y[0]); p.hl(82, 17, 12, Y[1]); p.px(94, 17, None); p.vl(94, 18, 14, Y[3])
    p.rect(82, 5, 3, 11, P['sky'][1]); p.vl(82, 5, 11, k[4]); p.px(84, 5, None); p.px(83, 6, '#ffffff'); p.px(83, 7, '#ffffff'); p.vl(83, 12, 3, P['sky'][2]); p.vl(84, 12, 4, P['sky'][3])
    # fonstren
    for x in (5, 17, 29, 41, 53):
        p.rect(x - 1, 8, 12, 12, k[4]); p.rect(x, 9, 10, 10, b[3]); p.rect(x, 9, 10, 2, b[4])
        for i in range(5):
            p.px(x + 7 - i, 11 + i, b[2]); p.px(x + 8 - i, 11 + i, b[1])
        p.hl(x, 19, 10, Y[1])
    # rander
    p.hl(1, 22, 94, k[4]); p.hl(1, 26, 94, k[4]); p.hl(1, 23, 81, Y[1]); p.rect(1, 28, 94, 3, Y[3]); p.hl(1, 31, 94, Y[4])
    # dorren
    p.rect(64, 8, 12, 24, k[4])
    if not oppen:
        p.rect(65, 9, 10, 22, Y[2]); p.vl(65, 9, 22, Y[1]); p.vl(69, 9, 22, k[4]); p.vl(70, 9, 22, k[4]); p.rect(66, 11, 3, 15, b[3]); p.rect(71, 11, 3, 15, b[3]); p.vl(66, 11, 6, b[2]); p.vl(71, 11, 6, b[2]); p.px(67, 12, b[1]); p.px(72, 12, b[1]); p.vl(74, 9, 22, Y[3]); p.hl(65, 30, 10, Y[4])
    else:
        p.rect(65, 9, 10, 22, '#3a2c44'); p.rect(67, 9, 6, 9, '#54405c'); p.vl(65, 9, 22, Y[2]); p.vl(66, 9, 22, b[3]); p.vl(74, 9, 22, Y[3]); p.vl(73, 9, 22, b[4])
        for i, yy in enumerate((22, 25, 28)):
            p.rect(67, yy, 6, 2, P['steel'][2 + (i == 2) * -1]); p.hl(67, yy, 6, P['steel'][1]); p.hl(67, yy + 1, 6, P['steel'][4])
    # lampor, spegel, backljus, grill
    for x in (4, 70):
        p.rect(x, 4, 4, 2, r[2]); p.hl(x, 4, 4, r[1]); p.px(x + 3, 5, r[4])
    p.rect(92, 19, 3, 3, P['white'][0]); p.px(94, 21, Y[0]); p.rect(92, 23, 3, 2, P['orange'][2]); p.rect(1, 24, 2, 3, r[2]); p.px(1, 24, r[1]); p.rect(84, 20, 6, 1, Y[4]); p.rect(84, 24, 6, 1, Y[3])
    p.rect(92, 29, 4, 3, k[2]); p.hl(92, 29, 4, k[0]); p.rect(1, 32, 91, 1, k[3]); p.rect(0, 29, 2, 3, k[2]); p.rect(1, 33, 4, 1, k[2])
    # hjulen
    for cx in (17, 80):
        p.ell(cx, 32, 7.6, 7, k[4])
        p.rect(cx - 8, 33, 17, 7, None)
        p.ell(cx, 33.5, 5.7, 5.6, k[4]); p.ell(cx, 33.5, 4.8, 4.8, k[3]); p.ell(cx, 33.5, 3.1, 3.1, P['steel'][2]); p.ell(cx - .4, 33, 2.1, 2.1, P['steel'][0]); p.px(cx, 33, P['steel'][4]); p.px(cx, 34, P['steel'][4]); p.hl(cx - 3, 29, 3, k[1])
    p.kontur()


o('school_bus', 96, 40, False)(buss)
o('school_bus_door_open', 96, 40, True)(buss)


# cykelstallet inne pa garden far samma cyklar med mellanrum
@o('bike_rack', 32, 18)
def _(p):
    s = P['steel']
    p.hl(1, 6, 30, s[1]); p.hl(1, 7, 30, s[3]); p.vl(1, 7, 10, s[1]); p.vl(30, 7, 10, s[3])
    for i, f in enumerate(('red', 'blue')):
        q = Pix(20, 16); saker1.cykel(q, 0, 0, f); q.kontur(); p.blit(q, i * 12, 1 + i)
