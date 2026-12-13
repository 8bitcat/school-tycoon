# -*- coding: utf-8 -*-
"""Gemensam palett och ritverktyg for grafiker A (golv, vaggar, mobler)."""
import os, random
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
ASSETS = os.path.join(ROOT, 'assets')

# --- grundpalett (GRAFIK-SPEC) ---
OUT, OUT2 = '#2b1d2e', '#3d2a3f'
SK1, SK2, SK3, SK4, SK5 = '#f6c9a3', '#e0a47c', '#b8774f', '#8a5236', '#5c3524'
W1, W2, W3, W4, W5 = '#fbf7ef', '#e6e0d4', '#c4bdb0', '#948c80', '#615a52'
T1, T2, T3, T4 = '#d9a066', '#b87a45', '#8f5a32', '#6b3f22'
Y1, Y2 = '#ffd95c', '#f2b33d'
O1, R1, R2 = '#ee7b3a', '#d9493d', '#a8323a'
PK, PU1, PU2 = '#f29bb5', '#c77ab8', '#8d5ba8'
B1, B2, B3, B4 = '#a6d8f0', '#5fa8e0', '#3b6fc2', '#2c4a8a'
G1, G2, G3, G4 = '#b8e07a', '#6cc05a', '#3e8f4a', '#2a6142'
TQ1, TQ2 = '#7fd8c8', '#3aa89a'
CH1, CH2 = '#2f4a3a', '#24382d'
# --- enstaka tillagda toner ---
FL1 = '#ecc893'    # ljust tra (parkett, hogdagrar pa tra)
CREAM = '#f3e6c4'  # kramvit vagg
LY = '#fbe9a8'     # ljusgul vagg
LAV1, LAV2 = '#d9c8ec', '#b9a3d9'  # lavendel
PU0 = '#dba3cf'    # ljus lila (soffa)
OR0 = '#f3a85e'    # ljus orange (personalrum)
CONC = '#aaa397'   # betong
TQ3 = '#2f8478'    # mork turkos


def rgba(h):
    if h is None:
        return (0, 0, 0, 0)
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


class C:
    """Liten pixelduk. Farger ar hexstrangar, None = genomskinligt."""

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

    def line(s, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        e = dx + dy
        while True:
            s.px(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * e
            if e2 >= dy:
                e += dy; x0 += sx
            if e2 <= dx:
                e += dx; y0 += sy
        return s

    def art(s, x, y, rows, key):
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
                    if (s.get(x - 1, y) or s.get(x + 1, y) or s.get(x, y - 1) or s.get(x, y + 1)):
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

    def img(s):
        im = Image.new('RGBA', (s.w, s.h), (0, 0, 0, 0))
        im.putdata([rgba(c) for row in s.p for c in row])
        return im

    def save(s, rel):
        path = os.path.join(ASSETS, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        s.img().save(path)
        return path


# --- liten 3x5-stil for klotter pa tavlor ---
FONT = {
    'A': [".#.", "#.#", "###", "#.#", "#.#"], 'B': ["##.", "#.#", "##.", "#.#", "##."],
    'C': [".##", "#..", "#..", "#..", ".##"], 'E': ["###", "#..", "##.", "#..", "###"],
    '=': ["...", "###", "...", "###", "..."], '+': ["...", ".#.", "###", ".#.", "..."],
    '1': [".#.", "##.", ".#.", ".#.", "###"], '2': ["##.", "..#", ".#.", "#..", "###"],
    '3': ["##.", "..#", ".#.", "..#", "##."], '4': ["#.#", "#.#", "###", "..#", "..#"],
    'm': ["...", "##.", "###", "#.#", "#.#"], 'c': ["...", ".##", "#..", "#..", ".##"],
    'x': ["...", "#.#", ".#.", "#.#", "..."], ' ': ["...", "...", "...", "...", "..."],
}


def text(c, x, y, s, col):
    for ch in s:
        c.art(x, y, FONT[ch], {'#': col})
        x += 4


BOOKC = [R1, B2, G2, Y1, PU1, O1, TQ2, B3, PK, G3, W1, R2]


def books(c, x0, x1, ybot, h, rnd):
    """Rad med bokryggar som star pa hyllplanet ybot."""
    x, last = x0, None
    while x <= x1:
        w = 2 if (rnd.random() < 0.45 and x < x1) else 1
        col = rnd.choice([k for k in BOOKC if k != last]); last = col
        bh = h - rnd.choice([0, 0, 1, 1, 2])
        if rnd.random() < 0.07 and x > x0:
            x += 1; continue
        c.rect(x, ybot - bh + 1, x + w - 1, ybot, col)
        if w == 2 and bh >= 3:
            c.px(x, ybot - bh + 2, W1 if col not in (W1, Y1) else R1)
            c.px(x + 1, ybot - bh + 2, W1 if col not in (W1, Y1) else R1)
        x += w


def lump(c, x0, y0, x1, y1, dark=G3, mid=G2, hi=G1):
    """Lovklump: mork botten, ljus ovansida at vanster."""
    w, h = x1 - x0, y1 - y0
    c.ell(x0, y0, x1, y1, dark)
    c.ell(x0, y0, x1 - max(1, w // 4), y1 - max(1, h // 3), mid)
    if w >= 5:
        c.ell(x0 + 1 + w // 6, y0 + 1, x0 + w // 2, y0 + max(1, h // 4), hi)
