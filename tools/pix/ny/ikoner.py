# -*- coding: utf-8 -*-
"""Alla ikoner (16x16 och 12x12) och de sma tecknen over figurerna."""
import sys
from kit import Pix, P, C, mix, h, INK, ramp, spara, karta

I = {}
W = P['white']; S = P['steel']; K = P['iron']; R = P['red']; B = P['blue']; G = P['green']; Y = P['yellow']; Q = P['gold']; T = P['wood']; D = P['oak']; OR = P['orange']; U = P['purple']; Z = P['sky']; N = P['royal']; SK = P['skin1']; PI = P['pink']; TE = P['teal']


def ik(namn, w=16, hh=None, *a, kant=True):
    def d(f):
        p = Pix(w, hh or w)
        f(p, *a)
        if kant:
            p.kontur()
        I[namn] = p
        return f
    return d


def stjarna(p, cx, cy, r, skala=1):
    r = ramp(r)
    p.art(cx - 6, cy - 6, ['......A......', '.....AA......', '.....AAB.....', '....AABB.....', '.AAAAABBBBBB.', '.AAABBBBBBCC.', '..AABBBBBCC..', '...ABBBBCC...', '...ABBBBCC...', '..ABBBCBCCC..', '..ABBC..CCD..', '..BC......D..'], {'A': r[0], 'B': r[1], 'C': r[2], 'D': r[3]})


STJ = ['.......a......', '......aab.....', '......abb.....', '.....aabbc....', 'aaaaaabbbccccc', '.aabbbbbbbccc.', '..aabbbbbccc..', '...abbbbbcc...', '...abbbbbcc...', '..aabbccbbcc..', '..abbc..cccd..', '..bc......cd..']


@ik('star')
def _(p):
    p.art(1, 2, STJ, {'a': Y[0], 'b': Y[1], 'c': Y[2], 'd': Q[3]})


@ik('star_empty')
def _(p):
    s = P['stone']
    p.art(1, 2, STJ, {'a': W[1], 'b': W[2], 'c': W[3], 'd': s[2]})


@ik('album')
def _(p):
    p.rect(2, 1, 12, 14, U[2]); p.hl(2, 1, 12, U[0]); p.vl(2, 1, 12, U[1]); p.vl(4, 2, 11, U[3]); p.rect(3, 13, 11, 2, W[1]); p.hl(3, 14, 11, W[3]); p.vl(2, 12, 3, U[3]); p.rect(6, 3, 6, 2, W[0])
    p.art(6, 6, ['...a...', '..abb..', 'aabbbcc', '.abbbc.', '.abbbc.', 'ab...cc'], {'a': Y[0], 'b': Y[1], 'c': Y[2]})


def apple(p, x=0, y=0):
    p.boll(5.4 + x, 9 + y, 4.2, 4.8, 'red', 1, 4); p.boll(9.8 + x, 9 + y, 4.2, 4.8, 'red', 2, 4); p.rect(4 + x, 13 + y, 7, 1, R[3]); p.px(7 + x, 5 + y, None); p.px(8 + x, 5 + y, None); p.px(7 + x, 4 + y, None); p.rect(6 + x, 6 + y, 4, 7, R[2]); p.px(4 + x, 6 + y, R[0]); p.px(3 + x, 7 + y, R[0]); p.px(3 + x, 8 + y, R[1]); p.px(5 + x, 6 + y, R[0]); p.vl(9 + x, 6 + y, 7, R[2]); p.rect(10 + x, 8 + y, 2, 5, R[3]); p.px(12 + x, 11 + y, R[4])
    p.vl(8 + x, 3 + y, 4, D[3]); p.px(7 + x, 2 + y, D[2]); p.px(7 + x, 6 + y, R[3]); p.hl(9 + x, 3 + y, 3, G[2]); p.hl(10 + x, 2 + y, 3, G[1]); p.px(9 + x, 4 + y, G[3])


ik('apple')(apple)


@ik('arrow_up')
def _(p):
    p.art(2, 1, ['.....aa.....', '....abbc....', '...abbbbc...', '..abbbbbbc..', '.abbbbbbbbc.', 'abbbbbbbbbbc', 'cccabbbbcccc', '...abbbbc...', '...abbbbc...', '...abbbbc...', '...abbbbc...', '...abbbbc...', '...cccccd...'], {'a': G[0], 'b': G[2], 'c': G[3], 'd': G[4]})


@ik('bag')
def _(p):
    p.rect(5, 2, 6, 1, D[2]); p.vl(4, 2, 4, D[1]); p.vl(11, 2, 4, D[3]); p.rect(2, 5, 12, 10, OR[2]); p.hl(2, 5, 12, OR[0]); p.vl(2, 5, 10, OR[1]); p.vl(13, 5, 10, OR[3]); p.hl(2, 14, 12, OR[4]); p.px(2, 5, None); p.px(13, 5, None); p.hl(3, 8, 10, OR[3]); p.px(5, 6, D[4]); p.px(10, 6, D[4])
    p.art(5, 8, ['..a...', '.abb..', 'abbbcc', '.abbc.', '.bccc.'], {'a': Y[0], 'b': Y[1], 'c': Y[2]})


@ik('ball')
def _(p):
    p.boll(7.5, 7.5, 6.95, 6.95, 'white', 0, 3)
    for a in ((6, 6, 4, 3), (7, 5, 2, 1), (7, 9, 2, 1), (7, 1, 2, 2), (1, 6, 1, 3), (2, 6, 1, 2), (13, 6, 2, 2), (3, 11, 2, 2), (11, 11, 2, 2), (3, 3, 1, 1), (12, 3, 1, 1)):
        p.rect(*a, K[4])
    for x, y in ((5, 5), (10, 5), (5, 10), (10, 10), (7, 3), (8, 4)):
        p.px(x, y, W[4])
    p.px(4, 3, '#ffffff')


@ik('bell')
def _(p):
    p.rect(7, 1, 2, 2, Q[1]); p.px(8, 2, Q[3]); p.rect(5, 3, 6, 3, Q[1]); p.rect(4, 5, 8, 6, Q[1]); p.rect(3, 9, 10, 2, Q[1]); p.rect(2, 11, 12, 2, Q[2]); p.hl(2, 11, 12, Q[1]); p.hl(2, 12, 12, Q[3]); p.vl(5, 3, 8, Q[0]); p.vl(4, 6, 4, Q[0]); p.rect(9, 4, 2, 7, Q[2]); p.vl(11, 5, 6, Q[3]); p.vl(12, 9, 2, Q[3]); p.rect(7, 13, 2, 2, Q[3]); p.px(7, 13, Q[2])


@ik('book')
def _(p):
    p.rect(2, 1, 12, 14, N[2]); p.hl(2, 1, 12, N[0]); p.vl(2, 1, 13, N[1]); p.vl(4, 2, 11, N[3]); p.rect(3, 13, 11, 1, W[1]); p.hl(3, 14, 11, N[3]); p.px(13, 13, W[3]); p.rect(6, 4, 6, 3, Y[1]); p.hl(6, 6, 6, Y[2]); p.hl(7, 5, 4, D[3]); p.hl(6, 10, 6, N[1])


@ik('bulldoze')
def _(p):
    p.rect(5, 2, 5, 5, Z[2]); p.hl(4, 1, 7, Q[2]); p.hl(4, 1, 7, Q[0]); p.px(6, 3, '#ffffff'); p.px(5, 4, '#ffffff'); p.vl(4, 2, 5, Q[1]); p.vl(10, 2, 5, Q[3]); p.rect(2, 7, 11, 4, Q[1]); p.hl(2, 7, 11, Q[0]); p.hl(2, 10, 11, Q[3]); p.px(11, 5, K[2]); p.px(11, 6, K[2]); p.rect(2, 11, 10, 3, K[3]); p.px(1, 12, K[3]); p.px(12, 12, K[3])
    for x in (3, 6, 9):
        p.px(x, 12, S[1]); p.px(x + 1, 12, S[3])
    p.vl(14, 7, 7, S[1]); p.px(13, 13, S[2]); p.hl(12, 9, 2, K[2]); p.px(4, 8, W[0]) if False else None


@ik('calendar')
def _(p):
    p.rect(1, 3, 14, 12, W[0]); p.rect(1, 3, 14, 4, R[2]); p.hl(1, 3, 14, R[0]); p.hl(1, 6, 14, R[3]); p.hl(1, 14, 14, W[3]); p.vl(14, 7, 7, W[2])
    for x in (4, 10):
        p.rect(x, 1, 2, 4, S[1]); p.vl(x + 1, 1, 4, S[3])
    for y in (8, 11):
        for x in (3, 6, 9, 12):
            p.rect(x, y, 1, 2, W[4])
    p.rect(8, 11, 3, 2, R[2])


def bock(p, dx=0):
    for i in range(4):
        p.vl(2 + i, 7 + i, 4, G[2]); p.px(2 + i, 7 + i, G[0]); p.px(2 + i, 10 + i, G[3])
    for i in range(8):
        p.vl(6 + i, 10 - i, 4, G[2]); p.px(6 + i, 10 - i, G[0]); p.px(6 + i, 13 - i, G[3])


ik('check')(bock)


@ik('close')
def _(p):
    for i in range(10):
        p.rect(2 + i, 2 + i + 0, 3, 2, R[2])
    for i in range(10):
        p.rect(11 - i, 2 + i, 3, 2, R[2])
    for i in range(4):
        p.px(2 + i, 2 + i, R[0]); p.px(3 + i, 2 + i, R[1]); p.px(12 - i, 2 + i, R[1]); p.px(4 + i + 7, 3 + i + 7, R[3]); p.px(2 + i, 12 - i, R[3]); p.px(11 - i, 12 - i + 0, R[3]) if False else None


@ik('coin')
def _(p):
    p.ell(7.5, 7.5, 6.95, 6.95, Q[2]); p.ell(7.2, 7.2, 6.4, 6.4, Q[1]); p.ell(7.5, 7.5, 5, 5, Q[3]); p.ell(7.8, 7.8, 4.7, 4.7, Q[1]); p.px(3, 3, Q[0]); p.hl(4, 2, 3, '#ffffff'); p.vl(2, 4, 3, '#ffffff')
    p.art(4, 4, ['...aa...', '...aa...', 'aaaaaaaa', '.aaaaaa.', '..aaaa..', '..aaaa..', '.aa..aa.'], {'a': Q[4]}); p.px(7, 4, Q[3]); p.hl(4, 6, 4, Q[3]); p.px(7, 5, Q[3])


def tri(p, x, y, n, c=W, b=None):
    for i in range(n):
        L = 2 * (n - i) - (1 if False else 0)
        p.vl(x + i, y + i, L, c[0]); p.px(x + i, y + i + L - 1, c[3]); p.px(x + i, y + i + L - 2, c[2]) if L > 3 else None


@ik('fast')
def _(p):
    tri(p, 1, 2, 6); tri(p, 8, 2, 6)


@ik('play')
def _(p):
    p.art(3, 1, ['ab........', 'abab......', 'aaabbb....'.replace('a', 'a'), 'aaaaabb...', 'aaaaaaabb.', 'aaaaaaaabb', 'aaaaaaaacc', 'aaaaaaacc.', 'aaaaacc...', 'aaaccc....', 'accc......', 'cc........'], {'a': W[0], 'b': W[0], 'c': W[3]})


@ik('pause')
def _(p):
    for x in (3, 9):
        p.rect(x, 2, 4, 12, W[0]); p.vl(x + 3, 2, 12, W[2]); p.hl(x, 13, 4, W[3])


@ik('fire')
def _(p):
    p.art(2, 1, ['.....r......', '.....rr.....', '....rrr.....', '....rorr....', '.r.rroorr...', '.rrroooorr..', 'rrroooyoorr.', 'rrooyyyyoor.', 'rooyyyyyyor.', 'rooyywwyyor.', 'rooyywwyyor.', '.royywwyor..', '..rroyyorr..', '...rrrrr....'], {'r': R[2], 'o': OR[2], 'y': Y[1], 'w': '#fffbe6'})


@ik('flask')
def _(p):
    p.rect(6, 1, 4, 1, W[0]); p.rect(6, 2, 4, 4, Z[0]); p.vl(9, 2, 4, Z[2])
    for i in range(9):
        w = 4 + min(i, 5) * 2 - (0 if i < 5 else 0); w = min(w, 12); x = 8 - w // 2; y = 6 + i
        c = Z if y < 9 else G
        p.hl(x, y, w, c[1 if c is Z else 2]); p.px(x, y, c[0]); p.px(x + 1, y, c[0] if y < 13 else c[1]); p.px(x + w - 1, y, c[3])
    p.hl(4, 9, 8, G[0]); p.hl(2, 14, 12, G[3]); p.px(8, 11, G[0]); p.px(10, 12, G[0]); p.px(6, 13, G[1]); p.px(2, 14, None); p.px(13, 14, None)


def ansikte(p, x, y, w, hh, hud, har, frisyr=0):
    """litet ansikte w x h"""
    s = P[hud]; q = ramp(har)
    p.rect(x, y, w, hh, s[2]); p.vl(x + w - 1, y, hh, s[3]); p.hl(x, y + hh - 1, w, s[3]); p.vl(x, y, hh, s[1])
    p.rect(x, y, w, 2, q[2]); p.hl(x + 1, y - 1, w - 2, q[1]); p.vl(x, y, hh // 2 + 1, q[2]); p.vl(x + w - 1, y, hh // 2 + 1, q[3])
    e = y + hh // 2
    p.px(x + w // 2 - 2, e, INK); p.px(x + w // 2 + 1, e, INK)


@ik('friends')
def _(p):
    for x, hd, hr, tr in ((1, 'skin1', 'oak', 'red'), (9, 'skin3', 'dark', 'blue')):
        ansikte(p, x, 3, 6, 7, hd, hr); t = P[tr]; p.rect(x, 10, 6, 4, t[2]); p.hl(x, 10, 6, t[1]); p.vl(x + 5, 10, 4, t[3]); p.hl(x, 13, 6, t[3]); p.hl(x + 2, 8, 2, P[hd][4])


def runt(p, r):
    p.boll(7.5, 7.5, 6.95, 6.95, r, 0, 3)


@ik('frown')
def _(p):
    p.ell(7.5, 7.5, 6.95, 6.95, B[2]); p.ell(7, 7, 6.1, 6.1, Z[2]); p.ell(6.4, 6.2, 4.4, 4.2, Z[1]); p.rect(4, 5, 2, 3, INK); p.rect(9, 5, 2, 3, INK); p.hl(6, 10, 4, INK); p.px(5, 11, INK); p.px(10, 11, INK); p.px(4, 5, '#ffffff'); p.px(9, 5, '#ffffff')


@ik('smile')
def _(p):
    p.ell(7.5, 7.5, 6.95, 6.95, Q[2]); p.ell(7, 7, 6.1, 6.1, Y[2]); p.ell(6.4, 6.2, 4.4, 4.2, Y[1]); p.rect(4, 4, 2, 3, INK); p.rect(9, 4, 2, 3, INK); p.hl(5, 11, 6, INK); p.px(4, 9, INK); p.px(4, 10, INK); p.px(11, 9, INK); p.px(11, 10, INK); p.hl(5, 10, 6, R[2]); p.hl(5, 9, 6, '#ffffff'); p.px(4, 4, '#ffffff'); p.px(9, 4, '#ffffff'); p.px(2, 9, OR[1]); p.px(13, 9, OR[1])


@ik('games')
def _(p):
    p.rect(3, 4, 10, 7, U[2]); p.rect(1, 6, 14, 6, U[2]); p.rect(1, 11, 3, 2, U[2]); p.rect(12, 11, 3, 2, U[3]); p.rect(5, 10, 6, 2, None); p.hl(3, 4, 10, U[0]); p.px(2, 5, U[1]); p.px(13, 5, U[2]); p.vl(1, 6, 6, U[1]); p.vl(14, 6, 6, U[3]); p.hl(5, 9, 6, U[3]); p.rect(4, 6, 1, 3, INK); p.hl(3, 7, 3, INK); p.px(11, 6, Y[1]); p.px(12, 7, R[1]); p.px(10, 7, G[1]); p.px(11, 8, Z[1])


@ik('gear')
def _(p):
    for a in ((6, 1, 4, 14), (1, 6, 14, 4), (3, 3, 3, 3), (10, 3, 3, 3), (3, 10, 3, 3), (10, 10, 3, 3)):
        p.rect(*a, S[2])
    p.ell(7.5, 7.5, 5.2, 5.2, S[2]); p.hl(6, 1, 4, S[0]); p.vl(1, 6, 4, S[0]); p.hl(3, 3, 3, S[0]); p.hl(10, 3, 3, S[1]); p.vl(3, 3, 3, S[0]); p.hl(6, 14, 4, S[4]); p.vl(14, 6, 4, S[3]); p.hl(10, 12, 3, S[4]); p.hl(3, 12, 3, S[3]); p.vl(12, 10, 3, S[4]); p.ell(7.5, 7.5, 3.4, 3.4, S[3]); p.ell(7.2, 7.2, 3, 3, S[1]); p.ell(7.5, 7.5, 1.9, 1.9, None)


@ik('gift')
def _(p):
    p.rect(2, 8, 12, 7, B[2]); p.vl(2, 8, 7, B[1]); p.vl(13, 8, 7, B[3]); p.hl(2, 14, 12, B[3]); p.rect(1, 5, 14, 3, B[1]); p.hl(1, 5, 14, B[0]); p.hl(1, 7, 14, B[3]); p.rect(7, 5, 2, 10, R[2]); p.vl(7, 5, 10, R[1]); p.hl(2, 8, 12, B[4]); p.px(7, 8, R[3]); p.px(8, 8, R[3])
    p.art(3, 1, ['.aa....bb.', 'a.ab..b.bc', 'a..ab.b..c'.replace('.', 'k'), '.bbbccccc.'], {'a': R[0], 'b': R[2], 'c': R[3], 'k': R[4]})


def betyg(p, bok, r):
    r = ramp(r)
    p.rect(1, 1, 14, 14, r[2]); p.hl(2, 1, 12, r[0]); p.vl(1, 2, 12, r[1]); p.vl(14, 2, 12, r[3]); p.rect(2, 13, 12, 2, r[3]); p.hl(2, 14, 12, r[4])
    for x, y in ((1, 1), (14, 1), (1, 14), (14, 14)):
        p.px(x, y, None)
    F = {'A': ['..##..', '.####.', '##..##', '##..##', '######', '##..##', '##..##', '##..##'], 'B': ['#####.', '##..##', '##..##', '#####.', '##..##', '##..##', '##..##', '#####.'], 'C': ['.####.', '##..##', '##....', '##....', '##....', '##....', '##..##', '.####.'],
         'D': ['#####.', '##..##', '##..##', '##..##', '##..##', '##..##', '##..##', '#####.'], 'E': ['######', '##....', '##....', '#####.', '##....', '##....', '##....', '######'], 'F': ['######', '##....', '##....', '#####.', '##....', '##....', '##....', '##....']}[bok]
    p.art(6, 5, F, {'#': r[4]}); p.art(5, 4, F, {'#': '#ffffff'})


for b_, r_ in zip('ABCDEF', ('gold', 'green', 'blue', 'purple', 'orange', 'red')):
    ik('grade_' + b_, 16, 16, b_, r_)(betyg)


@ik('hammer')
def _(p):
    p.rect(6, 5, 3, 10, T[2]); p.vl(6, 5, 10, T[1]); p.vl(8, 5, 10, T[4]); p.rect(3, 1, 9, 5, S[2]); p.hl(3, 1, 9, S[0]); p.hl(3, 5, 9, S[4]); p.vl(11, 2, 3, S[3]); p.rect(2, 2, 1, 4, S[1]); p.rect(12, 2, 2, 2, S[2]); p.hl(12, 2, 2, S[1]); p.px(14, 3, S[3]); p.px(6, 6, T[4]); p.px(7, 6, T[4])


HJ = ['.aab..bbb.', 'aabbbbbbbc', 'abbbbbbbbc', 'abbbbbbbcc', '.abbbbbcc.', '..bbbbcc..', '...bbcc...', '....cc....']


@ik('heart')
def _(p):
    p.art(1, 2, ['..aaa...bbb...', '.aaabb.bbbbbc.', 'aaabbbbbbbbbcc', 'aabbbbbbbbbbcc', 'aabbbbbbbbbbcc', '.abbbbbbbbbcc.', '.bbbbbbbbbbcc.', '..bbbbbbbbcc..', '...bbbbbbcc...', '....bbbbcc....', '.....bbcc.....', '......cc......'], {'a': R[1], 'b': R[2], 'c': R[3]}); p.px(3, 4, '#ffffff'); p.px(4, 3, '#ffffff')


@ik('island')
def _(p):
    p.ell(7.5, 13, 6.8, 2, B[2]); p.ell(7.5, 12, 5.5, 1.9, P['sand'][1]); p.hl(4, 13, 8, P['sand'][3]); p.px(3, 14, Z[0]); p.px(11, 14, Z[0]); p.vl(8, 5, 7, T[2]); p.vl(7, 7, 5, T[1]); p.px(8, 7, T[4]); p.px(8, 10, T[4])
    p.art(1, 1, ['...ab...ba...', '..abbb.bbba..', '.abbbbbbbbbb.', 'abb..bbb..bbc', 'ab..bbcbb..bc', 'b...bc..bb..c', '....c....c...'], {'a': G[0], 'b': G[2], 'c': G[4]}); p.px(6, 6, D[3])


@ik('lock')
def _(p):
    p.hl(5, 1, 6, S[1]); p.rect(4, 2, 2, 5, S[1]); p.rect(10, 2, 2, 5, S[3]); p.hl(6, 2, 4, S[2]); p.rect(2, 7, 12, 8, Q[2]); p.hl(2, 7, 12, Q[0]); p.vl(2, 7, 8, Q[1]); p.vl(13, 7, 8, Q[3]); p.hl(2, 14, 12, Q[3]); p.rect(7, 9, 2, 4, D[5]); p.hl(6, 9, 4, D[5])


@ik('medal')
def _(p):
    p.art(3, 0, ['bbbwwrrr..', '.bbbwwrrr.', '.bbbbwwrr.'.replace('bbbb', 'bbbw'), '..bbwwrr..', '...bwwr...'], {'b': B[2], 'w': W[0], 'r': B[3]}); p.ell(7.5, 10, 4.8, 4.8, Q[2]); p.ell(7, 9.5, 4, 4, Q[1]); p.ell(7.5, 10, 3, 3, Q[2])
    p.art(5, 7, ['..a..', '.aab.', 'aabbb', '.abb.', '.b.b.'], {'a': W[0], 'b': Y[0]}); p.px(4, 7, '#ffffff'); p.px(3, 8, '#ffffff')


def not_(p, r):
    r = ramp(r)
    p.rect(5, 2, 9, 3, r[1]); p.hl(5, 2, 9, r[0]); p.hl(5, 4, 9, r[3]); p.rect(5, 5, 2, 8, r[1]); p.vl(6, 5, 8, r[2]); p.rect(12, 5, 2, 6, r[1]); p.vl(13, 5, 6, r[2]); p.rect(2, 11, 5, 3, r[1]); p.hl(3, 10, 4, r[1]); p.hl(2, 13, 5, r[3]); p.rect(9, 9, 5, 3, r[1]); p.hl(9, 11, 5, r[3]); p.hl(10, 8, 3, r[1]); p.px(2, 11, r[0]); p.px(9, 9, r[0])


ik('music', 16, 16, 'white')(not_)
ik('room_music', 16, 16, 'blue')(not_)


@ik('paw')
def _(p):
    p.art(1, 1, ['...AA....AA...', '..AABC..AABC..', '..ABBC..ABBC..', '..ABBC..ABBC..', '...BC....BC...', 'AA..........AA', 'ABC........ABC', 'ABC..AAAA..ABC', '.C..AABBBC..C.', '...AABBBBCC...', '..AABBBBBBCC..', '..ABBBBBBBCC..', '..ABBBCCBBCC..', '...CCC..CCC...'], {'A': D[0], 'B': D[1], 'C': D[2]})


@ik('rocket')
def _(p):
    p.rect(5, 4, 6, 8, W[0]); p.rect(6, 2, 4, 2, R[2]); p.rect(7, 1, 2, 1, R[1]); p.hl(5, 4, 6, R[2]); p.vl(10, 5, 7, W[3]); p.rect(7, 6, 2, 3, B[2]); p.px(7, 6, Z[0]); p.hl(5, 10, 6, R[2]); p.art(2, 8, ['..a', '.ab', 'abb', 'abb', 'ab.'], {'a': R[1], 'b': R[2]}); p.art(11, 8, ['b..', 'bc.', 'bbc', 'bbc', '.bc'], {'b': R[2], 'c': R[4]}); p.rect(6, 12, 4, 2, OR[2]); p.rect(7, 12, 2, 3, Y[1])


@ik('room_art')
def _(p):
    p.ell(7, 9, 6.2, 5.2, T[2]); p.ell(6.6, 8.4, 5.6, 4.6, T[1]); p.ell(9.4, 11, 1.4, 1.2, None)
    for x, y, c in ((3, 7, R), (6, 5, Y), (3, 10, G), (6, 12, B), (9, 6, U)):
        p.rect(x, y, 2, 2, c[2]); p.px(x, y, c[1])
    p.line(14, 2, 10, 8, D[3]); p.line(13, 2, 9, 8, D[1]); p.rect(13, 1, 2, 2, R[2])


@ik('room_cafe')
def _(p):
    for x in (2, 4, 6):
        p.vl(x, 1, 5, S[1])
    p.rect(2, 6, 5, 2, S[2]); p.rect(3, 8, 3, 7, S[2]); p.vl(3, 8, 7, S[0]); p.vl(5, 8, 7, S[3]); p.rect(10, 1, 3, 8, S[1]); p.vl(10, 1, 8, S[0]); p.vl(12, 1, 8, S[3]); p.px(12, 1, None); p.rect(10, 9, 3, 6, T[2]); p.vl(10, 9, 6, T[1]); p.vl(12, 9, 6, T[4])


@ik('room_class')
def _(p):
    p.rect(1, 2, 14, 11, T[2]); p.hl(1, 2, 14, T[0]); p.vl(1, 2, 11, T[1]); p.hl(1, 12, 14, T[4]); b = P['board']; p.rect(2, 3, 12, 8, b[3]); p.hl(2, 3, 12, b[4]); p.art(3, 5, ['.#..##.#..', '#.#.#..#..', '###.##.###'.replace('###.##.###', '###.#..#.#'), '#.#.##.###'], {'#': W[0]}); p.hl(4, 13, 3, W[0]) if False else p.hl(4, 11, 3, W[0]); p.hl(9, 11, 2, Y[1])


@ik('room_counsel')
def _(p):
    p.rect(1, 1, 14, 10, W[0]); p.hl(1, 10, 14, W[2]); p.vl(14, 1, 10, W[2])
    for x, y in ((1, 1), (14, 1), (1, 10), (14, 10)):
        p.px(x, y, None)
    p.rect(4, 11, 4, 1, W[1]); p.rect(4, 12, 3, 1, W[1]); p.rect(4, 13, 1, 1, W[2]); p.art(4, 3, ['.aa.bb.', 'aabbbbc', 'abbbbbc', '.bbbbc.', '..bbc..', '...c...'], {'a': R[0], 'b': R[2], 'c': R[3]})


@ik('room_gym')
def _(p):
    p.boll(7.5, 7.5, 6.95, 6.95, 'orange', 1, 4)
    for i in range(15):
        if p.get(i, 7):
            p.px(i, 7, D[4])
        if p.get(7, i):
            p.px(7, i, D[4])
    for y, a in ((2, 1), (3, 2), (4, 3), (5, 3), (6, 4), (8, 4), (9, 3), (10, 3), (11, 2), (12, 1)):
        p.px(2 + a, y, D[4]) if p.get(2 + a, y) else None; p.px(12 - a, y, D[4]) if p.get(12 - a, y) else None


@ik('room_lab')
def _(p):
    p.hl(1, 1, 14, T[1])
    for x, c in ((2, B), (6, R), (10, G)):
        p.rect(x, 2, 3, 10, Z[0]); p.rect(x, 6, 3, 6, c[2]); p.vl(x, 6, 6, c[1]); p.vl(x + 2, 6, 6, c[3]); p.px(x + 1, 12, c[3]); p.hl(x, 6, 3, c[0])
    p.rect(1, 4, 13, 1, T[2]); p.rect(1, 13, 14, 2, T[2]); p.hl(1, 13, 14, T[0]); p.hl(1, 14, 14, T[4]); p.vl(1, 2, 12, T[2]); p.vl(14, 1, 13, T[4])


@ik('room_library')
def _(p):
    for x, y, w, c in ((1, 3, 3, R), (4, 1, 4, B), (8, 4, 3, Y)):
        p.rect(x, y, w, 14 - y, c[2]); p.vl(x, y, 14 - y, c[1]); p.vl(x + w - 1, y, 14 - y, c[3]); p.hl(x, y, w, c[0]); p.hl(x, y + 2, w, W[0]); p.hl(x, 11, w, c[4])
    for i in range(3):
        for j in range(10):
            p.px(11 + i + j // 5, 4 + j, G[1 + i])
    p.hl(1, 14, 14, T[2])


@ik('room_nurse')
def _(p):
    p.rect(1, 3, 14, 11, R[2]); p.hl(1, 3, 14, R[0]); p.vl(1, 4, 9, R[1]); p.hl(1, 13, 14, R[4]); p.vl(14, 4, 9, R[3]); p.rect(5, 1, 6, 1, S[2]); p.px(5, 2, S[1]); p.px(10, 2, S[3])
    for x, y in ((1, 3), (14, 3), (1, 13), (14, 13)):
        p.px(x, y, None)
    p.rect(6, 5, 4, 7, W[0]); p.rect(4, 7, 8, 3, W[0]); p.hl(6, 11, 4, W[3]); p.hl(4, 9, 2, W[3]); p.hl(10, 9, 2, W[3])


@ik('room_observatory')
def _(p):
    for i in range(9):
        x, y = 4 + i, 9 - i
        for k in range(4):
            p.px(x + (k + 1) // 2, y + k // 2, Q[k]); p.px(x + k // 2, y + (k + 1) // 2, Q[k])
    p.vl(8, 10, 5, D[2]); p.line(7, 10, 4, 14, D[1]); p.line(9, 10, 12, 14, D[3]); p.px(13, 1, Z[0]); p.px(14, 2, Z[1]); p.rect(3, 9, 2, 2, K[3])
    for x, y in ((3, 2), (2, 3), (3, 3), (4, 3), (3, 4)):
        p.px(x, y, Y[0] if (x, y) == (3, 3) else Y[1])


@ik('room_pool')
def _(p):
    for x in (6, 11):
        p.rect(x, 2, 2, 9, S[1]); p.vl(x + 1, 2, 9, S[3])
    p.hl(6, 1, 4, S[0]); p.hl(11, 1, 4, S[0]) if False else None
    for y in (4, 7):
        p.hl(8, y, 3, S[1]); p.hl(8, y + 1, 3, S[3])
    p.rect(1, 9, 14, 6, B[2]); p.rect(1, 12, 14, 3, B[3])
    for x in range(1, 15):
        a = (x // 2) % 3
        p.px(x, 9, Z[0] if a else None); p.px(x, 10, Z[1] if a == 0 else B[1]); p.px((x + 3) % 14 + 1, 12, Z[1] if a == 1 else B[2])


@ik('room_principal')
def _(p):
    p.rect(1, 1, 14, 14, N[3]); p.vl(1, 1, 14, N[2]); p.vl(14, 1, 14, N[4])
    for i in range(6):
        p.hl(3 + i, 1 + i * 1, 10 - 2 * i, W[0])
    for i in range(5):
        p.px(3 + i, 2 + i, N[1]); p.px(12 - i, 2 + i, N[4]); p.px(2 + i, 2 + i, N[2]); p.px(13 - i, 2 + i, N[3])
    p.rect(7, 2, 2, 2, R[2]); p.rect(6, 4, 4, 5, R[2]); p.vl(6, 4, 5, R[1]); p.vl(9, 4, 5, R[3]); p.rect(7, 9, 2, 2, R[3]); p.px(11, 9, Q[1]); p.px(12, 9, Q[2]); p.vl(7, 11, 4, N[4]); p.px(6, 13, Q[1])


@ik('room_psych')
def _(p):
    p.boll(4.6, 6.5, 3.9, 4.2, 'pink', 0, 2); p.boll(10.4, 6.5, 3.9, 4.2, 'pink', 1, 3); p.rect(5, 3, 5, 8, PI[1]); p.rect(6, 11, 5, 2, PI[2]); p.vl(7, 2, 10, PI[4])
    for a in ((3, 4, 2), (2, 7, 3), (4, 9, 2), (9, 4, 3), (11, 6, 2), (9, 8, 3), (12, 9, 1)):
        p.hl(*a, PI[3])


@ik('room_reception')
def _(p):
    p.boll(7.5, 9, 5.8, 5.6, 'gold', 0, 3); p.rect(0, 11, 16, 5, None); p.rect(1, 11, 14, 1, Q[3]); p.rect(1, 12, 14, 2, T[2]); p.hl(1, 12, 14, T[0]); p.hl(1, 13, 14, T[4]); p.rect(7, 2, 2, 2, R[2]); p.px(7, 2, R[0])


@ik('room_staff', kant=False)
def _(p):
    p.rect(2, 6, 9, 8, W[0]); p.vl(2, 6, 8, '#ffffff'); p.vl(10, 6, 8, W[3]); p.vl(9, 6, 8, W[2]); p.hl(2, 13, 9, W[3]); p.rect(2, 8, 9, 3, R[2]); p.vl(2, 8, 3, R[1]); p.vl(10, 8, 3, R[3]); p.hl(3, 6, 7, D[3]); p.hl(11, 7, 3, W[1]); p.hl(11, 11, 3, W[3]); p.vl(13, 7, 5, W[2]); p.rect(1, 14, 12, 1, W[2]); p.kontur()
    p.px(4, 4, W[2]); p.px(5, 3, W[1]); p.px(4, 2, W[2]); p.px(8, 4, W[2]); p.px(9, 3, W[1]); p.px(8, 2, W[2])


@ik('room_toilet')
def _(p):
    p.rect(3, 1, 9, 5, W[0]); p.hl(3, 5, 9, W[3]); p.vl(11, 1, 5, W[2]); p.px(10, 2, S[3]); p.rect(2, 7, 11, 3, W[0]); p.hl(3, 7, 9, Z[2]); p.hl(4, 7, 5, Z[0]); p.hl(2, 9, 11, W[2]); p.rect(4, 10, 7, 2, W[1]); p.hl(4, 11, 7, W[3]); p.rect(5, 12, 5, 3, W[1]); p.vl(9, 12, 3, W[3]); p.hl(4, 14, 7, W[2]); p.rect(5, 6, 5, 1, W[2])


def hogtalare(p):
    p.rect(1, 6, 3, 4, W[1]); p.hl(1, 9, 3, W[3])
    for i in range(5):
        p.vl(4 + i, 5 - i, 6 + 2 * i, W[0]); p.px(4 + i, 10 + i, W[3])
    p.vl(8, 1, 14, W[2])


@ik('sound_off')
def _(p):
    hogtalare(p)
    for i in range(5):
        p.px(10 + i, 5 + i, R[2]); p.px(14 - i, 5 + i, R[2]); p.px(10 + i, 6 + i, R[3]) if i < 4 else None; p.px(14 - i, 6 + i, R[2]) if i < 4 else None


@ik('sound_on')
def _(p):
    hogtalare(p); p.vl(10, 6, 4, Z[1]); p.vl(13, 4, 8, Z[1]); p.px(12, 3, Z[1]); p.px(12, 12, Z[2])


@ik('student')
def _(p):
    s = SK
    p.rect(4, 6, 8, 6, s[2]); p.vl(11, 6, 6, s[3]); p.px(3, 8, s[2]); p.px(12, 8, s[3]); p.rect(3, 2, 10, 4, R[2]); p.hl(4, 1, 8, R[1]); p.hl(4, 2, 4, R[0]); p.vl(12, 2, 4, R[3]); p.hl(2, 5, 12, R[3]); p.hl(4, 6, 8, D[3]); p.px(6, 8, INK); p.px(9, 8, INK); p.px(5, 9, PI[1]); p.px(10, 9, PI[1]); p.hl(7, 10, 2, s[4]); p.rect(3, 12, 10, 3, B[2]); p.hl(3, 12, 10, B[1]); p.vl(12, 12, 3, B[3]); p.vl(4, 12, 3, Y[2]); p.vl(11, 12, 3, Y[3]); p.px(7, 1, W[0])


@ik('teacher')
def _(p):
    s = SK
    p.rect(4, 3, 8, 8, s[2]); p.vl(11, 4, 7, s[3]); p.rect(3, 2, 10, 3, D[3]); p.hl(4, 1, 8, D[2]); p.vl(3, 3, 5, D[3]); p.vl(12, 3, 5, D[4]); p.hl(5, 1, 3, D[1]); p.rect(4, 6, 3, 3, Z[1]); p.rect(9, 6, 3, 3, Z[1]); p.px(5, 7, INK); p.px(10, 7, INK)
    for x in (4, 9):
        p.hl(x, 5, 3, N[3]); p.vl(x - 1, 6, 2, N[3]); p.vl(x + 3, 6, 2, N[3]) if x == 4 else None; p.hl(x, 8, 3, N[3])
    p.hl(7, 10, 2, s[4]); p.rect(2, 11, 12, 4, G[3]); p.hl(2, 11, 12, G[2]); p.rect(6, 11, 4, 4, W[0]); p.vl(7, 11, 4, R[2]); p.vl(8, 11, 4, R[3]); p.vl(13, 11, 4, G[4])


@ik('trophy')
def _(p):
    p.rect(4, 1, 8, 6, Q[1]); p.rect(5, 7, 6, 2, Q[2]); p.vl(4, 1, 6, Q[0]); p.vl(5, 1, 7, Q[0]); p.vl(10, 1, 7, Q[2]); p.vl(11, 1, 6, Q[3]); p.hl(4, 1, 8, Y[0]); p.hl(1, 2, 3, Q[1]); p.vl(1, 2, 4, Q[1]); p.hl(2, 6, 2, Q[2]); p.hl(12, 2, 3, Q[2]); p.vl(14, 2, 4, Q[3]); p.hl(12, 6, 2, Q[3]); p.rect(7, 9, 2, 3, Q[2]); p.px(8, 9, Q[4]); p.vl(8, 10, 2, Q[3]); p.rect(4, 12, 8, 1, Q[1]); p.rect(3, 13, 10, 2, D[2]); p.hl(3, 13, 10, D[1]); p.hl(3, 14, 10, D[4]); p.px(7, 3, W[0]); p.px(8, 4, Y[0])


# ================================================================ akommor 12x12
def huvud12(p, hud='skin1', har=None, y=1):
    s = P[hud]
    p.rect(1, y + 1, 10, 8, s[2]); p.rect(2, y, 8, 10, s[2]); p.hl(3, y, 5, s[1]); p.vl(1, y + 2, 5, s[1]); p.vl(10, y + 2, 6, s[3]); p.hl(3, y + 9, 7, s[3]); p.px(9, y + 8, s[3])
    if har:
        r = ramp(har); p.rect(2, y, 8, 2, r[2]); p.hl(3, y, 6, r[1]); p.vl(1, y + 1, 3, r[2]); p.vl(10, y + 1, 3, r[3])


def ogon(p, y=5, c=INK):
    p.rect(3, y, 1, 2, c); p.rect(7, y, 1, 2, c)


@ik('c_chlorine', 12)
def _(p):
    huvud12(p); p.rect(1, 2, 10, 2, B[2]); p.rect(2, 1, 8, 1, B[1]); p.hl(2, 2, 4, Z[0]); p.rect(2, 5, 3, 2, W[0]); p.rect(7, 5, 3, 2, W[0]); p.px(3, 6, R[2]); p.px(8, 6, R[2]); p.px(2, 5, R[1]); p.px(9, 5, R[1]); p.hl(5, 9, 3, R[3])


@ik('c_cramp', 12)
def _(p):
    s = SK
    p.rect(2, 1, 4, 8, s[2]); p.vl(2, 1, 8, s[1]); p.vl(5, 1, 8, s[3]); p.rect(2, 9, 6, 2, s[2]); p.hl(2, 10, 6, s[3]); p.px(1, 4, s[2]); p.px(1, 5, s[2]); p.art(7, 1, ['..a', '.ab', 'aab', '.ab', '.b.'], {'a': Y[1], 'b': Q[2]})


@ik('c_daydream', 12)
def _(p):
    p.boll(4, 4.5, 3, 3, 'pink', 0, 2); p.boll(7.6, 4.2, 3, 3, 'pink', 0, 2); p.rect(3, 5, 6, 3, PI[1]); p.hl(3, 7, 6, PI[2]); p.rect(5, 2, 2, 4, '#ffffff') if False else None; p.art(4, 3, ['.a.', 'aaa', 'a.a'], {'a': Y[1]}); p.px(4, 9, PI[1]); p.px(2, 10, PI[2])


@ik('c_doodle', 12)
def _(p):
    for i in range(7):
        p.px(9 - i, 1 + i, R[1]); p.px(10 - i, 1 + i, R[2]); p.px(10 - i, 2 + i, R[3])
    p.px(2, 8, T[1]); p.px(3, 8, T[1]); p.px(2, 9, INK); p.art(1, 9, ['..a..a...', '.a.aa.a.a', 'a......a.'], {'a': B[3]})


@ik('c_feud', 12)
def _(p):
    for x, hd, hr in ((1, 'skin1', 'oak'), (7, 'skin3', 'dark')):
        s = P[hd]; p.rect(x, 5, 4, 6, s[2]); p.rect(x, 5, 4, 2, ramp(hr)[2]); p.px(x + 1, 8, INK); p.px(x + 2, 8, INK); p.hl(x + 1, 10, 2, R[3])
    p.art(4, 0, ['..a.', '.aa.', 'aaaa', '.aa.', '.a..'], {'a': Y[1]})


@ik('c_forget', 12)
def _(p):
    p.art(4, 0, ['.aa.', 'a..a', '...a', '..a.', '....', '..a.'], {'a': R[2]}); p.rect(1, 7, 10, 4, W[0]); p.hl(1, 10, 10, N[2]); p.vl(5, 7, 4, W[3]); p.vl(6, 7, 4, W[2]); p.hl(2, 8, 3, W[4]); p.hl(7, 8, 3, W[4])


@ik('c_giggle', 12)
def _(p):
    huvud12(p); p.hl(2, 4, 3, INK); p.hl(7, 4, 3, INK); p.px(2, 5, INK); p.px(9, 5, INK); p.rect(3, 6, 6, 3, R[4]); p.hl(3, 6, 6, W[0]); p.hl(4, 8, 4, R[1]); p.px(1, 6, Z[1]); p.px(10, 6, Z[1])


@ik('c_homesick', 12)
def _(p):
    for i in range(5):
        p.hl(5 - i, 1 + i, 2 + 2 * i, B[2]); p.px(5 - i, 1 + i, B[0])
    p.hl(1, 5, 10, B[3]); p.rect(2, 6, 8, 5, W[0]); p.hl(2, 10, 8, W[3]); p.vl(9, 6, 5, W[2]); p.art(4, 6, ['a.b', 'abb', '.b.'], {'a': R[1], 'b': R[2]})


@ik('c_inky', 12)
def _(p):
    s = SK
    for x, y in ((2, 3), (4, 1), (6, 1), (8, 2)):
        p.vl(x, y, 6, s[2]); p.px(x, y, B[3])
        p.vl(x + 1, y, 6, s[2]); p.px(x + 1, y, B[3]); p.px(x, y + 1, B[2])
    p.rect(2, 6, 8, 5, s[2]); p.rect(1, 7, 1, 2, s[2]); p.px(10, 6, s[3]); p.px(3, 5, s[4]); p.px(5, 4, s[4]); p.px(7, 4, s[4]); p.rect(5, 7, 3, 2, B[2]); p.px(4, 8, B[3]); p.hl(3, 10, 6, s[3])


@ik('c_late', 12)
def _(p):
    p.ell(5.5, 6, 4.8, 4.6, R[2]); p.ell(5.5, 6, 3.5, 3.4, W[0]); p.px(2, 3, R[0]); p.px(3, 2, R[0]); p.vl(5, 4, 3, INK); p.hl(5, 6, 3, INK); p.px(1, 1, R[2]); p.px(2, 0, R[1]); p.px(10, 1, R[3]); p.px(9, 0, R[2]); p.px(2, 11, K[2]); p.px(9, 11, K[2])


@ik('c_lonely', 12, None, kant=False)
def _(p):
    p.boll(3.6, 4, 2.6, 2.4, 'steel', 0, 2); p.boll(7.4, 3.6, 3, 2.8, 'steel', 0, 3); p.rect(2, 4, 8, 3, S[1]); p.hl(2, 6, 8, S[3])
    p.kontur()
    for x, y in ((3, 9), (6, 10), (9, 9)):
        p.px(x, y, B[2]); p.px(x, y + 1, B[3])


@ik('c_mathpanic', 12, None, kant=False)
def _(p):
    a = {'a': N[2], 'b': U[2]}
    p.art(1, 1, ['aaa...aaa', '..a.a...a', '.a.aaa.a.', 'a...a.a..', 'aaa...aaa', '.........', 'bbb..bbb.', '....b...b', 'bbb.b.b.b', '....b.bb.'], a)


@ik('c_nerves', 12)
def _(p):
    s = SK
    p.rect(3, 1, 5, 4, s[2]); p.rect(2, 5, 7, 6, s[2]); p.vl(2, 5, 6, s[1]); p.vl(8, 5, 6, s[3]); p.rect(3, 6, 5, 4, W[0]); p.px(4, 7, R[2]); p.px(6, 7, R[2]); p.px(5, 8, R[2]); p.px(4, 9, R[2]); p.px(6, 9, R[2]); p.px(4, 3, INK); p.px(6, 3, INK); p.hl(3, 1, 5, D[3]); p.px(10, 2, Z[1]); p.px(10, 3, B[2])


@ik('c_prank', 12)
def _(p):
    p.rect(1, 4, 10, 6, G[2]); p.rect(2, 2, 3, 2, G[1]); p.rect(7, 2, 3, 2, G[1]); p.px(3, 3, INK); p.px(8, 3, INK); p.hl(1, 4, 10, G[1]); p.hl(2, 6, 8, G[4]); p.px(1, 5, G[4]); p.px(10, 5, G[4]); p.rect(3, 8, 6, 2, G[0]); p.vl(10, 6, 4, G[3]); p.hl(1, 10, 3, G[3]); p.hl(8, 10, 3, G[3])


@ik('c_scrape', 12)
def _(p):
    for i in range(7):
        for k in range(4):
            p.px(2 + i + k // 2, 8 - i + (k + 1) // 2, T[(0, 1, 2, 3)[k]])
    p.rect(5, 4, 3, 3, W[1]); p.px(6, 5, W[3]); p.px(2, 11, R[2]); p.px(8, 9, R[2]); p.px(10, 8, R[1]); p.px(9, 10, R[2])


@ik('c_screen', 12)
def _(p):
    huvud12(p, 'skin0'); p.rect(2, 4, 3, 3, W[0]); p.rect(7, 4, 3, 3, W[0]); p.px(3, 5, B[3]); p.px(8, 5, B[3]); p.px(2, 4, B[1]); p.px(7, 4, B[1]); p.hl(2, 7, 3, U[1]); p.hl(7, 7, 3, U[1]); p.hl(5, 9, 2, SK[4])


@ik('c_sniffles', 12)
def _(p):
    huvud12(p); ogon(p, 4); p.rect(5, 6, 2, 2, R[1]); p.px(4, 7, R[1]); p.vl(6, 8, 3, Z[1]); p.px(2, 7, PI[1]); p.px(9, 7, PI[1])


@ik('c_spacey', 12)
def _(p):
    huvud12(p, 'skin1', None, 2); p.rect(2, 2, 8, 3, U[2]); p.rect(3, 1, 6, 1, U[1]); p.px(4, 2, W[0]); p.px(8, 3, W[0]); p.hl(0, 5, 12, Y[1]); p.px(3, 7, INK); p.px(7, 7, INK); p.hl(4, 9, 3, SK[4]); p.px(11, 4, Y[1])


@ik('c_sprain', 12)
def _(p):
    s = SK
    p.rect(3, 1, 4, 4, s[2]); p.vl(3, 1, 4, s[1]); p.rect(3, 5, 4, 4, W[0]); p.rect(3, 8, 7, 3, W[0]); p.hl(3, 6, 4, W[3]); p.px(5, 8, W[3]); p.px(7, 9, W[3]); p.hl(3, 10, 5, W[2]); p.rect(9, 8, 2, 3, s[2]); p.px(10, 10, s[3]); p.px(5, 5, R[2]); p.px(5, 4, R[1]) if False else None


@ik('c_stagefright', 12)
def _(p):
    p.boll(5.5, 3, 2.6, 2.6, 'steel', 0, 3); p.px(5, 2, S[3]); p.px(7, 3, S[3]); p.px(5, 4, S[4]); p.rect(4, 5, 4, 1, Q[2]); p.rect(5, 6, 2, 5, K[2]); p.vl(5, 6, 5, K[1]); p.px(1, 4, Z[1]); p.px(1, 5, B[2]); p.px(10, 5, Z[1]); p.px(10, 6, B[2]); p.px(2, 8, Z[1]); p.px(9, 9, Z[1])


@ik('c_sugar', 12)
def _(p):
    p.boll(5.5, 6.5, 3, 3, 'pink', 0, 3); p.art(0, 4, ['a..', 'ab.', 'abb', 'ab.', 'a..'], {'a': PI[1], 'b': PI[2]}); p.art(9, 4, ['..b', '.bb', 'abb', '.ab', '..b'], {'a': PI[1], 'b': PI[3]}); p.vl(5, 4, 5, W[0]); p.px(3, 1, Y[1]); p.px(8, 1, Y[1]); p.px(2, 2, Y[1]); p.px(9, 2, Y[1])


@ik('c_testjitters', 12)
def _(p):
    p.rect(2, 1, 8, 10, W[0]); p.vl(9, 1, 10, W[2]); p.hl(2, 10, 8, W[3])
    for y in (3, 5):
        p.hl(4, y, 4, W[4]); p.px(3, y, INK) if False else None
    p.art(4, 7, ['aaa', '..a', '.a.'], {'a': R[2]}); p.px(0, 4, K[1]); p.px(0, 7, K[1]); p.px(11, 3, K[1]); p.px(11, 6, K[1])


@ik('c_yawn', 12)
def _(p):
    huvud12(p, 'skin1', None, 1); p.hl(2, 4, 3, INK); p.hl(6, 4, 3, INK); p.rect(4, 6, 4, 4, R[4]); p.rect(5, 8, 2, 2, R[1]); p.px(2, 6, Z[1]); p.art(8, 0, ['aaa', '.a.', 'aaa'], {'a': N[2]})


# ================================================================ tecknen
E = {}


def em(namn, w, hh, *a, kant=True):
    def d(f):
        p = Pix(w, hh); f(p, *a)
        if kant:
            p.kontur()
        E[namn] = p
        return f
    return d


def ea(namn, w, hh, rader, pal, x=0, y=0, kant=False):
    p = Pix(w, hh); p.art(x, y, rader, pal)
    if kant:
        p.kontur()
    E[namn] = p


ea('e_anger', 9, 9, ['..a..a...', '..a..a...', 'aab..baa.', '.........', '.........', 'aab..baa.', '..b..b...', '..b..b...'], {'a': R[2], 'b': R[3]}, 0, 0)
ea('e_apple', 7, 8, ['..dg.', '.rdr.', 'rrrRR', 'hrrRR', 'rrrRR', '.rRR.'], {'d': D[3], 'g': G[1], 'r': R[2], 'R': R[3], 'h': R[0]}, 1, 1, True)
ea('e_ball', 5, 5, ['.w.', 'wkw', '.W.'], {'w': W[0], 'W': W[3], 'k': K[4]}, 1, 1, True)
ea('e_bball', 5, 5, ['.a.', 'akb', '.b.'], {'a': OR[1], 'b': OR[3], 'k': D[4]}, 1, 1, True)
ea('e_bird_0', 7, 5, ['a.....a', 'ab...ba', '.abcba.', '..bbo..', '...b...'], {'a': K[2], 'b': K[3], 'c': K[1], 'o': OR[2]})
ea('e_bird_1', 7, 5, ['.......', '..bcb..', '.abbbo.', 'ab...ba', 'a.....a'], {'a': K[2], 'b': K[3], 'c': K[1], 'o': OR[2]})
ea('e_book', 9, 7, ['wwwkwww', 'wllkllw', 'wwwkwww', 'wllkllw', 'nnnknnn'], {'w': W[0], 'l': W[4], 'k': W[3], 'n': N[2]}, 1, 1, True)
ea('e_butterfly_0', 5, 4, ['aa.aa', 'abkba', '.bkb.', 'b...b'], {'a': PI[1], 'b': PI[2], 'k': K[4]})
ea('e_butterfly_1', 5, 4, ['.a.a.', '.bkb.', '.bkb.', '.....'], {'a': PI[1], 'b': PI[2], 'k': K[4]})
ea('e_exclaim', 3, 9, ['aab', 'aab', 'aab', 'aab', '.b.', '...', '...', 'aab', '.b.'], {'a': R[2], 'b': R[3]})
ea('e_hand', 6, 8, ['a.a.', 'aaab', 'abab', 'aaab', 'aabb', '.bb.'], {'a': SK[1], 'b': SK[3]}, 1, 1, True)
ea('e_heart', 9, 8, ['.ar.rr.', 'arrrrrR', 'arrrrrR', '.rrrrR.', '..rrR..', '...R...'], {'a': R[0], 'r': R[2], 'R': R[3]}, 1, 1, True)
ea('e_idea', 9, 11, ['..aaa..', '.awaab.', 'awwaabb', 'awaaabb', '.aaabb.', '..abb..', '..sss..', '..SSS..', '...S...'], {'a': Y[1], 'b': Y[2], 'w': '#ffffff', 's': S[1], 'S': S[3]}, 1, 1, True)
ea('e_note', 7, 9, ['..a..', '..aa.', '..a.a', '..a..', 'aaa..', 'aaa..', '.a...'], {'a': N[2]}, 1, 1, True)
ea('e_plane', 9, 6, ['wwwww..', '.wwWww.', '..WWwww', '....W..'], {'w': W[0], 'W': W[3]}, 1, 1, True)
ea('e_plus', 7, 7, ['..a..', '..a..', 'aaabb', '..b..', '..b..'], {'a': G[1], 'b': G[2]}, 1, 1, True)
ea('e_puff_0', 9, 7, ['.ww..', 'wwww.', '.WWW.'], {'w': W[0], 'W': W[3]}, 2, 2, True)
ea('e_puff_1', 9, 7, ['.ww.ww.', 'wwwwwww', 'wwwwwwW', '.wWwWW.'], {'w': W[0], 'W': W[3]}, 1, 1, True)
ea('e_puff_2', 9, 7, ['.ww.ww...', 'w.....w..', '.......w.', 'w......w.', '.w.w..w..', '...w.w...'], {'w': W[1]})
ea('e_question', 6, 9, ['.aaab.', 'aa..ab', '....ab', '...ab.', '..ab..', '..ab..', '......', '..ab..', '..ab..'], {'a': N[1], 'b': N[2]})
ea('e_rain', 9, 10, ['..sss....', '.ssssss..', 'sssssssS.', '.SSSSSS..', '.........', '.b..b..b.', '.b..b..b.', '...b..b..', '...b..b..'], {'s': S[1], 'S': S[3], 'b': B[2]})
ea('e_scribble', 9, 9, ['..kkk.k..', '.k...k.k.', 'k.kkk.k.k', 'k.k..kk.k', '.kk.k.k.k', 'k.kk..k.k', 'k..kkk.k.', '.k....k..', '..kkkk...'], {'k': K[4]})
ea('e_sparkle_0', 7, 7, ['...b...', '...a...', '..awa..', 'bawwwab', '..awa..', '...a...', '...b...'], {'a': Y[1], 'b': Q[1], 'w': '#ffffff'})
ea('e_sparkle_1', 7, 7, ['.......', '.b...b.', '..a.a..', '...w...', '..a.a..', '.b...b.', '.......'], {'a': Y[1], 'b': Q[1], 'w': '#ffffff'})
ea('e_steam_0', 5, 9, ['..w..', '...w.', '...w.', '..w..', '.w...', '.w...', '..w..', '...w.', '...w.'], {'w': W[1]})
ea('e_steam_1', 5, 9, ['..w..', '.w...', '.w...', '..w..', '...w.', '...w.', '..w..', '.w...', '.w...'], {'w': W[1]})
ea('e_sweat', 5, 7, ['.a.', '.a.', 'wab', 'aab', '.b.'], {'a': B[1], 'b': B[2], 'w': '#ffffff'}, 1, 1, True)
ea('e_thumb', 8, 8, ['.aa...', '.aa...', 'aaaaab', 'aaabbb', 'aaaaab', 'aabbb.'], {'a': SK[1], 'b': SK[3]}, 1, 1, True)
ea('e_whistle', 9, 7, ['ssssss.', 'sSsssRR', '.sssRRR', '..sSRR.', '..SS...'], {'s': S[1], 'S': S[3], 'R': R[2]}, 1, 1, True)
ea('e_zzz', 9, 9, ['....aaaaa', '.......a.', '......a..', '.....a...', '....aaaaa', 'bbb......', '..b......', '.b.......', 'bbb......'], {'a': N[1], 'b': B[2]})


def brak(p, f):
    """rokmolnet med armar och stjarnor (4 bilder)"""
    import random
    r = random.Random(f + 3)
    s = SK
    ut = [((3, 5), (22, 14), (24, 3)), ((2, 13), (21, 2), (25, 11)), ((4, 3), (14, 18), (24, 9)), ((2, 9), (12, 1), (23, 15))][f]
    for i, (x, y) in enumerate(ut):
        if i % 2 == 0:
            p.rect(x, y, 3, 3, s[2]); p.px(x, y, s[1]); p.px(x + 2, y + 2, s[3])
        else:
            p.rect(x - 1, y, 5, 3, R[2]); p.hl(x - 1, y, 5, R[1]); p.hl(x - 1, y + 2, 5, W[0])
    for cx, cy, rx, ry in ((8 + f % 2, 9, 5, 4.5), (18, 9 + f % 2, 5.4, 4.8), (13, 7, 6, 4.6), (11, 13, 6.4, 4.6), (18, 14 - f % 2, 5, 4)):
        p.boll(cx, cy, rx, ry, 'white', 0, 2)
    p.hl(8, 17, 10, W[3]); p.kontur()
    for _ in range(7):
        x, y = r.randrange(7, 20), r.randrange(6, 15)
        p.hl(x, y, 3, W[3]); p.px(x - 1, y - 1, W[3])
    for x, y in (((5, 2), (24, 9)), ((3, 6), (18, 19)), ((9, 1), (3, 16)), ((25, 5), (6, 18)))[f]:
        for a, b in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            p.px(x + a, y + b, '#ffffff' if (a, b) == (0, 0) else Y[1])


for f_ in range(4):
    em('e_fight_%d' % f_, 28, 22, f_, kant=False)(brak)


if __name__ == '__main__':
    if '--prov' in sys.argv:
        karta(sorted(I.items()) + sorted(E.items()), 'ny-ikoner.png', 5, 1500)
    else:
        for k, p in I.items():
            spara(p, 'icons/%s.png' % k)
        for k, p in E.items():
            spara(p, 'emotes/%s.png' % k)
        print('ikoner', len(I), 'tecken', len(E))
