# -*- coding: utf-8 -*-
"""Palett och pixelduk for grafiker D (Kunskapson, utbyggnaden 1.1) - School Tycoon.
Samma grundpalett som A, B och C (docs/GRAFIK-SPEC.md), kopierad fran tools/pix/c/pal.py.
Farger ar hexstrangar, None = genomskinligt."""
import os
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
ASSETS = os.path.join(ROOT, 'assets')
PREV = os.path.join(ASSETS, '_preview')
APP = os.path.join(ROOT, 'app')

OUT, OUT2 = '#2b1d2e', '#3d2a3f'
SK1, SK2, SK3, SK4, SK5 = '#f6c9a3', '#e0a47c', '#b8774f', '#8a5236', '#5c3524'
W1, W2, W3, W4, W5 = '#fbf7ef', '#e6e0d4', '#c4bdb0', '#948c80', '#615a52'
T1, T2, T3, T4 = '#d9a066', '#b87a45', '#8f5a32', '#6b3f22'
Y1, Y2 = '#ffd95c', '#f2b33d'
O1, R1, R2, R3 = '#ee7b3a', '#d9493d', '#a8323a', '#7a2430'
PK, PU1, PU2, PU3 = '#f29bb5', '#c77ab8', '#8d5ba8', '#5e3d78'
B1, B2, B3, B4 = '#a6d8f0', '#5fa8e0', '#3b6fc2', '#2c4a8a'
G1, G2, G3, G4 = '#b8e07a', '#6cc05a', '#3e8f4a', '#2a6142'
TQ1, TQ2, TQ3 = '#7fd8c8', '#3aa89a', '#2f8478'
CH1, CH2 = '#2f4a3a', '#24382d'
# enstaka tillagda toner (samma som A och C)
FL1 = '#ecc893'                                   # ljust tra
YH = '#ffe98a'                                    # ljus gul hogdager
CREAM = '#f3e6c4'
CONC = '#aaa397'
SAND1, SAND2, SAND3, SAND4 = '#fbe9a8', '#f0d68e', '#d9b56c', '#b89350'
# nya for D
GD1, GD2, GD3, GD4 = '#fff3b0', '#ffd95c', '#f2b33d', '#b8862e'   # guld (statyer, massing)
NB1, NB2, NB3 = '#1f3260', '#182648', '#111a36'                  # nattblatt (observatoriet, kvallshimmel)
PL1, PL2, PL3 = '#a84563', '#8e2f4c', '#6f2440'                  # plommon/vinrott (musiksalen)
GLASS = '#c6e8f8'                                                # glasglans (samma som A:s spegel)
OD = '#d9662c'                                                   # mork orange (kattens rander)

KEY = {
    'o': OUT, 'O': OUT2,
    'w': W1, 'W': W2, 'g': W3, 'G': W4, 'd': W5,
    'y': Y1, 'Y': Y2, 'n': O1, 'r': R1, 'R': R2, 'Q': R3,
    'p': PK, 'P': PU1, 'v': PU2, 'V': PU3,
    'c': B1, 'b': B2, 'B': B3, 'N': B4,
    'l': G1, 'e': G2, 'E': G3, 'F': G4,
    't': TQ1, 'T': TQ2, 'u': TQ3,
    's': SK1, 'S': SK2, 'k': SK3, 'K': SK4,
    'a': T1, 'A': T2, 'h': T3, 'H': T4,
    'j': GD1, 'D': GD4, 'f': FL1,
    'x': SAND2, 'X': SAND3, 'z': SAND1,
    'm': NB1, 'M': NB2,
}


def rgba(hx):
    if hx is None:
        return (0, 0, 0, 0)
    hx = hx.lstrip('#')
    return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16), 255)


class C:
    def __init__(s, w, h, fill=None):
        s.w, s.h = w, h
        s.p = [[fill] * w for _ in range(h)]

    def px(s, x, y, c):
        if 0 <= x < s.w and 0 <= y < s.h:
            s.p[y][x] = c
        return s

    def get(s, x, y):
        if 0 <= x < s.w and 0 <= y < s.h:
            return s.p[y][x]
        return None

    def pts(s, pts, c):
        for x, y in pts:
            s.px(x, y, c)
        return s

    def rect(s, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                s.px(x, y, c)
        return s

    def hl(s, x0, x1, y, c):
        return s.rect(x0, y, x1, y, c)

    def vl(s, x, y0, y1, c):
        return s.rect(x, y0, x, y1, c)

    def frame(s, x0, y0, x1, y1, c):
        s.hl(x0, x1, y0, c); s.hl(x0, x1, y1, c)
        s.vl(x0, y0, y1, c); s.vl(x1, y0, y1, c)
        return s

    def ell(s, x0, y0, x1, y1, c):
        cx, cy = (x0 + x1 + 1) / 2.0, (y0 + y1 + 1) / 2.0
        rx, ry = (x1 - x0 + 1) / 2.0, (y1 - y0 + 1) / 2.0
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                dx, dy = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
                if dx * dx + dy * dy <= 1.0:
                    s.px(x, y, c)
        return s

    def line(s, x0, y0, x1, y1, c, t=1):
        """Linje; t = tjocklek (stamplar t x t med ovre vanstra hornet pa linjen)."""
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        e = dx + dy
        while True:
            s.rect(x0, y0, x0 + t - 1, y0 + t - 1, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * e
            if e2 >= dy:
                e += dy; x0 += sx
            if e2 <= dx:
                e += dx; y0 += sy
        return s

    def art(s, x, y, rows, key=None):
        key = key or KEY
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in key:
                    s.px(x + i, y + j, key[ch])
        return s

    def outline(s, c=OUT):
        add = []
        for y in range(s.h):
            for x in range(s.w):
                if s.p[y][x] is None:
                    if s.get(x - 1, y) or s.get(x + 1, y) or s.get(x, y - 1) or s.get(x, y + 1):
                        add.append((x, y))
        for x, y in add:
            s.p[y][x] = c
        return s

    def blit(s, o, dx=0, dy=0):
        for y in range(o.h):
            for x in range(o.w):
                if o.p[y][x] is not None:
                    s.px(x + dx, y + dy, o.p[y][x])
        return s

    def copy(s):
        n = C(s.w, s.h)
        n.p = [r[:] for r in s.p]
        return n

    def flip(s):
        n = C(s.w, s.h)
        n.p = [r[::-1] for r in s.p]
        return n

    def img(s):
        im = Image.new('RGBA', (s.w, s.h), (0, 0, 0, 0))
        im.putdata([rgba(c) for row in s.p for c in row])
        return im

    def save(s, rel):
        path = os.path.join(ASSETS, rel.replace('/', os.sep))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        s.img().save(path)
        return path


def grid(rows, w, h, key=None):
    """Teckenrutnat -> duk. Matten kontrolleras."""
    if len(rows) != h:
        raise ValueError('antal rader %d != %d' % (len(rows), h))
    for r in rows:
        if len(r) != w:
            raise ValueError('radbredd %d != %d: %r' % (len(r), w, r))
    return C(w, h).art(0, 0, rows, key)


def from_png(rel):
    """Laser en befintlig bild (t.ex. en ikon) till en duk. Bara for att ateranvanda samma pixlar."""
    im = Image.open(os.path.join(ASSETS, rel.replace('/', os.sep))).convert('RGBA')
    c = C(im.width, im.height)
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = im.getpixel((x, y))
            if a:
                c.p[y][x] = '#%02x%02x%02x' % (r, g, b)
    return c


def scale(c, k):
    n = C(c.w * k, c.h * k)
    for y in range(n.h):
        for x in range(n.w):
            n.p[y][x] = c.p[y // k][x // k]
    return n
