# -*- coding: utf-8 -*-
"""Skoldjuren (grafiker D): ark 64x48, ruta 16x16.
Kolumner: 0 star, 1 steg 1, 2 steg 2, 3 sitter/glad. Rader: 0 framifran (soder), 1 bakifran (norr), 2 fran hoger (oster).
Fotterna star pa rutans nedersta rad (y = 15). Kroppen och huvudet ritas i egna lager med egen kontur."""
from pal import *

ORDER = ['pet_cat', 'pet_rabbit', 'pet_dog', 'pet_turtle']
S, N, E = 0, 1, 2


def layers(*ls):
    c = C(16, 16)
    for l in ls:
        l.outline()
        c.blit(l)
    return c


def feet_front(b, p, col, xs=((5, 6), (9, 10))):
    """Fotter framifran/bakifran; i steg 1 lyfts vanster fot, i steg 2 hoger."""
    for i, (x0, x1) in enumerate(xs):
        if (p == 1 and i == 0) or (p == 2 and i == 1):
            continue
        b.hl(x0, x1, 15, col)


def legs_side(b, p, col, foot, back=3, front=9):
    """Fyra ben fran sidan: sta, isar (steg 1), ihop (steg 2)."""
    sh = {0: (0, 0), 1: (-1, 1), 2: (1, -1)}[p]
    for x0, d in ((back, sh[0]), (front, sh[1])):
        b.rect(x0 + d, 14, x0 + d + 1, 15, col)
        b.hl(x0 + d, x0 + d + 1, 15, foot)


# ---------------------------------------------------------------- katten Smulan
def cat(d, p):
    BASE, DK, LT = O1, OD, W1
    b, h = C(16, 16), C(16, 16)
    sit = p == 3
    if d in (S, N):
        m = (lambda x: x) if d == S else (lambda x: 15 - x)       # svansen byter sida bakifran
        if sit:
            b.pts([(m(11), 15), (m(12), 15), (m(13), 15), (m(13), 14)], BASE); b.px(m(13), 13, LT)
            b.rect(4, 12, 11, 15, BASE); b.pts([(4, 12), (11, 12)], None)
            if d == S:
                b.rect(7, 12, 8, 14, LT); b.pts([(6, 15), (9, 15)], LT)
        else:
            b.pts([(m(11), 14), (m(12), 14), (m(12), 13), (m(13), 13), (m(13), 12), (m(13), 11)], BASE)
            b.px(m(13), 10, LT)
            b.rect(5, 12, 10, 14, BASE)
            if d == S:
                b.rect(7, 12, 8, 13, LT)
            feet_front(b, p, LT)
        if d == N:
            b.hl(6, 9, 13, DK)
        h.ell(3, 4, 12, 10, BASE)
        h.pts([(3, 3), (4, 3), (5, 3), (3, 2), (4, 2), (12, 3), (11, 3), (10, 3), (12, 2), (11, 2)], BASE)
        if d == S:
            h.pts([(4, 3), (11, 3)], PK)
            h.pts([(7, 4), (8, 4), (6, 5), (9, 5), (3, 8), (12, 8)], DK)
            if sit:
                h.hl(5, 6, 7, OUT); h.hl(9, 10, 7, OUT)
            else:
                h.vl(6, 7, 8, OUT); h.vl(9, 7, 8, OUT)
            h.pts([(6, 9), (7, 9), (8, 9), (9, 9), (7, 10), (8, 10)], LT)
            h.pts([(7, 8), (8, 8)], PK)
        else:
            h.hl(7, 8, 5, DK); h.hl(5, 10, 7, DK); h.hl(6, 9, 9, DK)
    else:
        if sit:
            b.pts([(0, 14), (1, 15), (2, 15), (0, 13)], BASE); b.px(0, 12, LT)
            b.ell(2, 9, 9, 16, BASE); b.rect(3, 13, 9, 15, BASE)
            b.rect(9, 11, 10, 15, BASE); b.hl(9, 10, 15, LT); b.vl(10, 11, 13, LT)
            b.pts([(4, 10), (6, 10), (4, 11), (3, 12)], DK)
        else:
            b.pts([(2, 11), (1, 10), (1, 9), (1, 8), (2, 7)], BASE); b.px(2, 6, LT)
            b.rect(3, 10, 10, 13, BASE); b.hl(5, 9, 13, LT)
            b.pts([(4, 10), (6, 10), (8, 10), (4, 11), (6, 11)], DK)
            legs_side(b, p, BASE, LT)
        h.ell(8, 4, 14, 10, BASE)
        h.pts([(9, 3), (10, 3), (9, 2), (12, 3), (13, 3), (13, 2)], BASE); h.px(13, 3, PK)
        h.pts([(10, 4), (10, 5), (8, 7), (9, 7)], DK)
        if sit:
            h.hl(11, 12, 7, OUT)
        else:
            h.vl(12, 6, 7, OUT)
        h.pts([(13, 8), (14, 8), (12, 9), (13, 9), (11, 9)], LT); h.px(14, 7, PK)
    return layers(b, h)


# ---------------------------------------------------------------- kaninen Nuppe
def rabbit(d, p):
    BASE, SH, GR = W1, W2, W3
    b, h = C(16, 16), C(16, 16)
    sit = p == 3
    if d in (S, N):
        if sit:
            b.rect(4, 12, 11, 15, BASE); b.pts([(4, 12), (11, 12)], None); b.vl(11, 13, 15, SH)
        else:
            b.rect(5, 12, 10, 14, BASE); b.vl(10, 12, 14, SH)
            if p == 1:                                               # hoppet: benen strackta
                b.rect(5, 15, 6, 15, SH); b.rect(9, 15, 10, 15, SH)
            else:
                b.hl(4, 6, 15, BASE); b.hl(9, 11, 15, BASE); b.px(11, 15, SH)
        if d == N:
            b.pts([(6, 13), (9, 13), (7, 12), (8, 12), (6, 14), (9, 14)], GR)     # svanstofsen
            b.rect(7, 13, 8, 14, BASE)
        ey = 2 if p == 2 else 1                                      # oronen sjunker vid landningen
        h.rect(4, ey, 5, 6, BASE); h.rect(10, ey, 11, 6, GR)
        h.ell(4, 5, 11, 11, BASE)
        if d == S:
            h.vl(5, ey + 1, 4, PK); h.vl(10, ey + 1, 4, PK)
            h.pts([(9, 6), (10, 6), (10, 7), (9, 7), (10, 8)], GR)
            if sit:
                h.hl(5, 6, 8, OUT); h.hl(9, 10, 8, OUT)
            else:
                h.vl(6, 7, 8, OUT); h.vl(9, 7, 8, OUT)
            h.pts([(7, 9), (8, 9)], PK)
            h.pts([(5, 10), (10, 10), (10, 9)], SH)
        else:
            h.pts([(8, 6), (9, 6), (9, 7), (10, 7), (10, 8)], GR); h.pts([(10, 9), (10, 10), (9, 10)], SH)
    else:
        if sit:
            b.ell(2, 9, 9, 16, BASE); b.rect(3, 13, 9, 15, BASE)
            b.rect(9, 11, 10, 15, BASE); b.hl(3, 6, 15, SH)
            b.pts([(1, 13), (1, 12), (2, 12)], BASE)
            b.pts([(4, 10), (5, 10), (5, 11), (6, 10)], GR)
        else:
            b.ell(3, 8, 11, 14, BASE); b.rect(4, 12, 10, 14, BASE)
            b.pts([(2, 10), (2, 11), (1, 10), (1, 9), (2, 9)], BASE)                     # svanstofs
            b.pts([(4, 9), (5, 8), (6, 8), (5, 9), (6, 9), (7, 9)], GR)
            b.hl(5, 9, 14, SH)
            if p == 1:                                               # i luften: bakbenen strackta bakat
                b.pts([(3, 15), (2, 15), (1, 14), (2, 14), (11, 15), (12, 14), (11, 14)], BASE)
            elif p == 2:                                             # landar: framtassarna fore
                b.hl(4, 7, 15, BASE); b.px(4, 15, SH); b.hl(11, 12, 15, BASE)
            else:
                b.hl(3, 6, 15, BASE); b.px(3, 15, SH); b.hl(10, 11, 15, BASE)
        ey = 1 if p == 2 else 0
        h.line(10, 3 + ey, 8, ey, GR, 2)                             # bortre orat
        h.line(8, 3 + ey, 6, ey, BASE, 2)
        h.pts([(8, 3 + ey), (7, 2 + ey)], PK)
        h.ell(8, 5, 14, 11, BASE)
        if sit:
            h.hl(11, 12, 8, OUT)
        else:
            h.vl(12, 7, 8, OUT)
        h.px(14, 8, PK); h.pts([(12, 10), (13, 10), (11, 11)], SH)
        h.pts([(9, 6), (9, 7)], GR)
    c = layers(b, h)
    if p == 1 and not sit:                                           # hoppet uppe: 2 px upp
        n = C(16, 16)
        n.blit(c, 0, -2)
        return n
    return c


# ---------------------------------------------------------------- hunden Tass
def dog(d, p):
    BASE, DK, EAR, LT = T2, T3, T4, W1
    b, h = C(16, 16), C(16, 16)
    sit = p == 3
    if d in (S, N):
        m = (lambda x: x) if d == S else (lambda x: 15 - x)
        if sit:                                                      # svansen viftar: rakt upp och utat
            b.pts([(m(12), 13), (m(13), 12), (m(14), 11), (m(13), 13)], BASE); b.px(m(14), 10, LT)
            b.rect(4, 12, 11, 15, BASE); b.pts([(4, 12), (11, 12)], None)
            if d == S:
                b.rect(7, 12, 8, 14, LT); b.pts([(6, 15), (9, 15)], LT)
        else:
            b.pts([(m(11), 13), (m(12), 13), (m(12), 12), (m(13), 12)], BASE); b.px(m(13), 11, LT)
            b.rect(5, 12, 10, 14, BASE); b.vl(10, 12, 14, DK)
            if d == S:
                b.rect(7, 12, 8, 13, LT)
            feet_front(b, p, LT)
        if d == N:
            b.pts([(7, 13), (8, 13), (8, 12)], LT)                   # vit flack pa ryggen
        h.ell(3, 4, 12, 10, LT if d == S else BASE)
        if d == S:
            for y in range(4, 8):
                for x in list(range(3, 7)) + list(range(9, 13)):
                    if h.get(x, y):
                        h.px(x, y, BASE)
            h.pts([(3, 8), (12, 8)], BASE)
            if sit:
                h.hl(5, 6, 7, OUT); h.hl(9, 10, 7, OUT)
            else:
                h.vl(5, 6, 7, OUT); h.vl(10, 6, 7, OUT)
            h.pts([(7, 8), (8, 8)], OUT2)
            h.pts([(11, 10), (10, 10), (12, 9)], W2)
            if sit:
                h.pts([(7, 10), (8, 10)], PK); h.px(8, 11, PK)
        else:
            h.pts([(11, 9), (10, 10), (12, 8), (11, 10)], DK)
        h.rect(2, 5, 3, 9, EAR); h.rect(12, 5, 13, 9, EAR); h.pts([(3, 4), (12, 4)], EAR)
        h.pts([(2, 5), (12, 5)], DK)
    else:
        if sit:
            b.pts([(1, 12), (0, 11), (0, 10), (1, 13)], BASE); b.px(0, 9, LT)
            b.ell(2, 9, 9, 16, BASE); b.rect(3, 13, 9, 15, BASE)
            b.rect(9, 11, 10, 15, BASE); b.hl(9, 10, 15, LT); b.vl(10, 11, 13, LT)
            b.pts([(4, 11), (5, 11), (5, 12)], LT)
        else:
            b.pts([(2, 10), (1, 9), (1, 8)], BASE); b.px(1, 7, LT)
            b.rect(3, 10, 10, 13, BASE); b.hl(5, 9, 13, LT); b.pts([(5, 10), (6, 10), (6, 11)], LT)
            legs_side(b, p, BASE, LT)
        h.ell(8, 4, 14, 10, BASE)
        h.pts([(13, 7), (14, 7), (12, 8), (13, 8), (14, 8), (15, 8), (12, 9), (13, 9), (14, 9), (15, 7)], LT)
        h.px(15, 7, OUT2)
        if sit:
            h.hl(11, 12, 6, OUT); h.px(14, 10, PK); h.px(13, 10, PK)
        else:
            h.vl(12, 5, 6, OUT)
        h.rect(8, 5, 9, 9, EAR); h.px(9, 4, EAR); h.px(8, 5, DK)
    return layers(b, h)


# ---------------------------------------------------------------- skoldpaddan Turbo
def turtle(d, p):
    SKIN, SKD, SH, SHD, SHL, BEL = G2, G3, G3, G4, G1, SAND3
    b, h = C(16, 16), C(16, 16)
    glad = p == 3
    if d == S:
        b.ell(2, 4, 13, 15, SH); b.hl(2, 13, 15, None)
        b.pts([(4, 6), (5, 5), (6, 5), (3, 7), (3, 8), (7, 4)], SHL)
        b.pts([(12, 12), (13, 11), (12, 13), (13, 10), (11, 6), (12, 8), (8, 5), (9, 5)], SHD)
        b.hl(3, 12, 14, SHD)
        for i, (x0, x1) in enumerate(((3, 4), (11, 12))):
            if not ((p == 1 and i == 0) or (p == 2 and i == 1)):
                b.hl(x0, x1, 15, SKIN)
        h.ell(5, 7, 10, 12, SKIN)
        h.pts([(10, 10), (9, 12), (10, 11)], SKD)
        if glad:
            h.hl(5, 6, 9, OUT); h.hl(9, 10, 9, OUT); h.pts([(7, 11), (8, 11)], R2)
        else:
            h.vl(6, 9, 10, OUT); h.vl(9, 9, 10, OUT); h.pts([(7, 11), (8, 11)], SKD)
        h.hl(5, 10, 13, R1); h.pts([(10, 14), (11, 14)], R1); h.px(11, 15, R2); h.px(10, 13, R2)   # halsduk
    elif d == N:
        h.rect(6, 4, 9, 7, SKIN); h.pts([(6, 4), (9, 4)], None); h.px(9, 6, SKD)
        h.hl(6, 9, 7, R1); h.px(5, 7, R1)
        for i, (x0, x1) in enumerate(((2, 3), (12, 13))):
            if not ((p == 1 and i == 0) or (p == 2 and i == 1)):
                h.hl(x0, x1, 15, SKIN)
        h.pts([(7, 15), (8, 15)], SKIN)
        h.outline()
        b.ell(3, 7, 12, 15, SH); b.rect(4, 13, 11, 14, SH)
        b.pts([(5, 8), (6, 8), (4, 9), (4, 10)], SHL)
        b.pts([(7, 9), (8, 9), (6, 10), (9, 10), (6, 11), (9, 11), (7, 12), (8, 12)], SHD)   # monster
        b.pts([(5, 12), (10, 12), (4, 13), (11, 13), (7, 13), (8, 13), (7, 8), (8, 8)], SHD)
        b.hl(4, 11, 14, SHD)
        b.outline()
        c = C(16, 16)
        c.blit(h); c.blit(b)
        return c
    else:
        b.px(0, 12, SKIN); b.px(1, 12, SKIN)
        sh = {0: (0, 0), 1: (-1, 1), 2: (1, -1), 3: (0, 0)}[p]
        for x0, dd in ((3, sh[0]), (8, sh[1])):
            b.rect(x0 + dd, 14, x0 + dd + 1, 15, SKIN); b.px(x0 + dd + 1, 15, SKD)
        b.ell(1, 6, 10, 15, SH); b.rect(1, 14, 10, 15, None)
        b.hl(2, 9, 13, BEL)
        b.pts([(3, 7), (4, 7), (5, 6), (2, 8), (2, 9)], SHL)
        b.pts([(5, 8), (6, 8), (4, 9), (7, 9), (4, 10), (7, 10), (5, 11), (6, 11), (9, 10), (9, 11), (2, 11), (8, 8)], SHD)
        b.hl(2, 9, 12, SHD)
        h.ell(10, 5, 14, 9, SKIN); h.rect(10, 9, 11, 11, SKIN)
        h.pts([(13, 9), (12, 9)], SKD)
        if glad:
            h.hl(12, 13, 7, OUT)
        else:
            h.vl(13, 6, 7, OUT)
        h.rect(10, 10, 12, 11, R1); h.px(12, 11, R2)
        h.pts([(9, 9), (8, 9 if p != 1 else 8)], R1)                 # halsdukens flik
    return layers(b, h)


FN = {'pet_cat': cat, 'pet_rabbit': rabbit, 'pet_dog': dog, 'pet_turtle': turtle}


def sheet(name):
    s = C(64, 48)
    for row in range(3):
        for col in range(4):
            f = FN[name](row, col)
            assert (f.w, f.h) == (16, 16)
            s.blit(f, col * 16, row * 16)
    return s


def build():
    out = {}
    for name in ORDER:
        sheet(name).save('chars/%s.png' % name)
        out[name] = 'chars/%s.png' % name
    return out
