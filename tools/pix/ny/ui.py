# -*- coding: utf-8 -*-
"""Menyer (9-slice), knappar som pennor, loggan och appikonen. Matten ar desamma som forut (js/ui.js raknar med dem)."""
import sys, os, math
from PIL import Image
from kit import Pix, P, mix, h, INK, ramp, spara, karta, ROOT
from ikoner import em
W = P['white']; T = P['wood']; D = P['oak']; R = P['red']; B = P['blue']; G = P['green']; Y = P['yellow']; Q = P['gold']; S = P['steel']; N = P['royal']; Z = P['sky']; PI = P['pink']; BO = P['board']; OR = P['orange']
KANT = h('4a2c34')      # varm mork kant, aldrig svart
U = {}


def horn(p):
    for x, y in ((0, 0), (p.w - 1, 0), (0, p.h - 1), (p.w - 1, p.h - 1)):
        p.px(x, y, None)


def ramruta(w, hh, c=KANT):
    p = Pix(w, hh); p.rect(0, 0, w, hh, c); horn(p); return p


def papper():
    p = ramruta(24, 24); p.rect(1, 1, 22, 22, W[0]); p.vl(22, 1, 21, W[2]); p.hl(1, 21, 21, W[2]); p.hl(1, 22, 22, W[3]); p.px(22, 21, W[3]); p.hl(1, 7, 21, Z[1]); p.hl(1, 16, 21, Z[1]); p.vl(6, 1, 21, PI[1]); p.hl(1, 1, 21, '#ffffff')
    for y in (3, 18):
        p.rect(2, y, 3, 3, W[3]); p.rect(2, y, 2, 2, W[4]); p.px(3, y + 1, KANT); p.px(2, y + 1, KANT); p.px(3, y, KANT); p.px(4, y + 2, W[1])
    return p


def linjer():
    p = Pix(8, 8); p.rect(0, 0, 8, 8, W[0]); p.hl(0, 7, 8, Z[1]); return p


def tavla():
    p = ramruta(24, 24); p.rect(1, 1, 22, 22, T[2]); p.hl(1, 1, 22, T[0]); p.vl(1, 1, 22, T[1]); p.hl(1, 22, 22, T[4]); p.vl(22, 2, 21, T[3]); p.hl(2, 2, 20, T[1]); p.rect(3, 3, 18, 18, T[5]); p.rect(4, 4, 16, 16, BO[3]); p.hl(4, 4, 16, BO[4]); p.vl(4, 4, 16, BO[4])
    for x, y in ((6, 6), (7, 6), (6, 7), (17, 6), (18, 7), (6, 17), (7, 18), (17, 18), (18, 17)):
        p.px(x, y, BO[2])
    p.hl(4, 20, 16, T[1]); p.hl(16, 20, 3, W[0]); p.px(18, 20, W[2]); p.hl(3, 21, 18, T[3])
    return p


def lapp():
    p = ramruta(24, 24); p.rect(1, 1, 22, 22, Y[1]); p.rect(1, 1, 22, 3, Y[0]); p.vl(22, 2, 21, Y[3]); p.vl(21, 4, 18, Y[2]); p.hl(1, 22, 22, Y[3]); p.hl(1, 21, 20, Y[2])
    for y in range(16, 24):
        for x in range(16, 24):
            s = x - 16 + y - 16
            if s >= 11:
                p.px(x, y, None)
            elif s == 10:
                p.px(x, y, KANT)
            elif s in (8, 9):
                p.px(x, y, Y[0])
            elif s == 7:
                p.px(x, y, Y[3])
    return p


SP = {'yellow': (Y, h('5a3a38')), 'green': (G, G[3]), 'red': (R, R[3]), 'blue': (B, B[4])}


def knapp(f, ner):
    r, spets = SP[f]
    if f == 'blue':
        r = (Z[0], B[1], B[2], N[2], N[3], N[4])
    p = Pix(24, 16); oy = 2 if ner else 0; lap = 1 if ner else 3
    mitt = {1: 0, 2: 1, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2, 9: 3, 10: 3}
    if f == 'yellow':
        mitt = {1: 0, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 2, 9: 2, 10: 3}

    def kol(x, y0, y1, fr, lp):
        for y in range(y0, y1 + 1):
            p.px(x, y + oy, fr(y))
        for y in range(y1 + 1, y1 + lap + 1):
            p.px(x, y + oy, lp)
    sudd = lambda y: PI[(0 if y == 1 else 1 if y < 6 else 2 if y < 9 else 3)]       # noqa: E731
    kol(1, 2, 9, sudd, PI[4]); kol(2, 1, 10, sudd, PI[4]); kol(3, 1, 10, sudd, PI[4])
    for x in (4, 5, 6):
        kol(x, 1, 10, lambda y, x=x: S[min(4, (0 if y == 1 else 1 if y < 6 else 2 if y < 9 else 3) + (1 if x == 5 else 0))], S[5])
    for x in range(7, 17):
        kol(x, 1, 10, lambda y: r[mitt[y]], r[4])
    tra = lambda y: T[0 if y < 3 else 1 if y < 7 else 2 if y < 9 else 3]              # noqa: E731
    for x, a, b in ((17, 1, 10), (18, 1, 10), (19, 2, 9), (20, 3, 8)):
        kol(x, a, b, tra, T[4])
    kol(21, 4, 7, lambda y: spets, KANT); kol(22, 5, 6, lambda y: spets, KANT)
    e = Pix(24, 16); e.p = dict(p.p)
    for (x, y) in list(p.p):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in p.p:
                e.px(x + dx, y + dy, KANT)
    return e


def flik(pa):
    p = Pix(24, 16)
    if pa:
        p.rect(1, 1, 22, 15, W[0]); p.hl(3, 1, 18, Q[1]); p.hl(2, 2, 20, OR[2]); p.hl(1, 3, 22, OR[3]); p.px(1, 1, None); p.px(2, 1, None); p.px(21, 1, None); p.px(22, 1, None); p.px(1, 2, None); p.px(22, 2, None); p.vl(22, 4, 12, W[2])
    else:
        p.rect(1, 6, 22, 9, T[1]); p.hl(4, 3, 16, T[0]); p.hl(3, 4, 18, T[1]); p.hl(2, 5, 20, T[1]); p.vl(22, 6, 9, T[2]); p.hl(1, 13, 22, T[2]); p.hl(1, 14, 22, T[3])
    e = Pix(24, 16); e.p = dict(p.p)
    for (x, y) in list(p.p):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in p.p:
                e.px(x + dx, y + dy, KANT)
    return e


def bubbla(typ):
    if typ == 'tail':
        p = Pix(6, 4); p.art(0, 0, ['wwwwww', 'owwwwo', '.owWo.', '..oo..'], {'w': W[0], 'W': W[2], 'o': KANT}); return p
    p = Pix(16, 16 if typ == 'hel' else 12)
    p.rect(0, 0, 16, 12, KANT); p.rect(1, 1, 14, 10, W[0]); p.hl(1, 10, 14, W[2]); p.vl(14, 2, 8, W[1])
    for a in ((0, 0), (1, 0), (0, 1), (14, 0), (15, 0), (15, 1), (0, 10), (0, 11), (1, 11), (15, 10), (14, 11), (15, 11)):
        p.px(*a, None)
    for a in ((1, 1), (14, 1), (1, 10), (14, 10)):
        p.px(*a, KANT)
    if typ == 'hel':
        p.art(5, 11, ['wwwwww', 'owwwwo', '.owWo.', '..oo..'], {'w': W[0], 'W': W[2], 'o': KANT}); p.hl(6, 10, 4, W[0])
    return p


def bar(typ):
    p = Pix(16, 6)
    if typ == 'bg':
        p.rect(0, 0, 16, 6, KANT); p.rect(1, 1, 14, 4, '#8a7078'); p.hl(1, 1, 14, '#6a5059')
    else:
        p.rect(1, 1, 14, 4, G[2]); p.hl(1, 1, 14, G[0]); p.hl(1, 2, 14, G[1]); p.hl(1, 4, 14, G[3])
    return p


def markor():
    p = Pix(16, 16)
    for cx, cy, sx, sy in ((1, 1, 1, 1), (14, 1, -1, 1), (1, 14, 1, -1), (14, 14, -1, -1)):
        for i in range(5):
            p.px(cx + sx * i, cy, Y[1] if sy > 0 else Y[2]); p.px(cx, cy + sy * i, Y[1] if sx > 0 else Y[2])
        p.px(cx, cy, '#ffffff')
    p.kontur(); return p


# ================================================================ loggan
def glyfer():
    """bokstavsformerna (samma matt som forut, 20x17) fran det gamla skriptet"""
    d = os.path.join(ROOT, 'tools', 'pix', 'b'); sys.path.insert(0, d)
    src = open(os.path.join(d, 'ui.py'), encoding='utf-8').read()
    a = src.index('GW, GH, TV, TH'); b = src.index('APPLE = [')
    ns = {}; exec(src[a:b], ns); return ns['glyph']


def aplet(p, x, y):
    p.boll(x + 6, y + 9.6, 6, 7, 'red', 1, 4); p.boll(x + 13, y + 9.6, 6, 7, 'red', 2, 4); p.rect(x + 7, y + 4, 6, 12, R[2]); p.vl(x + 12, y + 5, 10, R[2]); p.hl(x + 7, y + 4, 6, R[3]); p.hl(x + 8, y + 3, 4, R[4]) if False else None
    p.rect(x + 3, y + 5, 3, 2, R[0]); p.rect(x + 2, y + 6, 2, 3, R[0]); p.px(x + 4, y + 5, '#ffffff'); p.px(x + 3, y + 6, '#ffffff'); p.px(x + 3, y + 7, '#ffffff')
    p.vl(x + 10, y + 1, 4, D[3]); p.px(x + 9, y + 0, D[2]); p.px(x + 10, y + 0, D[2]); p.rect(x + 12, y, 4, 2, G[2]); p.hl(x + 13, y, 3, G[0]); p.px(x + 11, y + 2, G[3]); p.hl(x + 12, y + 2, 2, G[3])
    p.rect(x + 6, y + 8, 2, 3, INK); p.rect(x + 12, y + 8, 2, 3, INK); p.px(x + 6, y + 8, '#ffffff'); p.px(x + 12, y + 8, '#ffffff'); p.px(x + 7, y + 12, INK); p.hl(x + 8, y + 13, 4, INK); p.px(x + 12, y + 12, INK); p.px(x + 5, y + 12, R[1]); p.px(x + 14, y + 12, R[1])


def logga():
    gl = glyfer(); yta = Pix(160, 48)
    x0 = (160 - (6 * 20 + 15)) // 2
    guld = ['#fff6c0', Y[0], Y[1], Y[1], Y[1], Y[1], Y[1], Y[2], Y[2], Y[2], Q[1], Q[1], Q[2], Q[2], Q[2], Q[3], Q[3]]
    vit = ['#ffffff'] * 7 + [W[1], W[1], Z[0], Z[0], Z[1], Z[1], Z[2], Z[2], B[2], B[2]]
    for ord_, y0, sk, mk in (('SCH@OL', 4, guld, Q[4]), ('TYCOON', 27, vit, B[3])):
        for i, ch in enumerate(ord_):
            gx = x0 + i * 23; oy = y0 + (1 if i % 2 == 0 else 0)
            if ch == '@':
                aplet(yta, gx, oy - 2); continue
            m = gl(ch); f = lambda x, y: 0 <= x < 20 and 0 <= y < 17 and m[y][x]        # noqa: E731
            for y in range(17):
                for x in range(20):
                    if not m[y][x]:
                        continue
                    c = h(sk[y]) if isinstance(sk[y], str) else sk[y]
                    if not f(x, y - 1) or (not f(x - 1, y) and y < 12):
                        c = mix(c, h('ffffff'), .7)
                    elif not f(x, y + 1):
                        c = mk
                    elif not f(x + 1, y):
                        c = mix(c, mk, .5)
                    yta.px(gx + x, oy + y, c)
    p = Pix(160, 48)
    mork = h('4a2636'); djup = h('7a3a44')
    for (x, y) in list(yta.p):
        for dx in (-1, 0, 1):
            for dy in range(-1, 4):
                p.px(x + dx, y + dy, mork)
    for (x, y) in list(yta.p):
        for dy in (1, 2):
            p.px(x, y + dy, djup)
    for q, c in yta.p.items():
        p.p[q] = c

    def st(cx, cy, stor, c):
        s = Pix(160, 48); s.px(cx, cy, '#ffffff')
        for d in ((1, 2) if stor else (1,)):
            for a, b in ((d, 0), (-d, 0), (0, d), (0, -d)):
                s.px(cx + a, cy + b, c)
        s.kontur(); p.blit(s, 0, 0)
    st(5, 9, True, Y[1]); st(8, 36, False, W[1]); st(3, 24, False, PI[1]); st(154, 37, True, Y[1]); st(151, 8, False, W[1]); st(156, 21, False, Z[1])
    return p


# ================================================================ appikonen
def tegel(p, x, y, w, hh, r='red', sol=True):
    r = ramp(r)
    p.rect(x, y, w, hh, r[2])
    for j in range(hh):
        if j % 4 == 3:
            p.hl(x, y + j, w, r[3])
        else:
            for i in range(((j // 4) % 2) * 4 + 1, w, 8):
                p.px(x + i, y + j, r[3])
            if j % 4 == 0:
                for i in range(((j // 4) % 2) * 4 + 2, w, 8):
                    p.hl(x + i, y + j, min(4, w - i), r[1])
    if sol:
        p.vl(x, y, hh, r[1]); p.vl(x + w - 1, y, hh, r[4]); p.vl(x + w - 2, y, hh, r[3])


def ikon64():
    p = Pix(64, 64)
    cx, cy = 31.5, 40
    a1, a2 = h('6cb8ee'), h('8accf4')
    for y in range(64):
        for x in range(64):
            k = int(math.floor((math.atan2(y - cy, x - cx) + math.pi) / (math.pi / 8)))
            c = a1 if k % 2 == 0 else a2
            p.px(x, y, mix(c, h('d4f0fa'), max(0, (y - 22) // 6) * .11) if y > 22 else c)
    for mx, my in ((3, 8), (46, 5)):
        p.rect(mx + 2, my + 1, 9, 3, W[0]); p.rect(mx, my + 2, 14, 2, W[0]); p.rect(mx + 4, my - 1, 5, 2, '#ffffff'); p.hl(mx + 1, my + 4, 12, Z[0]); p.hl(mx + 9, my, 2, W[0])
    # flyglarna
    sk = Pix(64, 64)
    tegel(sk, 4, 33, 56, 20)
    sk.rect(2, 27, 60, 7, N[2]); sk.hl(2, 27, 60, N[0]); sk.hl(2, 28, 60, N[1]); sk.hl(2, 32, 60, N[3]); sk.hl(2, 33, 60, N[4])
    for x in range(6, 62, 6):
        sk.vl(x, 29, 3, N[3])
    sk.hl(4, 34, 56, R[4]); sk.rect(4, 51, 56, 3, P['stone'][1]); sk.hl(4, 53, 56, P['stone'][3]); sk.hl(4, 51, 56, P['stone'][0])
    for x in (7, 46):
        sk.rect(x, 37, 11, 11, W[0]); sk.hl(x, 47, 11, W[3]); sk.vl(x + 10, 37, 11, W[2]); sk.rect(x + 1, 38, 9, 8, B[2]); sk.rect(x + 1, 38, 9, 3, B[1]); sk.vl(x + 5, 38, 8, W[0]); sk.hl(x + 1, 42, 9, W[0]); sk.px(x + 2, 40, '#ffffff'); sk.px(x + 3, 39, '#ffffff'); sk.px(x + 7, 40, '#ffffff'); sk.px(x + 8, 39, '#ffffff'); sk.hl(x - 1, 48, 13, W[1]); sk.hl(x - 1, 49, 13, R[4])
    sk.kontur(); p.blit(sk, 0, 0)
    # tornet
    t = Pix(64, 64)
    tegel(t, 21, 13, 22, 41)
    t.rect(21, 51, 22, 3, P['stone'][1]); t.hl(21, 53, 22, P['stone'][3]); t.hl(21, 13, 22, R[4]); t.hl(21, 14, 22, R[3])
    for i in range(12):
        w = 2 + i * 2 + (2 if i > 9 else 0); x = 32 - w // 2; y = 1 + i
        t.hl(x, y, w, N[2]); t.hl(x, y, max(1, w // 3), N[1]); t.px(x, y, N[0]); t.hl(x + w - max(1, w // 4), y, max(1, w // 4), N[3])
    t.hl(18, 12, 28, N[1]); t.hl(18, 13, 28, N[4])
    t.ell(31.5, 23.5, 7.4, 7.4, Q[2]); t.ell(31, 23, 6.8, 6.8, Q[1]); t.ell(31.5, 23.5, 5.7, 5.7, W[0]); t.ell(32, 24.2, 5, 4.8, W[0]); t.vl(31, 20, 4, INK); t.vl(32, 20, 4, INK); t.hl(31, 24, 5, INK); t.px(31, 24, R[2]); t.px(32, 24, R[2])
    for a in ((31, 18, 2, 1), (31, 29, 2, 1), (26, 23, 1, 2), (37, 23, 1, 2)):
        t.rect(*a, W[4])
    t.rect(25, 36, 14, 18, W[1]); t.rect(26, 35, 12, 1, W[0]); t.rect(27, 34, 10, 1, W[0]); t.vl(38, 37, 17, W[3]); t.rect(27, 37, 10, 17, T[3]); t.hl(28, 36, 8, T[3]); t.rect(27, 38, 5, 16, T[2]); t.vl(27, 38, 16, T[1]); t.vl(31, 37, 17, T[5]); t.vl(32, 37, 17, T[5]); t.vl(33, 38, 16, T[2])
    for x in (28, 34):
        t.rect(x, 39, 2, 4, Z[2]); t.px(x, 39, '#ffffff'); t.rect(x, 46, 2, 5, T[4])
    t.px(30, 45, Q[0]); t.px(33, 45, Q[0]); t.px(30, 46, Q[3]); t.px(33, 46, Q[3]); t.kontur(); p.blit(t, 0, 0)
    # flaggan bakom toppen syns inte pa 64; marken
    p.rect(0, 54, 64, 10, G[2]); p.hl(0, 54, 64, G[0]); p.hl(0, 55, 64, G[1]); p.rect(0, 61, 64, 3, G[3])
    for x in range(1, 64, 5):
        p.px(x, 57 + x % 3, G[3]); p.px(x + 2, 58 + (x // 5) % 3, G[1])
    st = P['stone']
    for i in range(10):
        w = 7 + i; p.hl(32 - w, 54 + i, 2 * w, st[1 if i % 3 else 2]); p.px(32 - w, 54 + i, st[3]); p.px(31 + w, 54 + i, st[3])
    p.hl(26, 54, 12, st[3])
    b = Pix(64, 64); import saker1
    for x in (0, 5, 12):
        saker1.lov(b, 2 + x, 53 - (x == 5), 4.6, 4, 'green', 3 + x)
    b.px(3, 51, R[1]); b.px(8, 53, R[1]); b.px(13, 52, R[1]); b.kontur(); p.blit(b, 0, 0)
    # betyget: rott marke med ett A
    m = Pix(64, 64); cx, cy = 48.5, 48.5
    m.ell(cx, cy, 14.3, 14.3, h('4a2636')); m.ell(cx, cy, 13.3, 13.3, W[2]); m.ell(cx - .5, cy - .5, 12.8, 12.8, '#ffffff'); m.ell(cx, cy, 11, 11, R[3]); m.ell(cx - .4, cy - .6, 10.5, 10.4, R[2]); m.ell(cx - 1.6, cy - 2.6, 8.4, 7.4, mix(R[2], R[1], .5))
    A = ['....####....', '....####....', '...######...', '...##..##...'.replace('...##..##...', '...##..##...'), '..###..###..', '..##....##..', '..##....##..', '.##########.', '.##########.', '###......###', '##........##', '##........##', '##........##']
    for dx, dy, c in ((1, 2, R[4]), (0, 2, R[4]), (1, 1, R[4]), (0, 1, Q[3])):
        m.art(43 + dx, 42 + dy, A, {'#': c})
    for j, r in enumerate(A):
        m.art(43, 42 + j, [r], {'#': '#fff6c0' if j == 0 else Y[1] if j < 6 else Y[2] if j < 9 else Q[1]})
    p.blit(m, 0, 0)
    return p


U = {'panel_paper': papper(), 'paper_lines': linjer(), 'panel_chalk': tavla(), 'panel_note': lapp(), 'tab': flik(False), 'tab_on': flik(True), 'bubble': bubbla('hel'), 'bubble_body': bubbla('kropp'), 'bubble_tail': bubbla('tail'),
     'bar_bg': bar('bg'), 'bar_fill': bar('fill'), 'cursor_tile': markor(), 'logo': logga()}
for f_ in SP:
    U['btn_' + f_] = knapp(f_, False); U['btn_%s_down' % f_] = knapp(f_, True)

if __name__ == '__main__':
    ik = ikon64()
    if '--prov' in sys.argv:
        karta(list(U.items()) + [('ikon', ik)], 'ny-ui.png', 5, 1400)
    else:
        for k, v in U.items():
            spara(v, 'ui/%s.png' % k)
        im = ik.img(); assert im.getextrema()[3] == (255, 255)
        old = Image.open(os.path.join(ROOT, 'assets/ui/appicon_64.png')); spara(im.convert(old.mode), 'ui/appicon_64.png'); spara(im.convert('RGB').resize((1024, 1024), 0), 'ui/appicon.png')
        print('ui', len(U) + 2)
