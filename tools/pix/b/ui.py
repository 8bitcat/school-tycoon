# -*- coding: utf-8 -*-
"""Menyer, logga och appikon - School Tycoon (grafiker B)."""
import math
from common import *

W_ = h('fbf7ef'); LG = h('e6e0d4'); G = h('c4bdb0'); DG = h('948c80'); DD = h('615a52')
Y = h('ffd95c'); YD = h('f2b33d'); OR = h('ee7b3a'); RD = h('d9493d'); RDD = h('a8323a')
PK = h('f29bb5'); PU = h('c77ab8'); VI = h('8d5ba8')
SKY = h('a6d8f0'); BL = h('5fa8e0'); RB = h('3b6fc2'); NV = h('2c4a8a')
LI = h('b8e07a'); GR = h('6cc05a'); GD = h('3e8f4a'); GF = h('2a6142')
TAN = h('d9a066'); BR = h('b87a45'); BD = h('8f5a32'); BDD = h('6b3f22')
CH = h('2f4a3a'); CHD = h('24382d'); CHL = h('3d5e4a')


# ------------------------------------------------------------------ paneler (9-slice 8 px)
def panel_paper():
    c = Canvas(24, 24)
    c.rect(1, 1, 22, 21, W_)
    c.hline(22, 1, 22, G)                 # pappersbuntens tjocklek
    c.vline(22, 1, 21, LG)
    c.hline(21, 1, 22, LG)
    c.hline(7, 1, 21, SKY)                # linjer (overkant resp. underkant, tojs bara i sidled)
    c.hline(16, 1, 21, SKY)
    c.vline(6, 1, 21, PK)                 # rod marginal
    for y in (3, 18):                     # halen i vanstra hornen (spiralblock)
        c.rect(2, y, 4, y + 2, OUT2)
        c.px(2, y, DG); c.px(4, y, DG); c.px(2, y + 2, DG); c.px(4, y + 2, DG)
        c.px(3, y + 1, OUT)
    c.outline(OUT)
    for x, y in ((0, 0), (23, 0), (0, 23), (23, 23)):
        c.p[y][x] = None
    return c


def paper_lines():
    """Valfri fyllnadsruta 8x8 att lagga i rader inuti panel_paper (linjerat papper)."""
    c = Canvas(8, 8)
    c.rect(0, 0, 7, 7, W_)
    c.hline(7, 0, 7, SKY)
    return c


def panel_chalk():
    c = Canvas(24, 24)
    c.rect(0, 0, 23, 23, OUT)
    c.rect(1, 1, 22, 22, BR)
    c.hline(1, 1, 22, TAN); c.vline(1, 1, 22, TAN)
    c.hline(22, 1, 22, BD); c.vline(22, 2, 22, BD)
    c.rect(3, 3, 20, 20, BDD)
    c.rect(4, 4, 19, 19, CH)
    c.hline(4, 4, 19, CHD); c.vline(4, 4, 19, CHD)
    # kritdamm i hornen
    for x, y in ((6, 6), (7, 6), (6, 7), (17, 6), (18, 7), (6, 17), (7, 18), (17, 18), (18, 17), (16, 18)):
        c.px(x, y, CHL)
    # kritbit pa nedre listen
    c.hline(21, 16, 18, W_); c.px(19, 21, LG)
    c.hline(21, 4, 5, PK) if False else None
    for x, y in ((0, 0), (23, 0), (0, 23), (23, 23)):
        c.p[y][x] = None
    return c


def panel_note():
    c = Canvas(24, 24)
    c.rect(1, 1, 22, 22, Y)
    c.rect(1, 1, 22, 3, h('ffe98f'))          # limremsan upptill (lite ljusare)
    c.hline(4, 1, 22, YD) if False else None
    c.vline(22, 1, 22, YD)
    c.hline(22, 1, 22, YD)
    # uppvikt horn nere till hoger
    for y in range(16, 24):
        for x in range(16, 24):
            s = (x - 16) + (y - 16)
            if s >= 11:
                c.p[y][x] = None
            elif s == 10:
                c.p[y][x] = OUT
            elif s in (8, 9):
                c.p[y][x] = h('ffe98f')
            elif s == 7:
                c.p[y][x] = YD
    c.outline(OUT)
    for x, y in ((0, 0), (23, 0), (0, 23)):
        c.p[y][x] = None
    return c


# ------------------------------------------------------------------ knappar (pennor), 24 x 16
BTN = {   # glans, bas, skugga, lapp(tjocklek), spets
    'yellow': (h('fff3b0'), Y, YD, BR, OUT2),
    'green':  (LI, GR, GD, GF, GD),
    'red':    (h('f4907c'), RD, RDD, h('7a2430'), RDD),
    'blue':   (SKY, BL, RB, NV, RB),
}


def button(color, down=False):
    li, base, sh, lip, tip = BTN[color]
    c = Canvas(24, 16)
    oy = 2 if down else 0
    lipn = 1 if down else 3

    def body(y):          # y = 1..10 pa pennans yta
        return li if y == 1 else (sh if y >= 9 else base)

    def eraser(y):
        return h('f8c0d0') if y == 1 else (PU if y >= 8 else PK)

    def ferr(x, y):
        if y == 1:
            return LG
        if y >= 9:
            return DG
        return DG if x == 5 else G

    def wood(y):
        return h('f0c890') if y <= 2 else (BR if y >= 8 else TAN)

    cols = {}
    cols[1] = (2, 9, eraser, VI)
    for x in (2, 3):
        cols[x] = (1, 10, eraser, VI)
    for x in (4, 5, 6):
        cols[x] = (1, 10, (lambda y, x=x: ferr(x, y)), DD)
    for x in range(7, 17):
        cols[x] = (1, 10, body, lip)
    cols[17] = (1, 10, wood, BD)
    cols[18] = (1, 10, wood, BD)
    cols[19] = (2, 9, wood, BD)
    cols[20] = (3, 8, wood, BD)
    cols[21] = (4, 7, (lambda y: tip), OUT)
    cols[22] = (5, 6, (lambda y: tip), OUT)
    for x, (y0, y1, fn, lp) in cols.items():
        for y in range(y1 + 1, y1 + lipn + 1):
            c.px(x, y + oy, lp)
        for y in range(y0, y1 + 1):
            c.px(x, y + oy, fn(y))
    c.outline(OUT)
    return c


def tab(on):
    c = Canvas(24, 16)
    if on:
        c.hline(1, 3, 20, OR)
        c.hline(2, 2, 21, OR)
        c.rect(1, 3, 22, 15, W_)
        c.hline(3, 1, 22, h('f2b33d'))
        c.vline(22, 4, 15, LG)
    else:
        c.hline(4, 3, 20, TAN)
        c.hline(5, 2, 21, TAN)
        c.rect(1, 6, 22, 14, TAN)
        c.hline(4, 3, 20, h('f0c890'))
        c.vline(22, 6, 14, BR)
        c.hline(13, 1, 22, BR); c.hline(14, 1, 22, BR)
    c.outline(OUT)
    if on:      # oppen nedtill: fliken gar ihop med panelen
        pass
    return c


def bubble():
    rows = [
        "..oooooooooooo..",
        ".owwwwwwwwwwwwo.",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwWWo",
        ".oWWWWwwwwWWWWo.",
        "..oooowwwwoooo..",
        ".....owwwwo.....",
        "......owWo......",
        ".......oo.......",
        "................",
    ]
    return from_grid(rows, 16, 16)


def bubble_body():
    rows = [
        "..oooooooooooo..",
        ".owwwwwwwwwwwwo.",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwwwo",
        "owwwwwwwwwwwwWWo",
        ".oWWWWWWWWWWWWo.",
        "..oooooooooooo..",
    ]
    return from_grid(rows, 16, 12)


def bubble_tail():
    rows = [
        "wwwwww",
        "owwwwo",
        ".owWo.",
        "..oo..",
    ]
    return from_grid(rows, 6, 4)


def bar_bg():
    c = Canvas(16, 6)
    c.rect(1, 1, 14, 4, DD)
    c.hline(1, 1, 14, OUT2)
    c.hline(4, 1, 14, DG) if False else None
    c.outline(OUT)
    return c


def bar_fill():
    c = Canvas(16, 6)
    c.rect(1, 1, 14, 4, GR)
    c.hline(1, 1, 14, LI)
    c.hline(4, 1, 14, GD)
    return c


def cursor_tile():
    c = Canvas(16, 16)
    for (cx, cy, sx, sy) in ((1, 1, 1, 1), (14, 1, -1, 1), (1, 14, 1, -1), (14, 14, -1, -1)):
        for i in range(5):
            c.px(cx + sx * i, cy, Y)
            c.px(cx, cy + sy * i, Y)
        for i in range(1, 4):
            c.px(cx + sx * i, cy + sy, YD) if False else None
    c.outline(OUT)
    return c


# ------------------------------------------------------------------ logga
GW, GH, TV, TH = 20, 17, 6, 5


def _mask():
    return [[0] * GW for _ in range(GH)]


def _r(m, x0, y0, x1, y1, v=1):
    for y in range(max(0, y0), min(GH - 1, y1) + 1):
        for x in range(max(0, x0), min(GW - 1, x1) + 1):
            m[y][x] = v


def _round(m, it=2):
    for _ in range(it):
        rm = []
        for y in range(GH):
            for x in range(GW):
                if not m[y][x]:
                    continue
                g = lambda a, b: m[b][a] if 0 <= a < GW and 0 <= b < GH else 0
                u, d, l, r = g(x, y - 1), g(x, y + 1), g(x - 1, y), g(x + 1, y)
                if (not u and not l) or (not u and not r) or (not d and not l) or (not d and not r):
                    rm.append((x, y))
        for x, y in rm:
            m[y][x] = 0
    return m


def glyph(ch):
    m = _mask()
    R, B = GW - 1, GH - 1
    if ch == 'S':
        _r(m, 0, 0, R, TH - 1); _r(m, 0, 0, TV - 1, 10); _r(m, 0, 6, R, 10)
        _r(m, R - TV + 1, 6, R, B); _r(m, 0, B - TH + 1, R, B)
        _r(m, R - TV + 1, 0, R, 5); _r(m, 0, 11, TV - 1, B)
        # oppningarna
        _r(m, TV, TH, R, 5, 0); _r(m, R - TV + 1, TH + 1, R, 5, 0) if False else None
        _r(m, 0, 11, R - TV, B - TH, 0)
        _r(m, R - TV + 1, 0, R, 4); _r(m, 0, 12, TV - 1, B)
        _round(m)
    elif ch == 'C':
        _r(m, 0, 0, R, TH - 1); _r(m, 0, 0, TV - 1, B); _r(m, 0, B - TH + 1, R, B)
        _r(m, R - TV + 1, 0, R, 5); _r(m, R - TV + 1, 11, R, B)
        _round(m)
    elif ch == 'H':
        _r(m, 0, 0, TV - 1, B); _r(m, R - TV + 1, 0, R, B); _r(m, 0, 6, R, 10)
        _round(m, 1)
    elif ch == 'O':
        _r(m, 0, 0, R, B); _r(m, TV, TH, R - TV, B - TH, 0)
        _round(m, 3)
    elif ch == 'L':
        _r(m, 0, 0, TV - 1, B); _r(m, 0, B - TH + 1, R - 1, B)
        _round(m, 1)
    elif ch == 'T':
        _r(m, 0, 0, R, TH - 1); _r(m, 7, 0, 12, B)
        _round(m, 1)
    elif ch == 'Y':
        _r(m, 7, 9, 12, B)
        _round(m, 1)
        for y in range(0, 10):
            off = (y * 7) // 9
            _r(m, off, y, off + TV - 1, y)
            _r(m, R - off - TV + 1, y, R - off, y)
    elif ch == 'N':
        _r(m, 0, 0, TV - 1, B); _r(m, R - TV + 1, 0, R, B)
        _round(m, 1)
        for y in range(GH):
            x0 = 2 + (y * 10) // 16
            _r(m, x0, y, x0 + 6, y)
    return m


APPLE = [
    "...........h.ee.....",
    "..........hh.eel....",
    "...rrrrr..h.rrrrr...",
    "..rrrrrrrrhrrrrrrr..",
    ".rrrwwrrrrrrrrrrrrr.",
    ".rrwwrrrrrrrrrrrrrr.",
    ".rrwrrrrrrrrrrrrrrR.",
    ".rrrrrrrrrrrrrrrrrR.",
    ".rrrrrrrrrrrrrrrrRR.",
    ".rrrrrorrrrrrorrrRR.",
    ".rrrrrorrrrrrorrrRR.",
    ".rrrrrrrrrrrrrrrRRR.",
    ".rrrrrrorrrrorrrRRR.",
    "..rrrrrroooorrrRRR..",
    "..rrrrrrrrrrrrRRRR..",
    "...rrrrrrrrrrRRRR...",
    "...rrrrrrrrRRRRRR...",
    "....rrrrRRRRRRRR....",
    ".....rRRR..RRRR.....",
]


def logo():
    c = Canvas(160, 48)
    face = Canvas(160, 48)
    lines = [('SCH@OL', 4, (h('fffbe0'), Y, YD, OR)), ('TYCOON', 27, (W_, W_, SKY, BL))]
    x0 = (160 - (6 * GW + 5 * 3)) // 2
    for word, y0, (hi, top, bot, deep) in lines:
        for i, ch in enumerate(word):
            gx = x0 + i * (GW + 3)
            oy = y0 + (1 if i % 2 == 0 else 0)
            if ch == '@':
                face.grid(gx, oy - 2, APPLE)
                continue
            m = glyph(ch)
            for y in range(GH):
                for x in range(GW):
                    if m[y][x]:
                        col = top if y < 10 else bot
                        if y == GH - 1 or (y + 1 < GH and not m[y + 1][x] and y > GH - 4):
                            col = deep
                        face.px(gx + x, oy + y, col)
            # glanslinje langs ovankanterna
            for y in range(GH):
                for x in range(GW):
                    if m[y][x] and (y == 0 or not m[y - 1][x]) and y < 9:
                        if y + 1 < GH and m[y + 1][x]:
                            face.px(gx + x, oy + y + 1, hi)
    # skugga (tjock underkant) + kontur
    sil = Canvas(160, 48)
    for y in range(48):
        for x in range(160):
            if face.p[y][x] is not None:
                for dy_ in (0, 1, 2):
                    sil.px(x, y + dy_, OUT)
    sil.outline(OUT, diag=True)
    c.blit(sil, 0, 0)
    c.blit(face, 0, 0)
    # sma kritstjarnor i kanterna
    def star(cx, cy, big=True, col=Y):
        s = Canvas(160, 48)
        s.px(cx, cy, W_)
        for d in (1, 2) if big else (1,):
            s.px(cx - d, cy, col); s.px(cx + d, cy, col); s.px(cx, cy - d, col); s.px(cx, cy + d, col)
        s.outline(OUT)
        c.blit(s, 0, 0)
    star(5, 9); star(8, 36, False, W_); star(3, 24, False, PK)
    star(154, 37); star(151, 8, False, W_); star(156, 21, False, SKY)
    return c


# ------------------------------------------------------------------ appikon 64x64 -> 1024
def appicon64():
    c = Canvas(64, 64)
    px, rect, hline, vline = c.px, c.rect, c.hline, c.vline
    sky1, sky2 = h('5fa8e0'), h('7cbcea')
    # stralar pa himlen
    cx, cy = 31.5, 40.0
    for y in range(64):
        for x in range(64):
            a = math.atan2(y - cy, x - cx)
            k = int(math.floor((a + math.pi) / (math.pi / 8)))
            px(x, y, sky1 if k % 2 == 0 else sky2)
    # moln
    for (mx, my) in ((4, 9), (47, 6)):
        rect(mx + 2, my, mx + 7, my, W_)
        rect(mx, my + 1, mx + 11, my + 2, W_)
        rect(mx + 1, my + 3, mx + 10, my + 3, SKY)
        rect(mx + 5, my - 1, mx + 8, my - 1, W_)
    # gras och gang
    rect(0, 52, 63, 63, GR)
    hline(52, 0, 63, LI)
    rect(0, 59, 63, 63, GD)
    for x in range(0, 64, 5):
        px(x, 55, GD); px(x + 2, 57, LI)
    for i in range(12):
        y = 52 + i
        w = 5 + i // 2
        hline(y, 32 - w, 31 + w, h('e6e0d4') if i % 3 else h('c4bdb0'))
    # flyglar
    brick, brick_d, brick_l = RD, RDD, h('e8705c')

    def bricks(x0, y0, x1, y1):
        rect(x0, y0, x1, y1, brick)
        for y in range(y0, y1 + 1):
            if (y - y0) % 3 == 2:
                hline(y, x0, x1, brick_d)
            else:
                off = 0 if ((y - y0) // 3) % 2 == 0 else 3
                for x in range(x0, x1 + 1):
                    if (x - x0 + off) % 6 == 5:
                        px(x, y, brick_d)
        vline(x0, y0, y1, brick_l)

    def outline_rect(x0, y0, x1, y1):
        hline(y0, x0, x1, OUT); hline(y1, x0, x1, OUT); vline(x0, y0, y1, OUT); vline(x1, y0, y1, OUT)

    def window(x0, y0, w=7, hh=9):
        rect(x0, y0, x0 + w - 1, y0 + hh - 1, W_)
        outline_rect(x0 - 1, y0 - 1, x0 + w, y0 + hh)
        rect(x0 + 1, y0 + 1, x0 + w - 2, y0 + hh - 2, SKY)
        vline(x0 + w // 2, y0 + 1, y0 + hh - 2, W_)
        hline(y0 + hh // 2, x0 + 1, x0 + w - 2, W_)
        px(x0 + 1, y0 + 1, W_); px(x0 + 2, y0 + 1, W_); px(x0 + 1, y0 + 2, W_)
        hline(y0 + hh, x0 - 1, x0 + w, OUT)
        hline(y0 + hh, x0, x0 + w - 1, LG) if False else None

    bricks(5, 33, 58, 52)
    outline_rect(4, 32, 59, 53)
    # tak pa flyglarna
    rect(3, 28, 60, 32, NV)
    hline(28, 3, 60, RB); hline(29, 3, 60, RB)
    outline_rect(2, 27, 61, 33)
    # sockel
    rect(5, 50, 58, 52, LG); hline(50, 5, 58, W_)
    hline(53, 4, 59, OUT)
    window(8, 38); window(17, 38) if False else None
    window(49, 38) if False else None
    window(8, 37, 9, 10)
    window(47, 37, 9, 10)
    # torn
    bricks(22, 14, 41, 52)
    vline(22, 14, 52, brick_l); vline(23, 14, 52, brick_l)
    outline_rect(21, 13, 42, 53)
    rect(22, 50, 41, 52, LG); hline(50, 22, 41, W_)
    # tornets tak
    for i in range(10):
        y = 3 + i
        hw = 1 + i
        hline(y, 32 - hw - 1, 31 + hw + 1, RB)
        hline(y, 32 - hw - 1, 31 - 0, BL) if i % 1 == 0 else None
        px(32 - hw - 2, y, OUT); px(31 + hw + 2, y, OUT)
        for x in range(32, 31 + hw + 2):
            px(x, y, RB)
        if i > 1:
            px(32 - hw + 1, y, SKY)
    hline(13, 19, 44, OUT); hline(12, 20, 43, NV)
    px(19, 12, OUT); px(44, 12, OUT)
    hline(2, 30, 33, OUT)
    # flaggstang + vimpel
    vline(31, 0, 2, OUT); vline(32, 0, 2, OUT)
    rect(33, 0, 38, 2, Y); hline(2, 33, 37, YD); px(38, 1, OUT) if False else None
    hline(3, 33, 38, OUT) if False else None
    for x in range(33, 40):
        px(x, 3, OUT) if x < 39 else None
    vline(39, 0, 2, OUT)
    # klocka
    ccx, ccy, r = 31.5, 22.5, 6.2
    for y in range(14, 32):
        for x in range(22, 42):
            d = math.hypot(x - ccx, y - ccy)
            if d <= r + 1.0:
                px(x, y, OUT)
            if d <= r:
                px(x, y, YD)
            if d <= r - 1.3:
                px(x, y, W_)
    vline(31, 18, 23, OUT); vline(32, 18, 23, OUT) if False else None
    hline(23, 31, 35, OUT)
    px(31, 23, RD)
    for (x, y) in ((31, 17), (32, 17), (26, 22), (26, 23), (37, 22), (37, 23), (31, 28), (32, 28)):
        px(x, y, DG)
    # port (glad mun) med trappa
    for y in range(35, 53):
        for x in range(25, 39):
            d = math.hypot(x - 31.5, y - 42.0)
            inside = (y >= 42 and 26 <= x <= 37) or (y < 42 and d <= 6.0)
            edge = (y >= 42 and x in (25, 38)) or (y < 42 and 6.0 < d <= 7.1)
            if inside:
                px(x, y, BR if x < 32 else BD)
            elif edge:
                px(x, y, OUT)
    vline(31, 37, 52, OUT) if False else None
    vline(32, 36, 52, BDD)
    px(30, 45, Y); px(33, 45, Y); px(30, 46, YD); px(33, 46, YD)
    for x in (27, 28, 29, 34, 35, 36):
        px(x, 40, TAN) if x < 32 else px(x, 40, BR)
    rect(24, 53, 39, 54, LG); hline(53, 24, 39, W_); hline(55, 23, 40, OUT)
    px(23, 53, OUT); px(23, 54, OUT); px(40, 53, OUT); px(40, 54, OUT)
    # buskar
    for bx in (0, 55):
        for (dx, yy, w) in ((2, 47, 5), (1, 48, 7), (0, 49, 9), (0, 50, 9), (0, 51, 9), (0, 52, 9)):
            hline(yy, bx + dx, bx + dx + w - 1, GD)
        hline(48, bx + 2, bx + 4, GR); hline(49, bx + 1, bx + 3, GR)
        px(bx + 6, 50, RD); px(bx + 3, 51, Y)
    # stort guld-A pa rod rosett nere till hoger
    bx, by, br = 47.5, 46.5, 12.2
    for y in range(64):
        for x in range(64):
            d = math.hypot(x - bx, y - by)
            if d <= br + 1.2:
                px(x, y, OUT)
            if d <= br:
                px(x, y, W_)
            if d <= br - 1.6:
                px(x, y, RD if (x - bx) + (y - by) < 9 else RDD)
    px(40, 40, h('f4907c')); px(41, 39, h('f4907c')); px(42, 38, h('f4907c')); px(39, 42, h('f4907c'))
    A = Canvas(64, 64)
    ax, ay = 47, 39
    for y in range(15):
        half = (y * 6) // 14
        col = Y if y < 8 else YD
        for t in (-1, 0, 1):
            A.px(ax - half + t, ay + y, col)
            A.px(ax + 1 + half + t, ay + y, col)
        if y in (8, 9, 10):
            for x in range(ax - half, ax + half + 2):
                A.px(x, ay + y, col)
    for y in range(15):
        half = (y * 6) // 14
        A.px(ax - half - 1, ay + y, h('fffbe0')) if y < 8 else None
    A.outline(OUT)
    c.blit(A, 0, 0)
    return c


def appicon():
    im = appicon64().image().convert('RGB')
    return im.resize((1024, 1024), Image.NEAREST)


# ------------------------------------------------------------------ bygg
def all_ui():
    out = {
        'panel_paper': panel_paper(), 'panel_chalk': panel_chalk(), 'panel_note': panel_note(),
        'tab': tab(False), 'tab_on': tab(True), 'bubble': bubble(), 'bar_bg': bar_bg(), 'bar_fill': bar_fill(),
        'cursor_tile': cursor_tile(), 'logo': logo(), 'paper_lines': paper_lines(),
        'bubble_body': bubble_body(), 'bubble_tail': bubble_tail(),
    }
    for col in BTN:
        out['btn_' + col] = button(col, False)
        out['btn_%s_down' % col] = button(col, True)
    return out


def build():
    man = {}
    for name, cv in all_ui().items():
        save(cv, 'ui/%s.png' % name)
    save(appicon(), 'ui/appicon.png')
    save(appicon64().image().convert('RGB'), 'ui/appicon_64.png')
    for p in ('panel_paper', 'panel_chalk', 'panel_note'):
        man[p] = {'file': 'ui/%s.png' % p, 'slice': 8}
    for col in BTN:
        for suf in ('', '_down'):
            n = 'btn_%s%s' % (col, suf)
            man[n] = {'file': 'ui/%s.png' % n, 'slice': 8, 'textOffsetY': 1 if suf else -1}
    man['tab'] = {'file': 'ui/tab.png', 'slice': 8}
    man['tab_on'] = {'file': 'ui/tab_on.png', 'slice': 8}
    man['bubble'] = {'file': 'ui/bubble.png', 'slice': 5}
    man['bar_bg'] = {'file': 'ui/bar_bg.png', 'slice': 2}
    man['bar_fill'] = {'file': 'ui/bar_fill.png', 'slice': 2}
    man['cursor_tile'] = 'ui/cursor_tile.png'
    man['logo'] = 'ui/logo.png'
    man['appicon'] = 'ui/appicon.png'
    man['appicon_64'] = 'ui/appicon_64.png'
    man['paper_lines'] = {'file': 'ui/paper_lines.png', 'tile': 8}
    man['bubble_body'] = {'file': 'ui/bubble_body.png', 'slice': 5}
    man['bubble_tail'] = 'ui/bubble_tail.png'
    return man


def preview():
    os.makedirs(PREV, exist_ok=True)
    ui = {k: v.image() for k, v in all_ui().items()}
    K = 4
    im = Image.new('RGBA', (1500, 1500), h('7fa8a0'))
    d = ImageDraw.Draw(im)
    f = font(12)
    fb = font(26)

    def put(img, x, y, label=None, k=K):
        im.alpha_composite(up(img, k), (x, y))
        if label:
            d.text((x, y + img.height * k + 2), label, fill=(30, 25, 40, 255), font=f)

    # paneler: original + utdragna
    y = 10
    x = 10
    for p in ('panel_paper', 'panel_chalk', 'panel_note'):
        put(ui[p], x, y, p + ' 24x24')
        put(nine_slice(ui[p], 8, 200, 120), x + 110, y, '200x120', 2)
        put(nine_slice(ui[p], 8, 64, 40), x + 110, y + 265, '64x40', 2)
        put(nine_slice(ui[p], 8, 40, 96), x + 260, y + 265, '40x96', 2)
        put(nine_slice(ui[p], 8, 100, 28), x + 110, y + 370, '100x28', 2)
        x += 520
        if x > 1100:
            x = 10; y += 480
    # papper med linjerad fyllning
    pp = nine_slice(ui['panel_paper'], 8, 120, 88)
    for yy in range(8, 80, 8):
        for xx in range(8, 112, 8):
            pp.paste(ui['paper_lines'], (xx, yy))
    pp.paste(ui['panel_paper'].crop((6, 8, 7, 16)).resize((1, 72)), (6, 8))
    put(pp, 530, 490, 'panel_paper 120x88 + paper_lines (ruta 8x8 i rader)', 3)
    # knappar
    y = 490
    x = 10
    for col in BTN:
        for suf in ('', '_down'):
            n = 'btn_%s%s' % (col, suf)
            put(ui[n], x, y, n)
            wide = up(nine_slice(ui[n], 8, 72, 16), K)
            im.alpha_composite(wide, (x + 110, y))
            txt = {'yellow': 'BYGG', 'green': 'KÖP', 'red': 'RIV', 'blue': 'MER'}[col]
            ty = y + (20 if suf else 12)
            d.text((x + 110 + 120, ty), txt, fill=(43, 29, 46, 255), font=fb)
            y += 88
    # flikar pa en panel
    y0 = 1200
    pan = nine_slice(ui['panel_paper'], 8, 110, 50)
    comp = Image.new('RGBA', (110, 66), (0, 0, 0, 0))
    comp.alpha_composite(pan, (0, 15))
    comp.alpha_composite(nine_slice(ui['tab'], 8, 30, 16), (36, 0))
    comp.alpha_composite(nine_slice(ui['tab'], 8, 30, 16), (68, 0))
    comp.alpha_composite(nine_slice(ui['tab_on'], 8, 30, 16), (4, 0))
    put(comp, 10, y0, 'tab_on + tab + tab pa panel_paper')
    put(ui['tab'], 470, y0, 'tab'); put(ui['tab_on'], 580, y0, 'tab_on')
    # pratbubbla
    from icons import all_icons
    ic = all_icons()
    bb = nine_slice(ui['bubble'], 5, 18, 21)
    bb.alpha_composite(ic['c_sniffles'].image(), (3, 3))
    put(ui['bubble'], 700, y0, 'bubble 16x16')
    put(bb, 790, y0, '18x21 + ikon')
    b2 = nine_slice(ui['bubble'], 5, 40, 24)
    put(b2, 890, y0, '40x24')
    b3 = Image.new('RGBA', (40, 27), (0, 0, 0, 0))
    b3.alpha_composite(nine_slice(ui['bubble_body'], 5, 40, 24), (0, 0))
    b3.alpha_composite(ui['bubble_tail'], (17, 23))
    put(b3, 890, y0 + 130, 'bubble_body 40x24 + bubble_tail')
    # matare
    bg = nine_slice(ui['bar_bg'], 2, 60, 6)
    fl = nine_slice(ui['bar_fill'], 2, 38, 6)
    bg.alpha_composite(fl, (0, 0))
    put(ui['bar_bg'], 1080, y0, 'bar_bg'); put(ui['bar_fill'], 1160, y0, 'bar_fill')
    put(bg, 1080, y0 + 50, 'bar 60 px, 60 %')
    put(ui['cursor_tile'], 1260, y0 + 110, 'cursor_tile')
    im.save(os.path.join(PREV, 'b-ui.png'))

    # logga + appikon
    im = Image.new('RGBA', (1320, 660), h('2f4a3a'))
    d = ImageDraw.Draw(im)
    im.alpha_composite(up(ui['logo'], 4), (10, 10))
    d.rectangle([660, 10, 660 + 640, 10 + 192], fill=h('e6e0d4'))
    im.alpha_composite(up(ui['logo'], 4), (660, 10))
    d.rectangle([10, 220, 10 + 330, 220 + 110], fill=h('5fa8e0'))
    im.alpha_composite(up(ui['logo'], 2), (15, 226))
    im.alpha_composite(ui['logo'], (360, 226))
    a = appicon64().image()
    im.alpha_composite(up(a, 6), (660, 230))
    im.alpha_composite(up(a, 2), (1060, 230))
    im.alpha_composite(a, (1200, 230))
    small = appicon().resize((60, 60), Image.LANCZOS).convert('RGBA')
    im.alpha_composite(small, (1200, 310))
    im.save(os.path.join(PREV, 'b-logo-appicon.png'))


if __name__ == '__main__':
    build()
    preview()
    print('ui klart')
