# -*- coding: utf-8 -*-
"""Skoldjuren: 4 kolumner (sta, steg 1, steg 2, sitta) x 3 rader (fram, bak, sida at hoger), rutor 16x16."""
import sys
from kit import Pix, P, mix, h, INK, spara, karta
W = P['white']; PI = P['pink']; R = P['red']; G = P['green']; T = P['wood']; D = P['oak']
KATT = tuple(h(c) for c in ('ffd08a', 'ffae58', 'f58a35', 'd4662c', 'a34528', '6b2c26'))
KANIN = W


def ben4(p, kol, y, c, tass, xs, steg):
    """fyra ben; kol 1 och 2 ar stegen"""
    for i, x in enumerate(xs):
        up = 1 if (kol == 1 and i % 2 == 0) or (kol == 2 and i % 2) else 0
        dx = 0 if not steg else (1 if (kol == 1 and i % 2 == 0) or (kol == 2 and i % 2) else -1 if kol else 0)
        p.rect(x + dx, y, 2, 15 - y - up, c); p.hl(x + dx, 14 - up, 2, tass)


def katt(rad, kol):
    p = Pix(16, 16); c = KATT; sitt = kol == 3
    if rad == 2:
        p.rect(3, 9, 8, 4, c[2]); p.hl(3, 9, 8, c[1]); p.hl(3, 12, 8, W[1]); p.px(5, 10, c[3]); p.px(7, 10, c[3]); p.px(5, 9, c[3]); p.px(7, 9, c[3])
        if sitt:
            p.rect(3, 8, 7, 7, c[2]); p.px(3, 8, None); p.hl(4, 8, 5, c[1]); p.rect(9, 9, 3, 6, c[2]); p.vl(11, 10, 4, W[1]); p.hl(9, 14, 3, W[0]); p.hl(1, 14, 3, c[3]); p.px(1, 13, c[2]); p.px(5, 10, c[3]); p.px(5, 11, c[3])
        else:
            ben4(p, kol, 12, c[3], W[0], (3, 5, 8, 10), True); p.vl(2, 6, 4, c[2]); p.px(1, 5, c[1]); p.px(1, 6, c[2])
        p.rect(8, 4, 6, 6, c[2]); p.hl(8, 4, 6, c[1]); p.vl(14, 6, 3, c[2]); p.vl(8, 2, 3, c[2]); p.vl(9, 3, 2, c[2]); p.vl(12, 2, 3, c[2]); p.vl(13, 3, 2, c[1]); p.px(9, 4, PI[1]); p.px(12, 6, INK); p.px(12, 7, INK); p.hl(12, 8, 3, W[0]); p.hl(11, 9, 3, W[1]); p.px(14, 7, PI[2]); p.px(9, 6, c[3]); p.px(9, 8, c[3])
        if sitt:
            p.px(12, 6, c[2])
    else:
        p.rect(4, 10, 8, 5, c[2]); p.vl(4, 10, 5, c[1]); p.vl(11, 10, 5, c[3])
        if sitt:
            p.rect(3, 12, 10, 3, c[2]); p.hl(3, 14, 10, c[3])
        p.vl(13, 9, 5, c[2]); p.px(12, 13, c[3]); p.px(14, 8, c[1]); p.px(13, 8, c[2])
        p.boll(7.5, 6.5, 5.6, 4.6, c, 1, 4); p.rect(3, 1, 2, 3, c[2]); p.px(5, 2, c[2]); p.px(3, 1, c[1]); p.rect(11, 1, 2, 3, c[3]); p.px(10, 2, c[2])
        if rad == 0:
            p.px(4, 3, PI[1]); p.px(11, 3, PI[2]); p.rect(6, 8, 4, 2, W[0]); p.px(5, 9, W[1]); p.px(10, 9, W[2]); p.hl(7, 8, 2, PI[2]); p.hl(7, 2, 2, c[3]); p.px(7, 3, c[3]); p.rect(6, 11, 4, 3, W[0]); p.hl(6, 13, 4, W[2])
            if sitt:
                p.hl(4, 7, 2, INK); p.hl(10, 7, 2, INK); p.px(3, 6, INK) if False else None
            else:
                p.rect(5, 6, 1, 2, INK); p.rect(10, 6, 1, 2, INK)
        else:
            for y in (3, 5, 7):
                p.hl(6, y, 4, c[3])
            p.hl(6, 12, 4, c[3]); p.px(14, 8, W[0])
        for i, x in enumerate((4, 10)):
            up = 1 if kol == i + 1 else 0
            p.hl(x, 14 - up, 2, W[0]) if rad == 0 or True else None
            if up:
                p.hl(x, 14, 2, None)
    p.kontur(); return p


def hund(rad, kol):
    p = Pix(16, 16); c = T; o = D; sitt = kol == 3
    if rad == 2:
        if sitt:
            p.rect(3, 9, 8, 6, c[2]); p.px(3, 9, None); p.hl(4, 9, 7, c[1]); p.rect(9, 10, 3, 5, W[1]); p.hl(3, 14, 9, W[0]); p.px(2, 12, c[2]); p.px(1, 11, W[0]); p.rect(3, 12, 5, 2, c[3])
        else:
            p.rect(3, 9, 9, 4, c[2]); p.hl(3, 9, 9, c[1]); p.rect(6, 9, 3, 3, W[0]); p.hl(3, 12, 9, W[2]); p.vl(2, 7, 3, c[2]); p.px(1, 6 + kol % 2, W[0]); ben4(p, kol, 12, c[3], W[0], (3, 5, 8, 10), True)
        p.rect(8, 4, 5, 6, c[2]); p.hl(8, 3, 5, c[1]); p.vl(12, 4, 3, W[0]); p.rect(13, 6, 2, 3, W[0]); p.hl(12, 9, 3, W[2]); p.px(15, 6, INK) if False else p.px(14, 6, INK); p.px(12, 6, INK); p.rect(8, 4, 3, 6, o[2]); p.vl(8, 4, 6, o[1]); p.vl(10, 5, 5, o[3]); p.px(13, 9, W[2])
        if sitt:
            p.px(13, 10, PI[2]); p.px(13, 9, PI[1])
    else:
        p.rect(4, 10, 8, 5, c[2]); p.vl(4, 10, 5, c[1]); p.vl(11, 10, 5, c[3]); p.vl(12, 10, 2, c[2]); p.px(13, 9 - (kol % 2), W[0]); p.px(13, 10, c[2])
        if sitt:
            p.rect(3, 12, 10, 3, c[2]); p.hl(3, 14, 10, c[3])
        p.boll(7.5, 6.2, 4.6, 4.8, c, 1, 4); p.rect(1, 3, 3, 7, o[2]); p.vl(1, 4, 5, o[1]); p.px(1, 3, None); p.vl(3, 4, 6, o[3]); p.rect(12, 3, 3, 7, o[2]); p.vl(12, 4, 6, o[3]); p.vl(14, 4, 5, o[3]); p.px(14, 3, None); p.px(4, 2, o[2]); p.px(11, 2, o[3])
        if rad == 0:
            p.vl(7, 2, 5, W[0]); p.vl(8, 2, 5, W[1]); p.rect(5, 7, 6, 3, W[0]); p.hl(6, 10, 4, W[2]); p.hl(7, 7, 2, INK); p.rect(6, 11, 4, 3, W[0]); p.hl(6, 11, 4, R[2]); p.px(7, 12, P['gold'][1])
            if sitt:
                p.hl(4, 6, 2, INK); p.hl(10, 6, 2, INK); p.rect(7, 9, 2, 2, PI[2]); p.px(7, 9, PI[1])
            else:
                p.rect(5, 5, 1, 2, INK); p.rect(10, 5, 1, 2, INK)
        else:
            p.hl(5, 11, 6, R[2]); p.rect(6, 13, 2, 1, W[1])
        for i, x in enumerate((4, 10)):
            up = 1 if kol == i + 1 else 0
            p.hl(x, 14 - up, 2, W[0])
            if up:
                p.hl(x, 14, 2, None)
    p.kontur(); return p


def kanin(rad, kol):
    p = Pix(16, 16); c = W; hopp = 1 if kol == 1 else 0; sitt = kol == 3; y = -hopp
    if rad == 2:
        p.ell(6, 11 + y, 4.8, 3.4, c[1]); p.ell(5.5, 10.4 + y, 3.8, 2.4, c[0]); p.hl(3, 14 + y, 7, c[3]); p.rect(1, 10 + y, 2, 2, '#ffffff')
        if hopp:
            p.hl(1, 13, 3, c[2]); p.hl(10, 12, 3, c[1])
        else:
            p.hl(4, 14, 5, c[0]); p.hl(10, 14, 2, c[1]); p.rect(9, 12, 3, 2, c[1])
        p.boll(11, 7.6 + y, 3.4, 3, c, 0, 3); p.rect(8, 1 + y if not hopp else 0, 2, 5, c[1]); p.vl(9, 2 + y, 4, PI[1]); p.rect(10, 1, 1, 4 + y, c[0]); p.px(12, 7 + y, INK) if not sitt else p.hl(11, 7, 2, INK); p.px(14, 8 + y, PI[2])
    else:
        p.rect(5, 10 + y, 6, 5 - 0, c[1]); p.vl(5, 10 + y, 5, c[0]); p.vl(10, 10 + y, 5, c[3])
        if hopp:
            p.hl(5, 14, 6, None)
        if sitt:
            p.rect(4, 12, 8, 3, c[1]); p.hl(4, 14, 8, c[3])
        p.boll(7.5, 7.6 + y, 4.4, 3.4, c, 0, 3)
        for x in (4, 9):
            p.rect(x, max(0, 1 + y), 3, 5, c[1]); p.vl(x, max(0, 1 + y), 5, c[0]); p.vl(x + 2, 1 + y if y == 0 else 0, 5, c[3])
            if rad == 0:
                p.vl(x + 1, 2 + y, 4, PI[1])
        if rad == 0:
            (p.hl(5, 7, 2, INK), p.hl(9, 7, 2, INK)) if sitt else (p.vl(5, 7 + y, 2, INK), p.vl(10, 7 + y, 2, INK)); p.hl(7, 8 + y, 2, PI[2]); p.px(4, 9 + y, PI[0]); p.px(11, 9 + y, PI[0]); p.hl(6, 13 + y, 1, c[3]); p.hl(9, 13 + y, 1, c[3])
        else:
            p.rect(6, 11 + y, 4, 3, '#ffffff'); p.hl(6, 13 + y, 4, c[2]); p.hl(6, 10 + y, 4, c[3])
    p.kontur(); return p


def skoldpadda(rad, kol):
    p = Pix(16, 16); g = P['forest']; l = G; sitt = kol == 3; d = {1: 1, 2: -1}.get(kol, 0)
    if rad == 2:
        for i, x in enumerate((3, 8)):
            p.rect(x + (d if i else -d), 12, 3, 3, l[3]); p.hl(x + (d if i else -d), 14, 3, l[4])
        p.boll(6.2, 9.4, 5.6, 5, 'forest', 1, 4); p.rect(0, 12, 13, 4, None)
        for i, x in enumerate((3, 8)):
            p.rect(x + (d if i else -d), 13, 3, 2, l[2]); p.hl(x + (d if i else -d), 14, 3, l[3])
        p.hl(1, 12, 11, P['sand'][2]); p.hl(1, 11, 11, g[4])
        for x, y in ((4, 7), (7, 6), (6, 9), (9, 8), (3, 10)):
            p.px(x, y, g[4]); p.px(x + 1, y, g[4])
        p.px(4, 6, g[0])
        p.rect(11, 6, 4, 5, l[2]); p.hl(11, 5, 3, l[1]); p.vl(11, 6, 3, l[1]); p.hl(12, 10, 3, l[3]); p.px(13, 7, INK) if not sitt else p.hl(12, 7, 2, INK); p.px(14, 9, l[4]); p.rect(11, 10, 2, 2, R[2]); p.px(11, 10, R[1]); p.px(0, 12, l[2])
    elif rad == 0:
        for i, x in enumerate((2, 11)):
            up = 1 if kol == i + 1 else 0
            p.rect(x, 12, 3, 3 - up, l[2]); p.hl(x, 14 - up, 3, l[3])
        p.boll(7.5, 8, 6.2, 5.8, 'forest', 1, 4); p.rect(3, 13, 10, 2, P['sand'][2]); p.hl(4, 14, 8, P['sand'][3])
        p.px(4, 5, g[0]); p.px(6, 3, g[0]); p.hl(9, 3, 2, g[4]); p.px(12, 6, g[4])
        p.boll(7.5, 8.4, 3.9, 3.7, 'green', 0, 3); p.rect(4, 12, 8, 1, R[2]); p.hl(4, 12, 3, R[1]); p.px(9, 13, R[3])
        (p.hl(5, 8, 2, INK), p.hl(9, 8, 2, INK)) if sitt else (p.vl(5, 7, 2, INK), p.vl(10, 7, 2, INK)); p.hl(7, 10, 2, l[4]); p.px(4, 9, PI[1]); p.px(11, 9, PI[1])
        if sitt:
            p.hl(6, 10, 4, l[4])
    else:
        for i, x in enumerate((2, 11)):
            up = 1 if kol == i + 1 else 0
            p.rect(x, 12, 3, 3 - up, l[2]); p.hl(x, 14 - up, 3, l[3])
        p.rect(5, 2, 6, 3, l[2]); p.hl(6, 1, 4, l[1]); p.vl(10, 2, 3, l[3]); p.boll(7.5, 9, 6.2, 5.2, 'forest', 1, 4); p.hl(4, 14, 8, P['sand'][3])
        for a in ((7, 5, 2, 1), (4, 8, 8, 1), (5, 11, 6, 1)):
            p.rect(*a, g[4])
        for x, y in ((7, 6), (7, 7), (5, 9), (5, 10), (10, 9), (10, 10), (3, 9), (12, 9)):
            p.px(x, y, g[4])
        p.px(5, 6, g[0]); p.px(4, 7, g[0])
    p.kontur(); return p


def ark(f):
    u = Pix(64, 48)
    for r in range(3):
        for k in range(4):
            u.blit(f(r, k), k * 16, r * 16)
    return u


A = {'pet_cat': ark(katt), 'pet_dog': ark(hund), 'pet_rabbit': ark(kanin), 'pet_turtle': ark(skoldpadda)}
if __name__ == '__main__':
    if '--prov' in sys.argv:
        karta(list(A.items()), 'ny-djur.png', 5, 1350)
    else:
        for k, v in A.items():
            spara(v, 'chars/%s.png' % k)
        print('djur', len(A))
