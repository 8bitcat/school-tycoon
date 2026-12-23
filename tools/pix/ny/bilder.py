# -*- coding: utf-8 -*-
"""Eventbilderna (Kunskapson pa natten, Vintersportveckan) och Game Center-medaljerna."""
import sys, os, math, random
from PIL import Image
from kit import Pix, P, mix, h, INK, spara, karta, ROOT
import saker2, djur, ikoner, extra
from saker1 import O, lov
from ui import tegel
W = P['white']; N = P['royal']; Q = P['gold']; Y = P['yellow']; R = P['red']; B = P['blue']; Z = P['sky']; D = P['oak']; T = P['wood']; S = P['steel']; ST = P['stone']; SA = P['sand']; G = P['green']; PI = P['pink']; TE = P['teal']; U = P['purple']; OR = P['orange']
SN = extra.SN


def figur(namn, rad=0, kol=0):
    im = Image.open(os.path.join(ROOT, 'assets', 'chars', namn + '.png')).convert('RGBA'); H = im.height // 3 if im.height % 24 == 0 and im.height < 90 else 24
    p = Pix(16, H); q = im.load()
    for y in range(H):
        for x in range(16):
            c = q[kol * 16 + x, rad * H + y]
            if c[3]:
                p.px(x, y, c)
    return p


def stall(p, s, x, botten, skugga=None):
    if skugga:
        p.rect(x + 2, botten - 2, s.w - 1, 2, skugga)
    p.blit(s, x, botten - s.h)


def skola(w, natt):
    """skolan rakt framifran, w bred, 80 hog, nederkanten = marken"""
    p = Pix(w + 8, 82); x0 = 4; H = 82
    y0 = 40
    tegel(p, x0, y0, w, 40)
    p.rect(x0, 77, w, 3, ST[1]); p.hl(x0, 77, w, ST[0]); p.hl(x0, 79, w, ST[3])
    p.rect(1, 33, w + 6, 8, N[2]); p.hl(1, 33, w + 6, N[0]); p.hl(1, 34, w + 6, N[1]); p.hl(1, 39, w + 6, N[3]); p.hl(1, 40, w + 6, N[4])
    for x in range(6, w + 4, 6):
        p.vl(x, 35, 4, N[3])
    p.hl(x0, 41, w, R[4]); p.hl(x0, 42, w, R[3])
    c = x0 + w // 2
    tw = 22
    tegel(p, c - tw // 2, 19, tw, 61); p.hl(c - tw // 2, 19, tw, R[4])
    for i in range(12):
        ww = 2 + i * 2 + (2 if i > 9 else 0); p.hl(c - ww // 2, 8 + i, ww, N[2]); p.hl(c - ww // 2, 8 + i, max(1, ww // 3), N[1]); p.px(c - ww // 2, 8 + i, N[0]); p.hl(c + ww // 2 - max(1, ww // 4), 8 + i, max(1, ww // 4), N[3])
    p.hl(c - 14, 19, 28, N[1]); p.hl(c - 14, 20, 28, N[4])
    p.vl(c - 1, 0, 9, W[2]); p.vl(c, 0, 9, W[4]); p.rect(c + 1, 1, 9, 6, N[2]); p.hl(c + 1, 1, 9, N[1]); p.rect(c + 4, 2, 3, 3, Y[1]); p.px(c + 9, 3, None); p.px(c + 9, 4, None)
    p.ell(c - .5, 29.5, 6.4, 6.4, Q[2]); p.ell(c - .8, 29.2, 5.6, 5.6, Q[1]); p.ell(c - .5, 29.5, 4.7, 4.7, W[0]); p.rect(c - 1, 26, 1, 4, INK); p.hl(c - 1, 29, 4, INK)
    gl = [Y[0], Y[1], Y[2]] if natt else [Z[1], B[1], B[2]]
    for yy in (45, 61):
        for i in range(3):
            for x in (x0 + 5 + i * 11, x0 + w - 14 - i * 11):
                if abs(x + 4 - c) < 14:
                    continue
                p.rect(x, yy, 9, 11, W[0]); p.vl(x + 8, yy, 11, W[2]); p.rect(x + 1, yy + 1, 7, 9, gl[1]); p.rect(x + 1, yy + 1, 7, 3, gl[0]); p.hl(x + 1, yy + 9, 7, gl[2]); p.vl(x + 4, yy + 1, 9, W[1]); p.hl(x + 1, yy + 5, 7, W[1]); p.rect(x - 1, yy + 11, 11, 1, W[1]); p.hl(x - 1, yy + 12, 11, R[4])
    p.rect(c - 8, 58, 16, 22, W[1]); p.hl(c - 7, 57, 14, W[0]); p.vl(c + 7, 59, 21, W[3]); p.rect(c - 6, 60, 12, 20, T[3]); p.rect(c - 6, 60, 5, 20, T[2]); p.vl(c - 6, 60, 20, T[1]); p.vl(c - 1, 60, 20, T[5]); p.vl(c, 60, 20, T[5])
    for x in (c - 5, c + 2):
        p.rect(x, 62, 3, 5, gl[1]); p.hl(x, 62, 3, gl[0]); p.rect(x, 70, 3, 6, T[4])
    p.px(c - 2, 69, Q[0]); p.px(c + 1, 69, Q[0]); p.rect(c - 10, 79, 20, 1, ST[1]); p.kontur()
    return p


def kupol():
    """observatoriet pa on"""
    p = Pix(32, 44)
    p.boll(15.5, 15, 14, 13, 'white', 0, 3); p.rect(0, 15, 32, 29, None); p.rect(2, 15, 28, 2, S[1]); p.hl(2, 16, 28, S[3]); p.rect(3, 17, 26, 25, W[1]); p.vl(3, 17, 25, W[0]); p.rect(24, 17, 5, 25, W[2]); p.vl(28, 17, 25, W[3]); p.rect(3, 22, 26, 3, TE[2]); p.hl(3, 22, 26, TE[0]); p.hl(3, 24, 26, TE[3]); p.rect(3, 39, 26, 3, ST[2]); p.hl(3, 39, 26, ST[1]); p.hl(3, 41, 26, ST[3])
    for i in range(13):
        p.hl(15 + i // 3, 2 + i, 5, N[4])
    for i in range(12):
        for k in range(3):
            p.px(17 + i, 12 - i + k, Q[k + 0]); p.px(18 + i, 12 - i + k, Q[k + 1])
    p.rect(6, 28, 7, 8, W[0]); p.rect(7, 29, 5, 6, Y[1]); p.hl(7, 29, 5, Y[0]); p.rect(18, 28, 8, 13, T[2]); p.vl(18, 28, 13, T[1]); p.vl(25, 28, 13, T[4]); p.px(24, 34, Q[0]); p.kontur(); return p


def brygga(p, x0, x1, y0, y1):
    p.rect(x0, y0, x1 - x0, y1 - y0, T[2])
    lod = y1 - y0 > x1 - x0
    if lod:
        for y in range(y0, y1, 4):
            p.hl(x0, y, x1 - x0, T[1]); p.hl(x0, y + 3, x1 - x0, T[4])
        p.vl(x0, y0, y1 - y0, T[0]); p.vl(x1 - 1, y0, y1 - y0, T[4])
    else:
        for x in range(x0, x1, 5):
            p.vl(x, y0, y1 - y0, T[1]); p.vl(x + 4, y0, y1 - y0, T[4])
        p.hl(x0, y0, x1 - x0, T[0])
    p.hl(x0, y1, x1 - x0, T[4]); p.hl(x0, y1 + 1, x1 - x0, D[5])
    for x in ((x0 + 2, x1 - 4) if lod else range(x0 + 4, x1, 14)):
        p.rect(x, y1 + 1, 2, 7, D[3]); p.vl(x, y1 + 1, 7, D[1])


def smatt(p, r):
    """fyrverkeri: tva ringar gnistor med svans"""
    def f(cx, cy, rad, c1, c2, n=14):
        for i in range(n):
            a = i / n * math.tau
            for k in range(3, rad):
                t = k / rad
                if t < .35 or (k % 2 and t < .75):
                    continue
                x, y = cx + math.cos(a) * k, cy + math.sin(a) * k * .95 + t * t * 2.5
                p.px(round(x), round(y), '#ffffff' if k == rad - 1 else c1[1] if t > .7 else c2[2])
            a += .5 * math.tau / n
            x, y = cx + math.cos(a) * rad * .55, cy + math.sin(a) * rad * .55; p.px(round(x), round(y), c1[1])
        for a, b in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            p.px(cx + a, cy + b, '#ffffff')
    return f


def on(bred):
    r = random.Random(11 if bred else 22)
    p = Pix(240, 135) if bred else Pix(135, 240); w, H = p.w, (82 if bred else 138)
    band = ('151a3c', '1c2450', '263066', '354080', '51509a', '7a62ac', 'b47ab4', 'f0a4ae')
    for y in range(H):
        t = (y / H) ** 1.25 * len(band); i = min(len(band) - 1, int(t)); c = h(band[i]); d = h(band[min(len(band) - 1, i + 1)])
        for x in range(w):
            p.px(x, y, d if t - i > .72 and (x + y) % 2 == 0 and i < 7 else c)
    for _ in range(70 if bred else 90):
        x, y = r.randrange(w), r.randrange(int(H * .6)); p.px(x, y, r.choice(['#ffffff', '#c8d4ff', '#8a9ad8']))
    mx, my = (208, 14) if bred else (110, 18)
    p.ell(mx, my, 7, 7, Y[0]); p.ell(mx + 3, my - 2, 6, 6, h('1c2450'))
    # havet
    hav = [h(c) for c in ('5a78c8', '3f62ba', '3452a4', '2a4190', '22357a')]
    for y in range(H, p.h):
        t = (y - H) / (p.h - H); p.hl(0, y, w, hav[min(4, int(t * 5))])
    p.hl(0, H, w, h('f0b4c0'))
    for _ in range(170 if bred else 230):
        x, y = r.randrange(w), r.randrange(H + 2, p.h); t = (y - H) / (p.h - H); p.hl(x, y, 2 + r.randrange(5), hav[max(0, min(4, int(t * 5)) - 1)])
    f = smatt(p, r)
    for a in ([(44, 30, 18, Y, OR), (196, 36, 15, PI, U), (100, 18, 12, TE, B), (160, 18, 8, Y, R), (74, 44, 8, G, G)] if bred else [(32, 44, 20, Y, OR), (104, 50, 17, PI, U), (66, 20, 13, TE, B), (14, 86, 8, G, G), (122, 84, 9, Y, R)]):
        f(*a)
    # on
    cx, cy, rx, ry = (112, 95, 102, 16) if bred else (67, 153, 66, 17)
    p.ell(cx, cy + 4, rx + 2, ry, h('2a4190')); p.ell(cx, cy + 3, rx + 1, ry, Z[1]); p.ell(cx, cy + 2, rx, ry, SA[3]); p.ell(cx, cy, rx, ry, SA[2]); p.ell(cx - 2, cy - 1, rx - 3, ry - 2, SA[1]); p.ell(cx - 4, cy - 5, rx * .86, ry * .62, G[3]); p.ell(cx - 5, cy - 6, rx * .84, ry * .58, G[2])
    for _ in range(60):
        a = r.random() * math.tau; k = r.random() ** .5; x, y = cx + math.cos(a) * rx * .8 * k, cy - 6 + math.sin(a) * ry * .5 * k; p.hl(int(x), int(y), 2, G[1] if r.random() < .5 else G[3])
    for _ in range(26):
        a = r.random() * math.pi; p.px(int(cx + math.cos(a) * rx * .9), int(cy + math.sin(a) * ry * .8), SA[3])
    SK = h('2f6a3c')
    pl = O['palm']
    if bred:
        stall(p, kupol(), 150, 92, SK); stall(p, skola(94, True), 50, 94, SK); stall(p, pl, 10, 100, SA[3]); stall(p, pl, 176, 102, SA[3]); stall(p, O['rock'], 40, 105, SA[3]); stall(p, O['shell_bed'], 134, 106, SA[3]); stall(p, O['bush'], 30, 96, SK)
        brygga(p, 196, 240, 99, 107)
        for n, x in (('student_03', 197), ('student_09', 211), ('student_06', 225)):
            stall(p, figur(n), x, 105, T[3])
        k = Pix(16, 16); a = djur.katt(0, 3); stall(p, a, 158, 107, SA[3])
    else:
        stall(p, kupol(), 98, 148, SK); stall(p, skola(76, True), 18, 152, SK); stall(p, pl, -5, 158, SA[3]); stall(p, O['rock'], 110, 163, SA[3]); stall(p, O['shell_bed'], 30, 166, SA[3])
        brygga(p, 53, 83, 161, 208)
        for n, x, y in (('student_03', 53, 182), ('student_09', 68, 188), ('student_06', 55, 204)):
            stall(p, figur(n), x, y, T[3])
        stall(p, djur.katt(0, 3), 68, 206, T[3])
    for _ in range(46):
        x, y = r.randrange(w), r.randrange(int(H * .3), H); c = r.choice([Y[1], PI[1], TE[1], '#ffffff', R[1]]); p.px(x, y, c)
    for x, c in (((44, Y[1]), (196, PI[1]), (100, TE[1])) if bred else ((32, Y[1]), (104, PI[1]))):
        for k in range(4):
            p.hl(x - 4 + r.randrange(6), (116 if bred else 214) + k * 5, 3 + r.randrange(4), c)
    return p


def mossa(f, col):
    """stickad mossa ovanpa huvudet"""
    top = min(y for (x, y) in f.p); xs = [x for (x, y) in f.p if y < top + 8]; l, r = min(xs), max(xs) + 1; m = (l + r) // 2; c = P[col]
    e = Pix(16, f.h + 4)
    for (x, y), v in f.p.items():
        e.p[(x, y + 4)] = v
    t = top + 4
    e.rect(l, t, r - l, 5, None); q = Pix(16, f.h + 4)
    q.rect(l + 1, t, r - l - 2, 3, c[2]); q.hl(l + 2, t - 1, r - l - 4, c[1]); q.hl(l + 1, t, 4, c[1]); q.vl(r - 2, t, 3, c[3])
    for x in range(l + 3, r - 2, 3):
        q.vl(x, t, 3, c[3])
    q.rect(l, t + 3, r - l, 2, W[0]); q.hl(l + 1, t + 4, r - l - 1, W[2]); q.rect(m - 1, t - 3, 3, 2, W[0]); q.px(m + 1, t - 2, W[2]); q.kontur(); e.blit(q, 0, 0); return e


def skridsko(f):
    b = max(y for (x, y) in f.p); f2 = Pix(16, f.h + 1); f2.p = dict(f.p); f2.hl(3, b + 1, 5, S[1]); f2.hl(9, b + 1, 4, S[1]); return f2


def snogubbe():
    p = Pix(28, 42)
    p.boll(14, 32, 9, 8, SN, 0, 4); p.boll(14, 20, 6.6, 6, SN, 0, 4); p.boll(14, 11.5, 5, 4.6, SN, 0, 3); p.rect(9, 5, 11, 2, INK); p.rect(11, 0, 7, 5, h('4a3a50')); p.hl(11, 4, 7, R[2]); p.vl(11, 0, 4, h('6c5c74'))
    p.px(12, 10, INK); p.px(16, 10, INK); p.hl(14, 12, 4, OR[2]); p.px(17, 12, OR[3]); p.px(12, 14, INK); p.hl(13, 14, 2, INK); p.rect(9, 15, 11, 2, R[2]); p.hl(9, 15, 11, R[1]); p.rect(17, 17, 2, 5, R[3]); p.px(14, 20, INK); p.px(14, 23, INK); p.line(8, 19, 2, 14, D[2]); p.line(20, 19, 26, 14, D[2]); p.px(3, 12, D[2]); p.px(25, 12, D[2]); p.kontur(); return p


def tall(hh):
    p = Pix(24, hh + 2); g = P['forest']; p.rect(10, hh - 5, 4, 6, D[3]); p.vl(10, hh - 5, 6, D[1])
    n = hh - 5
    for y in range(1, n):
        k = (y % 7) / 7; w = 2 + (y / n) * 15 * (.62 + .38 * k); x0 = round(12 - w / 2)
        for x in range(x0, round(12 + w / 2)):
            t = (x - x0) / w; p.px(x, y, g[1 if t < .25 else 2 if t < .6 else 3 if t < .85 else 4])
        if y % 7 == 6 or y == n - 1:
            p.hl(x0, y, max(2, int(w * .5)), SN[0]); p.hl(x0 + int(w * .5), y, max(1, int(w * .2)), SN[3])
    p.kontur(); return p


def vinter(bred):
    r = random.Random(5 if bred else 6)
    p = Pix(240, 135) if bred else Pix(135, 240); w, H = p.w, (80 if bred else 122)
    band = ('5aa8e8', '74baf0', '94cef6', 'b8e2fa', 'dcf2fc')
    for y in range(H):
        t = y / H * 5; i = min(4, int(t))
        for x in range(w):
            p.px(x, y, h(band[min(4, i + 1)]) if t - i > .75 and (x + y) % 2 == 0 else h(band[i]))
    sx, sy = (206, 20) if bred else (106, 26)
    p.ell(sx, sy, 12, 12, h('a8dcf6')); p.ell(sx, sy, 9, 9, Y[0]); p.ell(sx, sy, 7, 7, '#fffdf0')
    for x in range(w):
        a = int(8 + 5 * math.sin(x * .045) + 3 * math.sin(x * .11)); p.vl(x, H - a, a, SN[3]); b = int(4 + 3 * math.sin(x * .07 + 2)); p.vl(x, H - b, b, SN[2])
    p.rect(0, H, w, p.h - H, SN[1])
    for _ in range(90 if bred else 130):
        x, y = r.randrange(w), r.randrange(H + 3, p.h); p.hl(x, y, 3 + r.randrange(6), SN[2] if r.random() < .7 else SN[3])
    for x, hh in (((2, 34), (22, 26), (214, 32), (196, 25), (178, 20)) if bred else ((-4, 32), (112, 30), (100, 22))):
        stall(p, tall(hh), x, H + 8 + (hh % 3), SN[4])
    sk = skola(94 if bred else 84, False); X, B0 = (69, 90) if bred else (21, 130)
    # sno pa taken
    c = sk.w // 2
    for a, b, y in ((1, c - 12, 32), (c + 12, sk.w - 1, 32)):
        for x in range(a, b):
            n = 3 + (x * 7 % 5 > 2); sk.vl(x, y - 1, n, SN[0]); sk.px(x, y - 1 + n, SN[3])
    for i in range(3, 12):
        ww = 2 + i * 2; sk.hl(c - ww // 2, 8 + i, max(2, ww // 2), SN[0]); sk.px(c - ww // 2 + max(2, ww // 2), 8 + i, SN[3])
    stall(p, sk, X, B0, SN[4])
    # banan
    x0, y0, x1, y1 = (68, 97, 228, 128) if bred else (30, 150, 130, 224)
    p.rect(x0 - 2, y0 + 1, x1 - x0 + 7, y1 - y0 + 5, SN[4]); p.rect(x0 - 4, y0 - 4, x1 - x0 + 8, y1 - y0 + 8, SN[0]); p.rect(x0 - 3, y1 + 2, x1 - x0 + 7, 2, SN[3]); p.rect(x0, y0, x1 - x0, y1 - y0, h('aedcf2')); p.hl(x0, y0, x1 - x0, h('7fb9dc')); p.vl(x0, y0, y1 - y0, h('7fb9dc')); p.rect(x0 + 2, y0 + 2, x1 - x0 - 6, 1, h('dcf3fb'))
    for _ in range(12 if bred else 22):
        x, y = r.randrange(x0 + 4, x1 - 24), r.randrange(y0 + 4, y1 - 4); L = 5 + r.randrange(14)
        for i in range(L):
            p.px(x + i, y - (i // 5), h('f0fcff'))
    barn = (('student_06', 80, 121, 'blue'), ('student_09', 108, 116, 'red'), ('student_03', 138, 124, 'green'), ('student_11', 168, 115, 'yellow'), ('student_02', 200, 122, 'purple')) if bred else (('student_06', 40, 178, 'blue'), ('student_09', 88, 172, 'red'), ('student_03', 60, 200, 'green'), ('student_11', 104, 196, 'yellow'), ('student_02', 78, 220, 'purple'))
    for n, x, y, col in barn:
        stall(p, skridsko(mossa(figur(n, 0, 1 if x % 3 else 2), col)), x, y, h('8cc4e2'))
    stall(p, snogubbe(), 34 if bred else 1, 116 if bred else 188, SN[3])
    if bred:
        stall(p, mossa(figur('student_05'), 'teal'), 8, 130, SN[3])
    for a in (((26, 108), (56, 100), (128, 100)) if bred else ((26, 206), (54, 188))):
        p.ell(a[0], a[1], 1.6, 1.6, SN[0]); p.px(a[0] + 1, a[1] + 1, SN[4])
    for _ in range(170 if bred else 220):
        x, y = r.randrange(w), r.randrange(p.h); p.px(x, y, '#ffffff'); p.px(x + 1, y, '#ffffff') if r.random() < .3 else None
    return p


# ================================================================ medaljerna 64x64
MET = {'b': 'wood', 'g': 'gold', 's': 'steel'}
GR = {'betyg': 'grade_A', 'elever': 'student', 'botade': 'heart', 'forskning': 'flask', 'stjarnor': 'star', 'kassa': 'coin', 'lek': 'smile', 'samlingar': 'album', 'husdjur': 'paw', 'dagar': 'calendar', 'on': 'island', 'toppskola': 'trophy'}


def medalj(ikon, m):
    p = Pix(64, 64); b = P['board']; r = P[MET[m]]
    p.rect(0, 0, 64, 64, b[3]); n = 7
    for y in range(64):
        for x in range(64):
            d = math.hypot(x - 31.5, y - 36.5)
            if d < 33 and (x + y) % 2 == 0 and d > 27 or d <= 27:
                p.px(x, y, mix(b[3], b[2], .6))
    for x, y in ((6, 8), (57, 9), (5, 54), (58, 53), (9, 32), (55, 30)):
        p.px(x, y, b[0]); p.px(x - 1, y, b[1]); p.px(x + 1, y, b[1]); p.px(x, y - 1, b[1]); p.px(x, y + 1, b[1])
    q = Pix(64, 64)
    for y in range(0, 18):                                     # banden
        for s in (-1, 1):
            x = 31.5 + s * (15 - y * .72)
            for k in range(-5, 5):
                xx = round(x + k); c = Y if -2 <= k < 2 else N; q.px(xx, y, c[2 if s < 0 else 3] if c is N else c[1 if s < 0 else 2])
    q.kontur(); p.blit(q, 0, 0)
    q = Pix(64, 64)
    for y in range(64):
        for x in range(64):
            dx, dy = x - 31.5, y - 36.5; d = math.hypot(dx, dy); a = math.atan2(dy, dx); kant = 23.6 + (1.3 if math.sin(a * 20) > 0 else 0)
            if d <= kant:
                l = (-dx * .6 - dy * .8) / max(d, 1)
                if d > 18.6:
                    t = 1 if l > .55 else 2 if l > -.25 else 3
                    if d > 22.2:
                        t += 1
                    elif d < 19.8:
                        t = 4 if l > .2 else 1 if l < -.5 else 3
                    q.px(x, y, r[min(4, t)])
                else:
                    q.px(x, y, N[1] if d < 17.6 and dy < -10 else N[2] if dy < 5 else N[3])
    q.rect(28, 10, 8, 4, r[2]); q.hl(28, 10, 8, r[0]); q.hl(28, 13, 8, r[4]); q.kontur(); p.blit(q, 0, 0)
    ic = ikoner.I[ikon]
    for (x, y), c in ic.p.items():                             # ikonen x2 med liten skugga
        p.rect(16 + x * 2 + 1, 21 + y * 2 + 1, 2, 2, N[4])
    for (x, y), c in ic.p.items():
        p.rect(16 + x * 2, 21 + y * 2, 2, 2, c)
    if m == 'g':
        for x, y in ((12, 24), (52, 47), (47, 19)):
            for a, bb in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)):
                p.px(x + a, y + bb, '#ffffff' if abs(a) + abs(bb) < 2 else Y[0])
    return p


M = {}
for g_, i_ in GR.items():
    for m_ in 'bg':
        M['%s_%s' % (g_, m_)] = medalj(i_, m_)
M['idrott_dag'] = medalj('medal', 'b'); M['idrott_guld'] = medalj('medal', 'g'); M['idrott_sim'] = medalj('room_pool', 'b'); M['olympia_3'] = medalj('trophy', 'g')

if __name__ == '__main__':
    EV = {('kunskapson', 'kort'): on(True), ('kunskapson', 'sida'): on(False), ('vinter', 'kort'): vinter(True), ('vinter', 'sida'): vinter(False)}
    if '--prov' in sys.argv:
        karta([(str(k), v) for k, v in EV.items()] + [(k, M[k]) for k in ('betyg_b', 'betyg_g', 'lek_g', 'on_b', 'idrott_guld', 'idrott_sim', 'olympia_3')], 'ny-bilder.png', 3, 1480)
    else:
        for (m, n), p in EV.items():
            im = p.img().convert('RGB'); assert im.size in ((240, 135), (135, 240)) and p.img().getextrema()[3] == (255, 255), (m, n)
            f = os.path.join(ROOT, 'assets', 'event', ('vinter_' if m == 'vinter' else '') + n + '.png'); im.resize((im.width * 2, im.height * 2), 0).convert(Image.open(f).mode).save(f, optimize=True)
            im.resize((im.width * 8, im.height * 8), 0).save(os.path.join(ROOT, 'app', 'store', 'event', m, n + '.jpg'), 'JPEG', quality=92)
        for k, p in M.items():
            f = os.path.join(ROOT, 'app', 'gc', k + '.png'); assert os.path.exists(f), k
            p.img().convert('RGB').resize((512, 512), 0).save(f, optimize=True)
        print('event', len(EV), 'medaljer', len(M))
