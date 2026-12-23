# -*- coding: utf-8 -*-
"""Mobler och foremal, del 1: klassrummet, elevhalsan, labbet, personalrummet, toaletten, matsalen, biblioteket, korridoren och garden.
Nederkanten pa bilden ar golvet. Bredden ar rutor x 16."""
from kit import Pix, P, C, mix, h, INK, ramp

O = {}


def o(namn, w, hh, *a):
    def d(f):
        p = Pix(w, hh)
        f(p, *a)
        O[namn] = p
        return f
    return d


def ben(p, xs, y, n, r='oak', w=2):
    r = ramp(r)
    for x in xs:
        p.vl(x, y, n, r[2])
        if w > 1:
            p.vl(x + 1, y, n, r[4])


def lada(p, x, y, w, hh, r, knopp='gold', dbl=False):
    """ladfront med infalld kant och knopp"""
    r = ramp(r)
    p.rect(x, y, w, hh, r[2]); p.hl(x, y, w, r[1]); p.hl(x, y + hh - 1, w, r[4]); p.vl(x + w - 1, y, hh, r[3])
    k = ramp(knopp)
    if dbl:
        p.px(x + 1, y + hh // 2, k[1]); p.px(x + w - 2, y + hh // 2, k[1])
    else:
        p.px(x + w // 2 - 1, y + hh // 2, k[0]); p.px(x + w // 2, y + hh // 2, k[2])


def bok(p, x, y, hh, r):
    r = ramp(r)
    p.vl(x, y, hh, r[2]); p.px(x, y, r[1])


BOKF = ['red', 'blue', 'yellow', 'green', 'white', 'purple', 'teal', 'orange', 'royal', 'pink']


def bokrad(p, x, y, w, hh, seed):
    i = 0
    n = seed
    while i < w:
        n = (n * 73 + 41) % 1009
        r = ramp(BOKF[n % len(BOKF)])
        b = 2 if n % 3 and i + 1 < w else 1
        kort = 1 if n % 4 == 0 else 0
        for q in range(b):
            p.vl(x + i + q, y + kort, hh - kort, r[2 if q == 0 else 3])
        p.px(x + i, y + kort, r[1])
        if b == 2 and hh > 3:
            p.px(x + i, y + kort + 1, P['white'][1]) if n % 2 else None
        i += b


def ram(p, x, y, w, hh, r):
    r = ramp(r)
    p.rect(x, y, w, hh, r[2]); p.hl(x, y, w, r[0]); p.vl(x, y, hh, r[1]); p.hl(x, y + hh - 1, w, r[3]); p.vl(x + w - 1, y, hh, r[3])


# ================================================================ klassrummet
@o('desk_student', 16, 20)
def _(p):
    ben(p, (2, 12), 8, 7, 'steel')
    p.skiva(1, 1, 14, 6, 'wood'); p.rect(1, 7, 14, 2, P['wood'][3]); p.hl(1, 8, 14, P['wood'][4])
    p.rect(4, 2, 4, 3, P['white'][0]); p.hl(4, 4, 4, P['white'][2]); p.px(5, 3, P['blue'][2]); p.px(6, 3, P['blue'][2])
    p.line(10, 2, 12, 4, P['yellow'][2]); p.px(12, 4, P['pink'][2])
    # stolen star mot soder
    b = P['royal']
    p.rect(4, 9, 8, 5, b[2]); p.hl(4, 9, 8, b[0]); p.vl(4, 10, 4, b[1]); p.vl(11, 10, 4, b[3]); p.hl(5, 13, 6, b[3]); p.hl(6, 11, 4, b[3])
    p.rect(4, 15, 8, 2, b[3]); p.hl(4, 15, 8, b[2]); p.px(4, 14, P['steel'][3]); p.px(11, 14, P['steel'][4])
    p.vl(4, 17, 2, P['steel'][2]); p.vl(11, 17, 2, P['steel'][3])
    p.kontur()


@o('teacher_desk', 32, 22)
def _(p):
    p.skiva(1, 5, 30, 5, 'wood')
    p.rect(2, 10, 28, 10, P['wood'][3]); p.hl(2, 10, 28, P['wood'][4])
    lada(p, 3, 12, 11, 7, 'wood'); lada(p, 18, 12, 11, 7, 'wood'); p.rect(15, 12, 2, 7, P['wood'][4])
    p.rect(3, 20, 3, 1, P['wood'][4]); p.rect(26, 20, 3, 1, P['wood'][4])
    r = P['red']                                # applet
    p.rect(5, 3, 4, 4, r[2]); p.hl(5, 3, 2, r[1]); p.px(5, 4, r[0]); p.vl(8, 4, 3, r[3]); p.hl(6, 6, 3, r[3]); p.px(6, 2, P['oak'][3]); p.px(7, 1, P['green'][2]); p.px(8, 1, P['green'][1])
    p.rect(11, 6, 5, 3, P['white'][0]); p.hl(12, 7, 3, P['steel'][2]); p.px(16, 7, P['blue'][2]); p.px(17, 8, P['blue'][2])
    for y, x, f in ((6, 19, 'royal'), (4, 20, 'red'), (2, 19, 'green')):
        q = P[f]
        p.rect(x, y, 9, 2, q[2]); p.hl(x, y, 9, q[1]); p.vl(x, y, 2, q[3]); p.hl(x + 2, y + 1, 7, P['white'][1])
    p.kontur()


SIFFER = {'A': ['.#.', '#.#', '###', '#.#', '#.#'], 'B': ['##.', '#.#', '##.', '#.#', '##.'], 'C': ['.##', '#..', '#..', '#..', '.##'], '1': ['.#.', '##.', '.#.', '.#.', '###'],
          '2': ['##.', '..#', '.#.', '#..', '###'], '+': ['...', '.#.', '###', '.#.', '...'], 'E': ['###', '#..', '##.', '#..', '###'], '=': ['...', '###', '...', '###', '...'],
          'm': ['...', '##.', '###', '#.#', '#.#'], 'c': ['...', '.##', '#..', '#..', '.##'], 'x': ['...', '#.#', '.#.', '#.#', '...'], 'a': ['...', '.##', '#.#', '#.#', '.##'],
          'b': ['#..', '##.', '#.#', '#.#', '##.'], 'F': ['###', '#..', '##.', '#..', '#..'], 'P': ['##.', '#.#', '##.', '#..', '#..'], 'D': ['##.', '#.#', '#.#', '#.#', '##.']}


def skriv(p, x, y, s, c):
    for ch in s:
        p.art(x, y, SIFFER[ch], {'#': C(c)})
        x += 4


def griffel(p, x, y, w, hh):
    b = P['board']
    p.rect(x, y, w, hh, b[3]); p.hl(x, y, w, b[4]); p.vl(x, y, hh, b[4]); p.hl(x + 1, y + hh - 1, w - 1, b[2])


@o('blackboard', 32, 16)
def _(p):
    ram(p, 1, 1, 30, 12, 'wood'); griffel(p, 3, 3, 26, 8)
    skriv(p, 4, 4, 'ABC', P['white'][0]); skriv(p, 17, 4, '1+2', P['white'][1])
    p.px(27, 9, P['pink'][1]); p.hl(4, 10, 6, P['board'][1])
    p.hl(2, 13, 28, P['wood'][1]); p.hl(2, 14, 28, P['wood'][4]); p.hl(8, 13, 3, P['white'][0]); p.px(12, 13, P['yellow'][2]); p.hl(20, 13, 4, P['royal'][2])
    p.kontur()


def bild_glob(p, cx, cy, r):
    p.boll(cx, cy, r, r, 'blue', 1, 4)
    g = P['green']
    for x, y, t in ((-2, -3, 1), (-1, -3, 1), (-3, -2, 1), (-2, -2, 2), (-1, -2, 2), (-2, -1, 2), (0, -1, 2), (1, 0, 2), (2, 0, 3), (1, 1, 2), (2, 1, 3), (0, 1, 2), (1, 2, 3), (3, -2, 2), (3, -1, 3), (-3, 2, 3)):
        p.px(round(cx + x), round(cy + y), g[t])


@o('globe', 16, 22)
def _(p):
    bild_glob(p, 7, 6, 5.2)
    q = P['gold']
    for x, y in ((9, 0), (11, 1), (12, 2), (13, 3), (13, 4), (13, 5), (13, 6), (13, 7), (12, 8), (12, 9), (11, 10), (10, 11), (9, 12), (8, 12), (7, 12)):
        p.px(x, y, q[1 if y < 5 else 2 if y < 10 else 3])
    p.rect(6, 13, 4, 1, q[2]); p.px(6, 13, q[1])
    p.skiva(2, 14, 12, 2, 'wood'); p.hl(2, 16, 12, P['wood'][4]); ben(p, (3, 11), 17, 4, 'wood')
    p.hl(5, 18, 6, P['wood'][3])
    p.kontur()


@o('shelf_low', 16, 20)
def _(p):
    p.rect(1, 6, 14, 13, P['wood'][3]); p.vl(1, 6, 13, P['wood'][1]); p.vl(14, 6, 13, P['wood'][4]); p.skiva(1, 3, 14, 4, 'wood')
    for y in (8, 14):
        p.rect(3, y, 10, 4, P['wood'][5]); bokrad(p, 3, y, 10, 4, y * 7)
    p.hl(2, 12, 12, P['wood'][1]); p.hl(2, 13, 12, P['wood'][4]); p.hl(1, 18, 14, P['wood'][4])
    q = P['green']
    p.rect(10, 3, 3, 2, P['orange'][3]); p.hl(10, 3, 3, P['orange'][1]); p.px(10, 2, q[2]); p.px(11, 1, q[1]); p.px(12, 2, q[2]); p.px(11, 2, q[2]); p.px(13, 1, q[1])
    p.rect(3, 3, 5, 1, P['red'][2]); p.hl(3, 4, 5, P['white'][1])
    p.kontur()


# ================================================================ skolskoterskan
@o('nurse_bed', 16, 32)
def _(p):
    s = P['steel']; t = P['teal']; w = P['white']
    p.rect(2, 1, 12, 3, s[2]); p.hl(2, 1, 12, s[0]); p.hl(2, 3, 12, s[3])
    p.rect(2, 4, 12, 23, t[2]); p.vl(2, 4, 23, t[1]); p.vl(13, 4, 23, t[3])
    p.rect(4, 4, 8, 23, w[1]); p.vl(4, 4, 23, w[0]); p.vl(11, 4, 23, w[2])
    p.rect(3, 5, 10, 5, w[0]); p.hl(3, 9, 10, w[2]); p.hl(3, 10, 10, w[3]); p.vl(12, 5, 5, w[2])     # kudden
    for y in (14, 19, 24):
        p.hl(5, y, 5, w[2])
    p.rect(2, 27, 12, 2, t[3]); p.hl(2, 28, 12, t[4]); p.vl(3, 29, 2, s[3]); p.vl(12, 29, 2, s[4])
    p.kontur()


@o('med_cabinet', 16, 26)
def _(p):
    w = P['white']
    p.box(1, 3, 14, 20, 'white', 1); p.skiva(1, 1, 14, 3, 'white'); p.hl(2, 4, 12, w[3])
    r = P['red']
    p.rect(3, 6, 10, 8, w[0]); p.hl(3, 13, 10, w[2]); p.rect(7, 7, 2, 6, r[2]); p.rect(5, 9, 6, 2, r[2]); p.px(7, 7, r[1]); p.hl(5, 9, 2, r[1]); p.vl(8, 11, 2, r[3])
    for y in (15, 19):
        p.rect(3, y, 10, 3, w[1]); p.hl(3, y, 10, w[0]); p.hl(3, y + 2, 10, w[3]); p.hl(7, y + 1, 2, P['steel'][3])
    p.vl(14, 4, 19, w[3]); p.rect(2, 23, 2, 2, P['steel'][3]); p.rect(12, 23, 2, 2, P['steel'][4])
    p.kontur()


@o('sink', 16, 20)
def _(p):
    s = P['sky']; w = P['white']
    p.ell(7.5, 5, 4.6, 4.6, P['steel'][2]); p.ell(7.5, 5, 3.6, 3.6, s[2]); p.px(6, 3, '#ffffff'); p.px(5, 4, '#ffffff'); p.px(7, 3, s[0]); p.px(9, 7, s[3]); p.px(8, 7, s[3]); p.px(6, 4, s[0])
    p.rect(7, 9, 2, 2, P['steel'][1]); p.px(8, 10, P['steel'][3])
    p.rect(2, 11, 12, 4, w[1]); p.hl(2, 11, 12, w[0]); p.hl(4, 12, 8, s[3]); p.hl(5, 12, 6, s[1]); p.hl(3, 14, 10, w[3]); p.vl(13, 12, 2, w[2]); p.px(2, 14, None); p.px(13, 14, None)
    p.rect(6, 15, 4, 4, w[1]); p.vl(6, 15, 4, w[0]); p.vl(9, 15, 4, w[3]); p.hl(6, 15, 4, w[3])
    p.kontur()


@o('eye_chart', 16, 16)
def _(p):
    w = P['white']
    p.rect(3, 1, 10, 14, w[0]); p.vl(12, 1, 14, w[2]); p.hl(3, 14, 10, w[2]); p.hl(3, 1, 10, P['red'][2])
    p.art(6, 3, ['###', '#..', '##.', '#..', '###'], {'#': INK}); p.px(5, 9, INK); p.px(6, 9, INK); p.px(8, 9, INK); p.px(10, 9, INK); p.px(5, 10, INK); p.px(8, 10, INK); p.px(9, 10, INK)
    p.hl(4, 12, 8, P['red'][1])
    for x in range(4, 12, 2):
        p.px(x, 13, w[4])
    p.kontur()


# ================================================================ rektorn
@o('principal_desk', 32, 24)
def _(p):
    d = P['oak']; q = P['gold']; g = P['green']
    p.skiva(1, 8, 30, 5, 'oak'); p.rect(2, 13, 28, 9, d[3]); p.hl(2, 13, 28, d[4])
    lada(p, 3, 15, 8, 6, 'oak'); lada(p, 21, 15, 8, 6, 'oak'); lada(p, 13, 15, 6, 6, 'oak')
    p.rect(10, 9, 12, 3, P['forest'][2]); p.hl(10, 9, 12, P['forest'][1]); p.rect(13, 10, 6, 2, q[2]); p.hl(13, 10, 6, q[1])
    p.rect(3, 2, 8, 4, g[2]); p.hl(4, 1, 6, g[1]); p.hl(3, 2, 3, g[0]); p.vl(10, 2, 4, g[3]); p.hl(3, 5, 8, g[3]); p.rect(6, 6, 2, 2, q[2]); p.hl(4, 8, 6, q[1]); p.hl(4, 9, 6, q[3])      # lampan
    p.rect(23, 2, 6, 3, q[1]); p.hl(23, 1, 6, q[0]); p.vl(28, 2, 3, q[3]); p.px(22, 2, q[2]); p.px(29, 2, q[3]); p.hl(24, 5, 4, q[2]); p.rect(25, 6, 2, 2, q[2]); p.hl(23, 8, 6, d[4]); p.hl(23, 9, 6, d[2])   # pokalen
    p.rect(3, 22, 3, 1, d[4]); p.rect(26, 22, 3, 1, d[4])
    p.kontur()


def skap_tra(p, hh, r='oak'):
    r = ramp(r)
    p.rect(1, 3, 14, hh - 4, r[2]); p.vl(1, 3, hh - 4, r[1]); p.vl(14, 3, hh - 4, r[4]); p.skiva(1, 1, 14, 3, r); p.hl(2, 4, 12, r[4]); p.hl(1, hh - 2, 14, r[4])


@o('trophy_case', 16, 28)
def _(p):
    skap_tra(p, 28); q = P['gold']; s = P['sky']
    p.rect(3, 5, 10, 13, s[2]); p.vl(3, 5, 13, s[3]); p.hl(3, 5, 10, s[4])
    for y in (10, 15):
        p.hl(3, y, 10, P['oak'][1]); p.hl(3, y + 1, 10, P['oak'][4])
    p.hl(6, 6, 4, q[0]); p.hl(6, 7, 4, q[1]); p.px(5, 7, q[2]); p.px(10, 7, q[3]); p.hl(7, 8, 2, q[2]); p.hl(6, 9, 4, q[3])
    p.vl(4, 12, 2, q[1]); p.hl(4, 14, 2, q[3]); p.px(5, 12, q[2]); p.rect(9, 12, 3, 2, P['steel'][1]); p.px(11, 13, P['steel'][3]); p.hl(9, 14, 3, P['steel'][4])
    p.px(5, 17, P['red'][2]); p.px(4, 17, P['white'][0]); p.px(9, 17, q[1]); p.px(10, 17, q[2])
    p.px(11, 6, '#ffffff'); p.px(10, 7, None) if False else None; p.px(12, 8, s[0])
    lada(p, 3, 19, 5, 6, 'oak'); lada(p, 8, 19, 5, 6, 'oak')
    p.kontur()


@o('flag_stand', 16, 28)
def _(p):
    q = P['gold']; b = P['royal']; g = P['yellow']
    p.vl(3, 1, 25, q[1]); p.vl(4, 1, 25, q[3]); p.hl(2, 2, 13, q[2]); p.hl(2, 1, 13, q[1]); p.px(3, 0, q[0]); p.hl(1, 26, 6, q[2]); p.hl(1, 25, 5, q[1])
    p.rect(5, 3, 9, 13, b[2]); p.vl(5, 3, 13, b[1]); p.vl(13, 3, 13, b[3]); p.vl(9, 11, 5, b[3])
    for x in (5, 8, 9, 13):
        p.px(x, 16, b[3])
    p.px(6, 16, b[2]); p.px(12, 16, b[3])
    p.art(6, 4, ['a.....a', 'aaaaaaa', 'akabaka', 'aabcbaa', '.abbba.'], {'a': g[1], 'k': INK, 'b': g[2], 'c': P['orange'][2]})    # ugglan
    p.art(6, 10, ['ww.ww', 'wwwww', '.www.'], {'w': P['white'][1]})
    p.kontur()


@o('diploma', 16, 16)
def _(p):
    ram(p, 1, 2, 14, 12, 'gold'); w = P['white']
    p.rect(3, 4, 10, 8, w[0]); p.hl(3, 4, 10, w[2]); p.hl(5, 6, 6, P['royal'][2]); p.hl(4, 8, 7, w[3]); p.hl(4, 10, 4, w[3]); p.rect(10, 9, 2, 2, P['red'][2]); p.px(10, 9, P['red'][1]); p.px(10, 11, P['red'][3])
    p.kontur()


# ================================================================ psykologen och kuratorn
def soffa(p, w, r, kuddar, slit=False, y0=1):
    r = ramp(r)
    p.rect(3, y0, w - 6, 9, r[2]); p.hl(3, y0, w - 6, r[0]); p.hl(3, y0 + 1, w - 6, r[1])
    if w > 20:
        p.vl(w // 2 - 1, y0 + 1, 8, r[3]); p.vl(w // 2, y0 + 2, 7, r[1])
    p.hl(4, y0 + 8, w - 8, r[4])
    p.rect(4, y0 + 9, w - 8, 4, r[1]); p.hl(4, y0 + 9, w - 8, r[0]); p.hl(4, y0 + 12, w - 8, r[2])
    if w > 20:
        p.vl(w // 2 - 1, y0 + 9, 4, r[3])
    p.rect(3, y0 + 13, w - 6, 3, r[3]); p.hl(3, y0 + 15, w - 6, r[4])
    for x, t in ((1, 0), (w - 4, 1)):
        p.rect(x, y0 + 5, 3, 11, r[2 + t]); p.hl(x, y0 + 5, 3, r[0 + t]); p.vl(x, y0 + 6, 10, r[1 + t]); p.hl(x, y0 + 15, 3, r[4])
    for x, f in kuddar:
        q = P[f]
        p.rect(x, y0 + 4, 5, 5, q[2]); p.hl(x, y0 + 4, 4, q[0]); p.vl(x, y0 + 4, 5, q[1]); p.vl(x + 4, y0 + 5, 4, q[3]); p.hl(x + 1, y0 + 8, 4, q[3]); p.px(x + 2, y0 + 6, q[3])
    d = P['oak']
    p.rect(2, y0 + 16, 2, 2, d[3]); p.rect(w - 4, y0 + 16, 2, 2, d[4])
    if slit:
        p.rect(20, y0 + 3, 4, 4, P['red'][2]); p.px(21, y0 + 4, P['white'][1]); p.px(23, y0 + 6, P['white'][1]); p.px(20, y0 + 3, P['red'][1]); p.hl(6, y0 + 10, 3, r[2]); p.px(15, y0 + 14, P['red'][2])
    p.kontur()


@o('couch', 32, 20)
def _(p):
    soffa(p, 32, 'purple', ((6, 'yellow'), (21, 'teal')))


@o('armchair', 16, 20)
def _(p):
    soffa(p, 16, 'purple', ((5, 'yellow'),))


@o('sofa_staff', 32, 20)
def _(p):
    soffa(p, 32, 'forest', ((7, 'yellow'),), True)


@o('floor_lamp', 16, 28)
def _(p):
    y = P['yellow']; s = P['iron']
    p.vl(7, 10, 15, s[1]); p.vl(8, 10, 15, s[3])
    for j in range(9):
        a = 4 - (j + 1) // 3
        x0, w = 3 + max(0, 2 - j // 3), 10 - 2 * max(0, 2 - j // 3)
        p.hl(x0, 1 + j, w, y[2]); p.hl(x0, 1 + j, w * 2 // 3, y[1]); p.hl(x0 + 1, 1 + j, 2, y[0]); p.px(x0 + w - 1, 1 + j, y[3])
    p.hl(3, 9, 10, y[3]); p.rect(4, 25, 8, 2, s[2]); p.hl(5, 24, 6, s[1]); p.hl(4, 26, 8, s[3]); p.px(9, 10, y[2]); p.px(9, 11, y[2])
    p.kontur()


@o('painting_calm', 16, 16)
def _(p):
    ram(p, 1, 2, 14, 12, 'gold'); b = P['blue']
    p.rect(3, 4, 10, 8, P['sky'][2]); p.hl(3, 8, 10, b[2]); p.hl(3, 9, 10, b[3]); p.hl(3, 10, 10, b[2]); p.hl(3, 11, 10, b[3]); p.hl(4, 5, 3, '#ffffff'); p.hl(5, 6, 4, P['sky'][0]); p.px(11, 5, P['yellow'][1])
    p.hl(5, 9, 2, b[1]); p.hl(9, 10, 3, b[1]); p.px(9, 7, P['white'][0]); p.px(9, 6, P['white'][0]); p.hl(8, 8, 3, P['red'][2])
    p.kontur()


@o('round_table', 32, 24)
def _(p):
    r = P['wood']
    for x, f in ((1, 0), (27, 1)):                                # stolarna
        p.vl(x + (0 if not f else 3), 4, 17, r[1 if not f else 3]); p.vl(x + (1 if not f else 2), 4, 13, r[2]); p.hl(x, 3, 4, r[0] if not f else r[1])
        p.rect(x, 13, 4, 2, P['yellow'][2]); p.hl(x, 13, 4, P['yellow'][1]); p.hl(x, 15, 4, r[4]); p.vl(x + (3 if not f else 0), 16, 6, r[3]); p.vl(x + (0 if not f else 3), 16, 6, r[2])
    p.ell(15.5, 9.5, 9.6, 5.6, r[3]); p.ell(15.5, 8.5, 9.6, 5.2, r[1]); p.ell(14.5, 7.5, 7.0, 3.4, mix(r[1], r[0], .5))
    p.rect(13, 14, 6, 5, r[4]); p.rect(13, 14, 2, 5, r[2]); p.rect(10, 19, 12, 2, r[3]); p.hl(10, 19, 12, r[2])
    t = P['teal']
    p.rect(13, 3, 6, 4, t[2]); p.hl(14, 2, 4, t[1]); p.px(13, 3, t[1]); p.vl(18, 3, 4, t[3]); p.px(15, 1, t[0]); p.px(19, 4, t[2]); p.px(20, 3, t[2]); p.px(12, 4, t[3])
    for x in (9, 20):
        p.rect(x, 9, 3, 2, P['white'][0]); p.hl(x, 9, 3, P['oak'][2]); p.hl(x, 11, 3, P['white'][3])
    p.px(15, 10, P['pink'][2]); p.px(16, 10, P['pink'][1])
    p.kontur()


@o('beanbag', 16, 16)
def _(p):
    p.boll(7.5, 9.5, 7, 5.6, 'blue', 1, 4); p.boll(6.5, 5.5, 4.6, 4.4, 'blue', 0, 3)
    b = P['blue']
    p.hl(5, 9, 7, b[3]); p.hl(6, 10, 6, b[4]); p.px(12, 8, b[3]); p.px(6, 1, b[1]); p.px(7, 1, b[2]); p.hl(4, 14, 7, b[4])
    p.kontur()


@o('toy_shelf', 16, 24)
def _(p):
    r = P['wood']; d = P['oak']
    p.rect(1, 10, 14, 13, r[3]); p.vl(1, 10, 13, r[1]); p.vl(14, 10, 13, r[4]); p.skiva(1, 8, 14, 3, 'wood')
    for y in (12, 18):
        p.rect(3, y, 10, 4, r[5])
    p.hl(2, 16, 12, r[1]); p.hl(2, 17, 12, r[4]); p.hl(1, 22, 14, r[4])
    p.rect(3, 13, 4, 3, P['blue'][2]); p.hl(3, 13, 4, P['blue'][1]); p.rect(3, 15, 4, 1, P['white'][1]); p.rect(9, 13, 3, 3, P['yellow'][2]); p.px(9, 13, P['yellow'][0]); p.px(10, 14, P['red'][2])
    p.rect(4, 19, 3, 3, P['pink'][1]); p.px(4, 18, P['pink'][1]); p.px(6, 18, P['pink'][2]); p.px(4, 20, INK); p.px(6, 20, INK); p.rect(8, 20, 2, 2, P['green'][2]); p.rect(10, 20, 2, 2, P['red'][2]); p.rect(9, 18, 2, 2, P['yellow'][2])
    p.rect(5, 4, 6, 5, d[1]); p.rect(4, 1, 8, 5, d[1]); p.hl(5, 1, 5, d[0]); p.px(4, 0, d[2]); p.px(5, 0, d[1]); p.px(10, 0, d[2]); p.px(11, 0, d[3]); p.vl(11, 1, 5, d[2]); p.vl(10, 6, 3, d[2]); p.px(6, 3, INK); p.px(9, 3, INK); p.rect(7, 4, 2, 2, d[0]); p.px(7, 4, INK); p.px(6, 7, d[0]); p.px(7, 7, d[0])   # nallen
    p.px(4, 7, d[2]); p.px(11, 7, d[3])
    p.kontur()


# ================================================================ labbet
def labbank(p, f):
    s = P['steel']; w = P['white']; g = P['green']; pu = P['purple']; sk = P['sky']
    p.skiva(1, 11, 30, 4, 'white'); p.rect(2, 15, 28, 7, s[3]); p.hl(2, 15, 28, s[4])
    for x in (3, 10, 17, 24):
        p.rect(x, 16, 5 if x < 24 else 5, 5, s[2]); p.hl(x, 16, 5, s[1]); p.hl(x, 20, 5, s[3]); p.px(x + (3 if x in (3, 17) else 1), 18, P['teal'][1])
    p.rect(3, 22, 2, 1, s[5]); p.rect(27, 22, 2, 1, s[5])
    p.art(4, 2, ['..www..', '..scs..', '..scs..', '.sccss.', 'sggggGs', 'gghgggG', 'gGGGGGG'][0:7], {'w': w[0], 's': sk[1], 'c': sk[0], 'g': g[2], 'G': g[3], 'h': g[0]})
    p.hl(4, 9, 7, g[4]); p.hl(4, 10, 7, w[3])
    p.art(21, 1, ['..www..', '..scs..', '..scs..', '.sccss.', 'sppppPs', 'pphpppP', 'ppppppP', '.PPPPP.'], {'w': w[0], 's': sk[1], 'c': sk[0], 'p': pu[2], 'P': pu[3], 'h': pu[0]})
    p.hl(21, 9, 7, P['iron'][2]); p.hl(22, 10, 5, P['iron'][3])
    for i, x in enumerate((13, 15, 17)):
        c1 = (P['red'], P['blue'], P['yellow'])[i]
        p.vl(x, 4, 7, sk[1]); p.vl(x, 7, 3, c1[2]); p.px(x, 4, w[0])
    p.hl(12, 6, 7, P['wood'][1]); p.hl(12, 10, 7, P['wood'][3]); p.vl(12, 6, 5, P['wood'][2]); p.vl(18, 6, 5, P['wood'][3])
    p.kontur()
    # bubblor
    for x, y in (((7, 1), (24, 5)) if f == 0 else ((6, 0), (25, 0), (8, 6))):
        p.px(x, y, g[1] if x < 12 else pu[0])


@o('lab_bench', 32, 24)
def _(p):
    labbank(p, 0)


@o('lab_bench_2', 32, 24)
def _(p):
    labbank(p, 1)


@o('computer_desk', 16, 24)
def _(p):
    w = P['white']; g = P['green']
    p.skiva(1, 12, 14, 3, 'wood'); p.hl(1, 15, 14, P['wood'][4]); p.rect(2, 16, 12, 2, P['wood'][3]); ben(p, (2, 12), 16, 7, 'wood')
    p.box(2, 1, 12, 10, 'white', 2); p.rect(4, 3, 8, 6, P['board'][4]); p.hl(4, 3, 8, '#16201f'); p.hl(5, 4, 3, g[1]); p.hl(5, 6, 5, g[2]); p.px(5, 7, g[1]); p.px(12, 9, g[1]); p.px(11, 3, P['board'][1])
    p.rect(5, 11, 6, 1, w[4]); p.rect(3, 12, 8, 2, w[1]); p.hl(3, 13, 8, w[3])
    for x in range(4, 11, 2):
        p.px(x, 12, w[3])
    p.px(12, 13, w[0])
    p.kontur()


@o('whiteboard', 32, 16)
def _(p):
    ram(p, 1, 1, 30, 12, 'steel'); w = P['white']
    p.rect(3, 3, 26, 8, w[0]); p.hl(3, 3, 26, w[2]); b = P['royal'][2]
    skriv(p, 5, 4, 'E=mc', b); p.px(21, 3, b); p.px(22, 4, b); p.hl(21, 5, 2, b) if False else None
    r = P['red'][2]
    p.vl(24, 4, 6, w[4]); p.hl(24, 9, 5, w[4]); p.px(25, 8, r); p.px(26, 7, r); p.px(27, 5, r); p.px(28, 4, r); p.px(27, 6, r)
    p.hl(3, 13, 26, P['steel'][1]); p.hl(3, 14, 26, P['steel'][4]); p.hl(8, 13, 3, P['red'][2]); p.hl(13, 13, 3, P['green'][3]); p.hl(19, 13, 4, P['royal'][2])
    p.kontur()


@o('bookstack', 16, 18)
def _(p):
    for y, x, w, f in ((14, 2, 12, 'royal'), (11, 3, 12, 'red'), (8, 1, 12, 'green'), (5, 3, 11, 'yellow'), (2, 2, 9, 'purple')):
        q = P[f]
        p.rect(x, y, w, 3, q[2]); p.hl(x, y, w, q[1]); p.vl(x, y, 3, q[3]); p.hl(x + 2, y + 1, w - 2, P['white'][1]); p.px(x + w - 1, y + 1, P['white'][3]); p.hl(x, y + 2, w, q[3])
    p.kontur()


# ================================================================ personalrummet
@o('coffee_machine', 16, 26)
def _(p):
    r = P['red']; s = P['iron']
    p.rect(1, 13, 14, 12, P['wood'][3]); p.skiva(1, 11, 14, 3, 'white'); p.hl(2, 14, 12, P['wood'][4]); lada(p, 2, 15, 12, 8, 'wood'); p.px(7, 19, P['wood'][2]); p.px(8, 19, P['wood'][2]); p.px(12, 19, P['gold'][0])
    p.rect(2, 1, 9, 11, r[2]); p.hl(2, 1, 9, r[0]); p.vl(2, 1, 11, r[1]); p.vl(10, 1, 11, r[3]); p.hl(3, 3, 3, P['yellow'][1]); p.px(8, 3, P['green'][1])
    p.rect(3, 5, 7, 6, s[4]); p.hl(5, 5, 3, s[1]); p.rect(4, 7, 5, 4, P['sky'][2]); p.rect(4, 8, 5, 3, P['dark'][3]); p.hl(4, 8, 5, P['oak'][2]); p.px(4, 7, '#ffffff')
    p.rect(12, 9, 3, 3, P['white'][0]); p.hl(12, 9, 3, P['dark'][2]); p.px(14, 11, P['white'][3])
    p.kontur()


@o('fridge', 16, 30)
def _(p):
    w = P['white']
    p.box(1, 1, 14, 26, 'white', 1); p.vl(14, 1, 26, w[3]); p.vl(13, 1, 26, w[2]); p.hl(1, 1, 14, w[0]); p.hl(2, 9, 12, w[4]); p.hl(2, 10, 12, w[0]); p.vl(12, 5, 3, P['steel'][3]); p.vl(12, 12, 5, P['steel'][3])
    p.rect(3, 4, 3, 3, P['yellow'][1]); p.hl(3, 6, 3, P['yellow'][2]); p.px(8, 5, P['green'][2]); p.px(9, 5, P['green'][1]); p.px(8, 4, P['red'][2])
    p.rect(3, 12, 3, 4, P['pink'][1]); p.px(4, 13, P['red'][2]); p.rect(7, 13, 4, 3, P['sky'][2]); p.px(8, 14, '#ffffff'); p.rect(4, 18, 4, 4, P['yellow'][1]); p.px(5, 19, P['orange'][2]); p.px(6, 20, P['green'][2]); p.rect(9, 18, 2, 3, w[0]); p.hl(9, 19, 2, w[3])
    p.hl(1, 26, 14, w[3]); p.rect(2, 27, 3, 2, P['iron'][3]); p.rect(11, 27, 3, 2, P['iron'][4])
    p.kontur()


@o('staff_table', 32, 22)
def _(p):
    t = P['teal']
    p.skiva(1, 6, 30, 5, 'wood'); p.rect(1, 11, 30, 2, P['wood'][3]); p.hl(1, 12, 30, P['wood'][4]); ben(p, (2, 28), 13, 7, 'wood')
    p.rect(12, 2, 7, 7, P['sky'][1]); p.hl(12, 1, 7, P['red'][2]); p.hl(13, 0, 5, P['red'][1]); p.vl(18, 2, 7, P['sky'][3])                                 # kakburken
    for x, y in ((13, 5), (15, 4), (14, 7), (16, 6), (17, 7), (15, 8), (13, 8)):
        p.px(x, y, P['wood'][2]); p.px(x, y - 1, P['wood'][1]) if (x + y) % 2 else None
    p.rect(5, 7, 3, 2, P['white'][0]); p.hl(5, 7, 3, P['dark'][2]); p.rect(23, 7, 4, 2, P['white'][0]); p.hl(24, 7, 2, P['pink'][2])
    for x in (4, 18):
        p.rect(x, 11, 10, 6, t[2]); p.hl(x, 11, 10, t[0]); p.vl(x, 12, 5, t[1]); p.vl(x + 9, 12, 5, t[3]); p.hl(x + 1, 16, 8, t[3]); p.rect(x, 18, 10, 1, t[3]); p.vl(x + 1, 17, 4, P['steel'][2]); p.vl(x + 8, 17, 4, P['steel'][4])
    p.kontur()


@o('toilet_stall', 16, 28)
def _(p):
    w = P['white']; y = P['yellow']
    p.rect(1, 1, 14, 25, w[1]); p.hl(1, 1, 14, w[0]); p.vl(1, 1, 25, w[0]); p.vl(14, 1, 25, w[3]); p.hl(2, 3, 12, w[3])
    p.rect(3, 4, 10, 21, '#4a3a4a'); p.rect(3, 20, 10, 5, '#6a92c8'); p.rect(9, 14, 4, 4, w[1]); p.hl(9, 14, 4, w[0]); p.rect(10, 18, 3, 4, w[2]); p.rect(9, 9, 4, 4, w[1]); p.vl(12, 9, 13, w[3])
    p.rect(3, 4, 6, 21, y[2]); p.vl(3, 4, 21, y[1]); p.vl(8, 4, 21, y[4]); p.hl(3, 4, 6, y[0]); p.rect(4, 7, 3, 6, y[3]); p.hl(4, 12, 3, y[1]); p.vl(6, 7, 6, y[1]); p.rect(4, 16, 3, 6, y[3]); p.hl(4, 21, 3, y[1]); p.vl(6, 16, 6, y[1])
    p.px(7, 14, w[0]); p.px(7, 15, P['iron'][2]); p.px(5, 5, P['red'][2])
    p.rect(1, 26, 2, 1, w[4]); p.rect(13, 26, 2, 1, w[4])
    p.kontur()


# ================================================================ matsalen
@o('cafe_table', 32, 22)
def _(p):
    r = P['wood']; w = P['white']
    p.rect(3, 1, 26, 3, r[2]); p.hl(3, 1, 26, r[0]); p.hl(3, 3, 26, r[3])                  # bortre banken
    p.skiva(1, 5, 30, 8, 'white'); p.rect(1, 13, 30, 1, w[3])
    p.rect(4, 7, 8, 4, P['teal'][2]); p.hl(4, 7, 8, P['teal'][0]); p.hl(4, 10, 8, P['teal'][3]); p.rect(5, 8, 3, 2, w[0]); p.px(6, 8, P['green'][2]); p.px(7, 9, P['orange'][2]); p.rect(10, 8, 1, 2, P['sky'][1])
    p.rect(20, 8, 8, 4, P['orange'][2]); p.hl(20, 8, 8, P['orange'][0]); p.hl(20, 11, 8, P['orange'][3]); p.rect(21, 9, 3, 2, w[0]); p.px(22, 9, P['red'][2]); p.px(23, 10, P['yellow'][2]); p.px(26, 9, P['green'][1])
    p.rect(15, 4, 3, 5, P['sky'][1]); p.rect(15, 6, 3, 3, P['blue'][2]); p.px(15, 4, '#ffffff'); p.vl(17, 5, 4, P['blue'][3])
    p.rect(2, 14, 28, 4, r[2]); p.hl(2, 14, 28, r[0]); p.hl(2, 15, 28, r[1]); p.hl(2, 17, 28, r[4])
    for x in (4, 25):
        p.rect(x, 18, 3, 2, P['iron'][2]); p.px(x + 2, 19, P['iron'][4]); p.hl(x, 20, 3, P['iron'][4])
    p.kontur()


@o('food_counter', 32, 26)
def _(p):
    s = P['steel']; k = P['sky']; w = P['white']
    p.rect(1, 1, 30, 2, s[1]); p.hl(1, 1, 30, s[0]); p.hl(1, 2, 30, s[3])
    p.rect(2, 3, 28, 6, k[2]); p.hl(2, 3, 28, k[3]); p.vl(1, 2, 12, s[2]); p.vl(30, 2, 12, s[4]); p.vl(15, 2, 7, s[1]); p.vl(16, 2, 7, s[3])
    for x in (5, 20):
        for i in range(4):
            p.px(x + 3 - i, 4 + i, '#ffffff'); p.px(x + 6 - i, 4 + i, k[0])
    p.rect(2, 9, 28, 5, s[3]); p.hl(2, 9, 28, s[4])
    for x, f, g2 in ((3, 'yellow', 'orange'), (12, 'green', 'forest'), (21, 'red', 'wine')):
        p.rect(x, 9, 8, 4, P[f][2]); p.hl(x, 9, 8, P[f][3])
        for i, y in ((1, 10), (4, 10), (6, 11), (2, 12), (5, 12)):
            p.px(x + i, y, P[f][0 if i % 2 else 1]); p.px(x + (i + 1) % 8, y, P[g2][2])
    p.hl(1, 14, 30, s[0]); p.hl(1, 15, 30, s[2]); p.rect(1, 16, 30, 8, w[1]); p.vl(1, 16, 8, w[0]); p.vl(30, 16, 8, w[3]); p.rect(1, 18, 30, 3, P['red'][2]); p.hl(1, 18, 30, P['red'][1]); p.hl(1, 20, 30, P['red'][3]); p.hl(1, 23, 30, w[3])
    p.rect(2, 24, 3, 1, s[5]); p.rect(27, 24, 3, 1, s[5])
    p.kontur()


# ================================================================ biblioteket
@o('bookshelf_tall', 16, 30)
def _(p):
    skap_tra(p, 30)
    for i, y in enumerate((5, 11, 17, 23)):
        p.rect(3, y, 10, 5, P['oak'][5]); bokrad(p, 3, y + 1, 10, 4, 17 + i * 31)
        p.hl(2, y + 5, 12, P['oak'][1])
    p.hl(1, 28, 14, P['oak'][4])
    p.kontur()


@o('reading_table', 32, 20)
def _(p):
    g = P['green']; q = P['gold']; w = P['white']
    p.skiva(1, 7, 30, 5, 'wood'); p.rect(1, 12, 30, 2, P['wood'][3]); p.hl(1, 13, 30, P['wood'][4]); ben(p, (2, 28), 14, 5, 'wood'); p.hl(4, 16, 24, P['wood'][4])
    p.rect(11, 1, 9, 4, g[2]); p.hl(12, 0, 7, g[1]); p.hl(11, 1, 4, g[0]); p.vl(19, 1, 4, g[3]); p.hl(11, 4, 9, g[3]); p.rect(15, 5, 2, 3, q[2]); p.vl(15, 5, 3, q[1]); p.hl(13, 8, 6, q[1]); p.hl(13, 9, 6, q[3])
    p.rect(3, 8, 7, 3, w[0]); p.vl(6, 8, 3, w[3]); p.hl(4, 9, 2, w[3]); p.hl(7, 9, 2, w[3]); p.hl(3, 11, 7, P['royal'][3])
    p.rect(22, 7, 7, 2, P['red'][2]); p.hl(23, 8, 6, w[1]); p.rect(23, 5, 6, 2, P['royal'][2]); p.hl(24, 6, 5, w[1]); p.hl(23, 5, 6, P['royal'][1])
    p.kontur()


# ================================================================ korridoren
def skap(p, f, dorrar=2):
    r = P[f]
    p.rect(1, 3, 14, 23, r[2]); p.vl(1, 3, 23, r[1]); p.vl(14, 3, 23, r[4]); p.rect(1, 1, 14, 3, r[1]); p.hl(1, 1, 14, r[0]); p.hl(2, 4, 12, r[4]); p.hl(1, 25, 14, r[4])
    p.rect(2, 26, 2, 1, P['iron'][3]); p.rect(12, 26, 2, 1, P['iron'][4])
    return r


def skap_fram(p, f):
    r = skap(p, f)
    p.vl(7, 5, 20, r[4]); p.vl(8, 5, 20, r[1])
    for x in (3, 10):
        for y in (7, 9, 11):
            p.hl(x, y, 3, r[4]); p.hl(x, y + 1, 3, r[1])
        p.hl(x, 14, 2, P['white'][0]); p.hl(x, 15, 2, P['white'][3])
    p.vl(6, 16, 2, P['steel'][1]); p.vl(13, 16, 2, P['steel'][1]); p.px(6, 17, P['steel'][3]); p.px(13, 17, P['steel'][3]); p.hl(2, 24, 5, r[3]); p.hl(9, 24, 5, r[3])
    p.kontur()


def innehall(p, x, w):
    p.rect(x, 5, w, 20, '#3a2838'); p.rect(x, 5, w, 1, '#241826')
    for i, f in enumerate(('red', 'yellow', 'teal', 'white')[:w - 1]):
        p.vl(x + i, 7, 4, P[f][2]); p.px(x + i, 7, P[f][0])
    p.hl(x, 11, w, P['steel'][2]); p.px(x + w // 2, 13, P['steel'][3]); p.rect(x, 19, w, 6, P['purple'][2]); p.hl(x, 19, w, P['purple'][0]); p.hl(x, 24, w, P['purple'][4]); p.px(x + 1, 21, P['yellow'][1])


def skap_oppen(p, f):
    r = skap(p, f)
    p.vl(6, 5, 20, r[4]); p.vl(3, 16, 2, P['steel'][1])
    for y in (7, 9, 11):
        p.hl(2, y, 3, r[4]); p.hl(2, y + 1, 3, r[1])
    innehall(p, 7, 4); p.rect(11, 5, 3, 20, r[3]); p.vl(11, 5, 20, r[1]); p.vl(13, 5, 20, r[4]); p.vl(12, 14, 2, P['white'][1])
    p.kontur()


def skap_sida(p, f, oppen=False):
    r = skap(p, f)
    p.rect(2, 5, 8, 9, r[2]); p.hl(2, 14, 8, r[1]); p.hl(2, 15, 8, r[4])
    for x, y in ((3, 6), (8, 6), (3, 22), (8, 22)):
        p.px(x, y, r[4]); p.px(x, y - 1, r[1])
    p.vl(10, 5, 20, r[4]); p.rect(11, 5, 3, 20, r[3])
    if oppen:
        innehall(p, 10, 2); p.vl(12, 5, 20, r[1]); p.vl(13, 5, 20, r[4])
    for y in (7, 9, 11):
        p.hl(12, y, 2, r[4])
    p.vl(12, 16, 2, P['steel'][1])
    p.kontur()


def skap_bak(p, f):
    r = skap(p, f)
    for x, y in ((3, 6), (12, 6), (3, 23), (12, 23)):
        p.px(x, y, P['steel'][2])
    for y in (16, 18, 20):
        p.hl(5, y, 6, r[4]); p.hl(5, y + 1, 6, r[1])
    p.vl(8, 6, 8, r[3])
    p.kontur()


for f_, r_ in (('red', 'red'), ('blue', 'blue'), ('green', 'green')):
    o('locker_' + f_, 16, 28, r_)(skap_fram)
    o('locker_%s_open' % f_, 16, 28, r_)(skap_oppen)
    o('locker_%s_side' % f_, 16, 28, r_)(skap_sida)
    o('locker_%s_side_open' % f_, 16, 28, r_, True)(skap_sida)
    o('locker_%s_back' % f_, 16, 28, r_)(skap_bak)


def lov(p, cx, cy, rx, ry, r='green', seed=1):
    """lovklump: rund volym med bladklungor"""
    q = ramp(r)
    p.boll(cx, cy, rx, ry, r, 1, 4)
    n = seed
    for _ in range(int(rx * ry * 0.45)):
        n = (n * 1103 + 377) % 65521
        x = int(cx - rx + (n % 97) / 97 * 2 * rx); y = int(cy - ry + ((n // 97) % 89) / 89 * 2 * ry)
        c = p.get(x, y)
        if c in q and p.get(x + 1, y) in q and p.get(x, y + 1) in q:
            i = q.index(c)
            p.px(x, y, q[max(0, i - 1)]); p.px(x + 1, y, q[max(0, i - 1)]); p.px(x + 1, y + 1, q[min(4, i + 1)])


@o('plant', 16, 24)
def _(p):
    k = P['orange']
    lov(p, 9.5, 11, 4.8, 4.2, 'green', 3); lov(p, 5.8, 9.5, 4.6, 4.4, 'green', 7); lov(p, 7.6, 5, 5, 4, 'green', 11)
    p.rect(4, 16, 8, 2, k[2]); p.hl(4, 16, 8, k[1]); p.hl(4, 17, 8, k[4]); p.rect(5, 18, 6, 5, k[3]); p.vl(5, 18, 5, k[2]); p.vl(10, 18, 5, k[4]); p.vl(6, 18, 4, k[1]); p.hl(6, 15, 4, P['dark'][3])
    p.kontur()


def bank(p, y=1):
    r = P['wood']
    p.rect(1, y, 30, 5, r[2]); p.hl(1, y, 30, r[0]); p.hl(1, y + 1, 30, r[1]); p.hl(1, y + 2, 30, r[4]); p.hl(1, y + 3, 30, r[1]); p.hl(1, y + 4, 30, r[3])
    p.rect(1, y + 6, 30, 4, r[2]); p.hl(1, y + 6, 30, r[0]); p.hl(1, y + 7, 30, r[1]); p.hl(1, y + 9, 30, r[4])
    for x in (3, 26):
        p.rect(x, y + 5, 3, 1, P['iron'][2]); p.rect(x, y + 10, 3, 4, P['iron'][2]); p.vl(x, y + 10, 4, P['iron'][1]); p.vl(x + 2, y + 10, 4, P['iron'][4])
        p.px(x + 1, y + 1, P['iron'][3]); p.px(x + 1, y + 4, P['iron'][3])


@o('bench', 32, 16)
def _(p):
    bank(p); p.kontur()


@o('bench_back', 32, 16)
def _(p):
    r = P['wood']; s = P['iron']
    p.rect(1, 1, 30, 7, r[2]); p.hl(1, 1, 30, r[0]); p.hl(1, 2, 30, r[1]); p.hl(1, 4, 30, r[4]); p.hl(1, 5, 30, r[1]); p.hl(1, 7, 30, r[3]); p.rect(1, 9, 30, 2, r[3]); p.hl(1, 9, 30, r[2]); p.hl(1, 10, 30, r[4])
    for x in (4, 25):
        p.rect(x, 2, 3, 13, s[2]); p.vl(x, 2, 13, s[0]); p.vl(x + 2, 2, 13, s[4]); p.px(x + 1, 3, s[4]); p.px(x + 1, 6, s[4])
    p.kontur()


@o('bench_side', 16, 38)
def _(p):
    r = P['wood']; s = P['iron']
    p.rect(2, 1, 3, 30, r[2]); p.vl(2, 1, 30, r[1]); p.vl(4, 1, 30, r[4]); p.hl(2, 1, 3, r[0])
    p.rect(5, 6, 9, 26, r[2])
    for x in (5, 8, 11):
        p.vl(x, 6, 26, r[1]); p.vl(x + 2, 6, 26, r[4])
    p.hl(5, 6, 9, r[0]); p.hl(5, 32, 9, r[3]); p.hl(5, 33, 9, r[4])
    for y in (10, 27):
        for x in (6, 9, 12):
            p.px(x, y, s[3])
        p.px(3, y - 3, s[3])
    p.rect(3, 31, 2, 6, s[2]); p.vl(3, 31, 6, s[1]); p.rect(11, 34, 2, 3, s[2]); p.vl(12, 34, 3, s[4])
    p.kontur()


@o('vending', 16, 30)
def _(p):
    b = P['royal']; q = P['yellow']
    p.rect(1, 3, 14, 25, b[3]); p.vl(1, 3, 25, b[2]); p.vl(14, 3, 25, b[4]); p.rect(1, 1, 14, 3, b[1]); p.hl(1, 1, 14, b[0]); p.hl(2, 4, 12, b[4])
    p.rect(2, 5, 9, 15, '#20264a')
    for j, y in enumerate((6, 9, 12, 15)):
        for i in range(4):
            f = ('red', 'yellow', 'teal', 'orange', 'white', 'pink', 'green', 'sky')[(i * 3 + j * 5) % 8]
            p.vl(3 + i * 2, y, 2, P[f][2]); p.px(3 + i * 2, y, P[f][1])
        p.hl(2, y + 2, 9, P['steel'][3])
    p.vl(10, 5, 14, '#3a4680'); p.px(3, 5, '#7a94d8'); p.px(4, 5, '#7a94d8')
    p.rect(12, 6, 2, 2, P['green'][1]); p.vl(12, 9, 5, P['white'][1]); p.vl(13, 9, 5, P['white'][3]); p.px(12, 10, b[4]); p.px(12, 12, b[4]); p.rect(12, 16, 2, 2, P['iron'][1]); p.px(12, 16, P['iron'][4])
    p.rect(2, 20, 12, 2, q[2]); p.hl(2, 20, 12, q[1]); p.rect(3, 23, 9, 3, '#20264a'); p.hl(3, 23, 9, '#14182e'); p.hl(4, 25, 7, b[2]); p.hl(1, 27, 14, b[4])
    p.rect(2, 28, 2, 1, P['iron'][3]); p.rect(12, 28, 2, 1, P['iron'][4])
    p.kontur()


@o('vending_side', 16, 30)
def _(p):
    b = P['royal']; q = P['yellow']
    p.rect(1, 3, 14, 25, b[3]); p.vl(1, 3, 25, b[2]); p.vl(14, 3, 25, b[4]); p.rect(1, 1, 14, 3, b[1]); p.hl(1, 1, 14, b[0]); p.hl(2, 4, 12, b[4])
    p.rect(3, 7, 6, 10, b[1]); p.rect(4, 8, 4, 8, P['white'][1]); p.rect(5, 9, 2, 6, P['red'][2]); p.px(5, 9, P['red'][1]); p.hl(5, 11, 2, P['white'][0])
    p.vl(10, 5, 23, b[4]); p.rect(11, 5, 3, 15, '#20264a')
    for j, y in enumerate((6, 9, 12, 15)):
        p.vl(12, y, 2, P[('red', 'yellow', 'teal', 'orange')[j]][2]); p.hl(11, y + 2, 3, P['steel'][3])
    p.rect(1, 20, 13, 2, q[2]); p.hl(1, 20, 13, q[1]); p.hl(1, 27, 14, b[4]); p.rect(3, 24, 6, 1, b[4]); p.rect(2, 28, 2, 1, P['iron'][3]); p.rect(12, 28, 2, 1, P['iron'][4])
    p.kontur()


@o('vending_back', 16, 30)
def _(p):
    b = P['royal']
    p.rect(1, 3, 14, 25, b[3]); p.vl(1, 3, 25, b[2]); p.vl(14, 3, 25, b[4]); p.rect(1, 1, 14, 3, b[1]); p.hl(1, 1, 14, b[0]); p.hl(2, 4, 12, b[4])
    for y in (8, 10, 12):
        p.hl(4, y, 8, b[4]); p.hl(4, y + 1, 8, b[1])
    p.rect(3, 16, 6, 3, P['white'][1]); p.hl(4, 17, 4, P['white'][4]); p.rect(10, 16, 3, 3, P['yellow'][2]); p.px(11, 17, INK); p.rect(4, 21, 8, 5, P['iron'][4])
    for y in (22, 24):
        p.hl(5, y, 6, P['iron'][2])
    p.hl(1, 27, 14, b[4]); p.rect(2, 28, 2, 1, P['iron'][3]); p.rect(12, 28, 2, 1, P['iron'][4])
    p.kontur()


def fontan(p, vy):
    s = P['steel']; k = P['sky']
    p.rect(3, 9, 10, 9, s[2]); p.vl(3, 9, 9, s[1]); p.vl(4, 9, 9, s[1]); p.vl(12, 9, 9, s[4]); p.vl(11, 9, 9, s[3]); p.hl(3, 9, 10, s[4])
    p.rect(1, 6, 14, 3, s[1]); p.hl(1, 6, 14, s[0]); p.hl(1, 8, 14, s[3]); p.hl(4, 7, 8, k[3]); p.hl(5, 7, 5, k[1])
    if vy == 'fram':
        p.rect(3, 3, 2, 3, s[1]); p.px(4, 5, s[3]); p.px(5, 2, k[2]); p.px(6, 1, k[1]); p.px(7, 1, k[1]); p.px(8, 1, k[2]); p.px(9, 2, k[2]); p.px(9, 3, k[2]); p.px(10, 4, k[2]); p.px(10, 5, k[1])
        p.rect(5, 11, 5, 1, s[4]); p.rect(5, 13, 5, 1, s[4]); p.hl(5, 12, 5, s[1]); p.px(10, 11, P['blue'][2])
    elif vy == 'sida':
        p.rect(11, 12, 2, 6, None); p.rect(10, 14, 1, 4, None); p.vl(10, 9, 5, s[4]); p.vl(9, 14, 4, s[4]); p.rect(2, 3, 2, 3, s[1]); p.px(4, 2, k[2]); p.px(5, 1, k[1]); p.px(6, 1, k[1]); p.px(7, 2, k[2]); p.px(8, 3, k[2]); p.px(8, 4, k[1]); p.px(8, 5, k[1]); p.px(6, 12, s[4]); p.px(6, 15, s[4])
    else:
        p.rect(11, 3, 2, 3, s[1]); p.px(10, 2, k[2]); p.px(9, 1, k[1]); p.px(8, 1, k[1]); p.px(7, 2, k[2]); p.px(6, 3, k[2]); p.px(6, 5, k[1]); p.vl(8, 10, 7, s[4]); p.hl(6, 12, 5, s[0])
        for x, y in ((5, 10), (11, 10), (5, 16), (11, 16)):
            p.px(x, y, s[4])
    p.hl(3, 17, 10 if vy != 'sida' else 6, s[4])
    p.kontur()


o('water_fountain', 16, 20, 'fram')(fontan)
o('water_fountain_side', 16, 20, 'sida')(fontan)
o('water_fountain_back', 16, 20, 'bak')(fontan)


@o('bookshelf_tall_side', 16, 30)
def _(p):
    skap_tra(p, 30); r = P['oak']
    for x in (4, 7):
        p.vl(x, 5, 22, r[3])
    p.px(5, 9, r[4]); p.px(5, 10, r[4]); p.px(8, 17, r[4]); p.vl(3, 13, 6, r[1]); p.vl(10, 5, 23, r[4]); p.rect(11, 5, 3, 22, r[5])
    for i, y in enumerate((6, 12, 18, 23)):
        for q in range(3):
            f = BOKF[(i * 3 + q) % 9]
            p.vl(11 + q, y, 4, P[f][2 if q < 2 else 3]); p.px(11 + q, y, P[f][1])
        p.hl(11, y + 4, 3, r[1])
    p.hl(1, 28, 14, r[4]); p.kontur()


@o('bookshelf_tall_back', 16, 30)
def _(p):
    skap_tra(p, 30, 'wood'); r = P['wood']
    for x in (5, 10):
        p.vl(x, 5, 23, r[4]); p.vl(x + 1, 5, 23, r[1])
    p.rect(1, 15, 14, 2, r[1]); p.hl(1, 17, 14, r[4])
    for y in (7, 15, 25):
        for x in (3, 8, 13):
            p.px(x, y, P['iron'][3])
    p.kontur()


@o('trophy_case_side', 16, 28)
def _(p):
    skap_tra(p, 28); r = P['oak']; q = P['gold']
    p.rect(3, 6, 6, 11, r[3]); p.hl(3, 16, 6, r[1]); p.vl(8, 6, 11, r[1]); p.hl(3, 6, 6, r[4]); p.vl(3, 6, 10, r[4]); p.rect(11, 5, 3, 13, P['sky'][2]); p.hl(11, 5, 3, P['sky'][4])
    for y in (8, 12, 16):
        p.px(12, y, q[1]); p.px(12, y + 1, q[3])
    lada(p, 3, 19, 6, 6, 'oak'); p.vl(10, 5, 21, r[4]); lada(p, 11, 19, 3, 6, 'oak'); p.kontur()


@o('trophy_case_back', 16, 28)
def _(p):
    skap_tra(p, 28); r = P['oak']
    p.rect(3, 6, 10, 18, r[3]); p.hl(3, 6, 10, r[4]); p.hl(3, 23, 10, r[1]); p.rect(6, 9, 5, 3, P['gold'][1]); p.hl(7, 10, 3, P['gold'][4])
    for x, y in ((3, 7), (12, 7), (3, 22), (12, 22)):
        p.px(x, y, P['iron'][3])
    p.kontur()


@o('trash_bin', 16, 16)
def _(p):
    g = P['forest']; w = P['white']
    p.rect(5, 2, 3, 3, w[1]); p.rect(8, 1, 3, 4, w[0]); p.px(6, 1, w[0]); p.px(10, 3, w[3]); p.px(5, 3, w[3]); p.px(8, 3, w[2]); p.hl(9, 4, 3, P['red'][1])
    p.rect(2, 5, 12, 2, g[2]); p.hl(2, 5, 12, g[0]); p.hl(2, 6, 12, g[3]); p.rect(3, 7, 10, 7, g[2]); p.vl(3, 7, 7, g[1]); p.vl(4, 7, 7, g[1]); p.vl(12, 7, 7, g[4]); p.vl(11, 7, 7, g[3]); p.hl(3, 7, 10, g[4])
    p.rect(3, 10, 10, 2, w[1]); p.hl(3, 11, 10, w[2]); p.vl(12, 10, 2, w[3]); p.hl(4, 14, 8, g[4])
    p.kontur()


@o('reception_desk', 32, 24)
def _(p):
    b = P['royal']; w = P['white']; g = P['green']
    p.skiva(1, 8, 30, 4, 'wood'); p.rect(1, 12, 30, 10, P['wood'][3]); p.hl(1, 12, 30, P['wood'][4]); p.rect(3, 14, 26, 6, b[2]); p.hl(3, 14, 26, b[1]); p.hl(3, 19, 26, b[3]); p.hl(1, 21, 30, P['wood'][4])
    p.rect(13, 13, 6, 8, w[1]); p.hl(13, 13, 6, w[0]); p.vl(18, 13, 8, w[3]); p.art(14, 14, ['.##.', '#..#', '####', '#..#', '#..#'], {'#': b[3]})
    p.box(20, 1, 9, 7, 'white', 2); p.rect(22, 3, 5, 3, P['sky'][3]); p.px(22, 3, '#ffffff'); p.rect(23, 8, 3, 1, w[4]); p.hl(21, 9, 7, w[3])
    p.rect(9, 6, 4, 3, P['orange'][2]); p.hl(9, 6, 4, P['orange'][1]); p.vl(12, 6, 3, P['orange'][4]); p.vl(10, 2, 4, g[2]); p.vl(12, 3, 3, g[3]); p.vl(8, 3, 2, g[2]); p.px(9, 4, g[2]); p.px(9, 5, g[3]); p.px(11, 1, g[1]); p.px(11, 4, g[1]); p.px(13, 2, g[2])
    q = P['gold']
    p.rect(4, 7, 4, 2, q[1]); p.px(5, 6, q[0]); p.px(6, 6, q[1]); p.px(7, 8, q[3]); p.hl(3, 9, 6, q[3]); p.rect(15, 9, 4, 2, w[0])
    p.kontur()


@o('noticeboard', 16, 16)
def _(p):
    ram(p, 1, 2, 14, 12, 'oak'); p.rect(3, 4, 10, 8, '#e2b27c'); p.hl(3, 4, 10, '#b98450')
    for x, y, f in ((3, 5, 'white'), (8, 5, 'yellow'), (4, 9, 'pink'), (9, 9, 'sky')):
        q = P[f]
        p.rect(x, y, 4 if x != 9 else 3, 3, q[1]); p.hl(x, y + 2, 4 if x != 9 else 3, q[2]); p.px(x + 1, y, P['red'][2])
    p.kontur()


@o('clock', 16, 16)
def _(p):
    p.ell(7.5, 7.5, 6.3, 6.3, P['red'][2]); w = P['white']
    for x, y in ((3, 3), (4, 2), (5, 1), (6, 1), (2, 4), (2, 5), (1, 6)):
        if p.get(x, y):
            p.px(x, y, P['red'][1])
    p.ell(7.5, 7.5, 4.8, 4.8, w[0])
    for x, y in ((11, 10), (10, 11), (9, 12), (8, 12), (12, 9), (12, 8)):
        if p.get(x, y):
            p.px(x, y, w[2])
    for x, y in ((7, 3), (8, 3), (3, 7), (12, 7), (7, 12), (8, 12)):
        p.px(x, y, w[4])
    p.vl(7, 5, 3, INK); p.hl(7, 8, 4, INK); p.px(7, 8, P['red'][2])
    p.kontur()


# ================================================================ garden
def stam(p, x, y, n):
    d = P['oak']
    p.rect(x, y, 6, n, d[3]); p.vl(x, y, n, d[1]); p.vl(x + 1, y, n, d[2]); p.vl(x + 5, y, n, d[4]); p.px(x + 3, y + 2, d[4]); p.px(x + 2, y + 5, d[1]); p.px(x + 3, y + n - 3, d[4])
    p.hl(x - 1, y + n - 1, 8, d[3]); p.px(x - 1, y + n - 1, d[2]); p.px(x + 6, y + n - 1, d[4])


@o('tree', 32, 40)
def _(p):
    stam(p, 13, 26, 13); p.hl(13, 28, 6, P['oak'][5]); p.hl(13, 27, 6, P['oak'][5])
    lov(p, 23.5, 19, 7.4, 6.6, 'green', 5); lov(p, 8.5, 18.5, 7.4, 6.8, 'green', 9); lov(p, 16, 21.5, 9, 6.6, 'green', 21); lov(p, 20.5, 10.5, 8.4, 7.4, 'green', 33); lov(p, 11.5, 8.8, 8.4, 7.4, 'green', 41)
    for x, y in ((6, 20), (24, 16), (17, 24), (21, 7)):
        p.rect(x, y, 2, 2, P['red'][2]); p.px(x, y, P['red'][0])
    p.kontur()


@o('bush', 16, 16)
def _(p):
    lov(p, 10.4, 9.8, 4.3, 4.6, 'green', 5); lov(p, 5, 9.6, 4.2, 4.8, 'green', 13); lov(p, 7.5, 6.4, 5, 4.6, 'green', 27); p.hl(3, 14, 10, P['green'][4])
    for x, y in ((4, 9), (10, 6), (9, 11)):
        p.px(x, y, P['pink'][1]); p.px(x + 1, y, P['pink'][3])
    p.kontur()


def cykel(p, x, y, f, sadel=True):
    """cykel 20x16 i sidled, framat hoger; nederkanten pa y+15"""
    r = ramp(f); w = P['white']; s = P['iron']
    for cx in (5, 15):
        for a, b in ((-1, -4), (0, -4), (1, -4), (-1, 4), (0, 4), (1, 4), (-4, -1), (-4, 0), (-4, 1), (4, -1), (4, 0), (4, 1), (-3, -3), (3, -3), (-3, 3), (3, 3), (-2, -4), (2, -4), (-4, -2), (4, -2), (-4, 2), (4, 2), (-2, 4), (2, 4)):
            if abs(a) == 2 and abs(b) == 4 or abs(a) == 4 and abs(b) == 2:
                continue
            p.px(x + cx + a, y + 11 + b, s[4])
        for a in range(-3, 4):
            for b in range(-3, 4):
                if abs(a) + abs(b) < 5 and not (abs(a) == 3 and abs(b) == 3):
                    if abs(a) == 3 or abs(b) == 3 or (abs(a) == 2 and abs(b) == 2):
                        p.px(x + cx + a, y + 11 + b, w[1 if a + b < 0 else 3])
                    elif a == 0 or b == 0:
                        p.px(x + cx + a, y + 11 + b, w[2])
        p.px(x + cx, y + 11, s[2])
    L = lambda a, b, c, d, t: p.line(x + a, y + b, x + c, y + d, r[t])      # noqa: E731
    L(5, 11, 7, 6, 2); L(7, 6, 13, 6, 1); L(5, 11, 10, 11, 3); L(10, 11, 13, 6, 3); L(10, 11, 7, 6, 2); L(13, 4, 15, 11, 2)
    p.hl(x + 12, y + 3, 4, s[3]); p.px(x + 15, y + 4, s[4]); p.hl(x + 5, y + 4, 5, s[3]); p.hl(x + 5, y + 4, 3, s[2]); p.px(x + 7, y + 5, s[2]); p.px(x + 10, y + 11, w[1]); p.px(x + 11, y + 12, s[3])


@o('bike_rack', 32, 18)
def _(p):
    s = P['steel']
    p.hl(1, 16, 30, s[2]); p.hl(1, 15, 30, s[1])
    cykel(p, -2, 1, 'red'); cykel(p, 13, 1, 'blue'); p.kontur()


@o('flowerbed', 16, 16)
def _(p):
    r = P['wood']; g = P['green']
    p.rect(1, 9, 14, 6, r[2]); p.hl(1, 9, 14, r[0]); p.hl(1, 11, 14, r[4]); p.hl(1, 12, 14, r[1]); p.hl(1, 14, 14, r[4]); p.vl(14, 9, 6, r[4]); p.rect(2, 7, 12, 2, P['dark'][3])
    for x, y, f in ((3, 4, 'red'), (7, 3, 'yellow'), (11, 4, 'pink'), (5, 6, 'purple'), (9, 6, 'white')):
        q = P[f]
        p.vl(x, y + 1, 8 - y, g[3]); p.px(x + 1, y + 2, g[2]); p.px(x - 1, y + 3, g[2]) if y < 6 else None
        p.px(x, y - 1, q[1]); p.px(x - 1, y, q[1]); p.px(x + 1, y, q[2]); p.px(x, y + 1, q[3]); p.px(x, y, P['gold'][1] if f != 'yellow' else P['orange'][2])
    p.kontur()


@o('school_sign', 32, 26)
def _(p):
    g = P['forest']; w = P['white']
    for x in (4, 25):
        p.rect(x, 13, 3, 12, P['wood'][2]); p.vl(x, 13, 12, P['wood'][1]); p.vl(x + 2, 13, 12, P['wood'][4]); p.rect(x, 1, 3, 1, P['gold'][2])
    p.rect(1, 2, 30, 12, g[2]); p.hl(1, 2, 30, g[0]); p.vl(1, 2, 12, g[1]); p.vl(30, 2, 12, g[4]); p.hl(1, 13, 30, g[4]); p.rect(3, 4, 26, 8, w[1]); p.hl(3, 4, 26, w[3]); p.vl(3, 4, 8, w[2])
    r = P['red']
    p.rect(5, 6, 4, 5, r[2]); p.vl(5, 6, 4, r[1]); p.vl(8, 7, 4, r[3]); p.px(6, 7, r[0]); p.px(7, 5, P['oak'][3]); p.px(8, 5, P['green'][2]); p.px(5, 10, r[3])
    for a in ((12, 6, 14), (12, 7, 14), (12, 9, 10)):
        p.hl(*a, P['royal'][3] if a[1] < 9 else w[4])
    p.vl(16, 6, 2, w[1]); p.vl(20, 6, 2, w[1])
    for x, y in ((2, 3), (29, 3), (2, 12), (29, 12)):
        p.px(x, y, P['gold'][1])
    p.kontur()


@o('flagpole', 16, 40)
def _(p):
    w = P['white']; b = P['royal']; y = P['yellow']
    p.vl(7, 3, 34, w[0]); p.vl(8, 3, 34, w[3]); p.rect(7, 1, 2, 2, P['gold'][1]); p.px(8, 2, P['gold'][3])
    for i in range(6):
        hh = 7 - i
        for j in range(hh):
            t = j + i // 2
            c1 = b[2] if t < 2 else y[2 if i < 3 else 3] if t < 5 else b[3]
            p.px(9 + i, 3 + t, c1)
    p.hl(9, 3, 4, b[1]); p.rect(5, 37, 6, 2, P['stone'][2]); p.hl(5, 37, 6, P['stone'][1]); p.hl(5, 38, 6, P['stone'][4])
    p.kontur()
