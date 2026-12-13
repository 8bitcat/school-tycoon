# -*- coding: utf-8 -*-
"""Emotes - sma ikoner ovanfor figurernas huvuden och i pratbubblor (grafiker C).

Ritade pixel for pixel som teckenrutnat (KEY i pal.py). Matten ar exakta, sa konturen ar
inritad for hand ('o') i stallet for att laggas pa automatiskt. Slagsmalsmolnet byggs i kod."""
import math, random
from pal import *

# namn -> (bredd, hojd, [rutor])
E = {}


def em(name, w, h, *frames):
    E[name] = (w, h, list(frames))


em('e_idea', 9, 11, [
    "...ooo...",
    "..oyyyo..",
    ".oywjyyo.",
    "oywjyyyYo",
    "oyjyyyyYo",
    "oyyyyyyYo",
    ".oyyyyYo.",
    "..oyYYo..",
    "..ogWgo..",
    "..oGgGo..",
    "...ooo...",
])
em('e_heart', 9, 8, [
    ".oo...oo.",
    "orro.orro",
    "orwrorrRo",
    "orrrrrrRo",
    ".orrrrRo.",
    "..orrRo..",
    "...oRo...",
    "....o....",
])
em('e_note', 7, 9, [
    "...oo..",
    "...ooo.",
    "...o.oo",
    "...o..o",
    "...o..o",
    "...o.o.",
    ".ooo...",
    "ovoo...",
    ".oo....",
])
em('e_anger', 9, 9, [
    "...r.r...",
    "...r.R...",
    "..rr.rR..",
    "rrr...rrr",
    ".........",
    "rrR...rRR",
    "..rR.rR..",
    "...r.R...",
    "...R.R...",
])
em('e_sweat', 5, 7, [
    "..o..",
    ".obo.",
    ".obo.",
    "owbbo",
    "obbBo",
    "obBBo",
    ".ooo.",
])
em('e_exclaim', 3, 9, [
    "rrR",
    "rrR",
    "rrR",
    "rrR",
    "rrR",
    ".RQ",
    "...",
    "rrR",
    "RRQ",
])
em('e_question', 6, 9, [
    ".BBBB.",
    "BBbBBN",
    "BN..BN",
    "....BN",
    "...BBN",
    "..BBN.",
    "..BN..",
    "......",
    "..BN..",
])
em('e_sparkle', 7, 7, [
    "...Y...",
    "..oyo..",
    ".oywyo.",
    "YywwwyY",
    ".oywyo.",
    "..oyo..",
    "...Y...",
], [
    ".......",
    ".Y.o.Y.",
    "..oyo..",
    ".oywyo.",
    "..oyo..",
    ".Y.o.Y.",
    ".......",
])
em('e_zzz', 9, 9, [
    "....BBBBB",
    ".......BN",
    "bbbb..BN.",
    "..bB.BN..",
    ".bB.BBBBB",
    "bbbb.....",
    ".........",
    "bb.......",
    ".bb......",
])
em('e_hand', 6, 8, [
    "..oooo",
    "..osSo",
    ".oosSo",
    "ososSo",
    "osssSo",
    ".ossSo",
    "..osSo",
    "..osSo",
])
em('e_plane', 9, 6, [
    ".oooo....",
    ".ogggooo.",
    "..oggggwo",
    ".owwwwwwo",
    "owwwooo..",
    "ooo......",
])
em('e_scribble', 9, 9, [
    "..oo.ooo.",
    ".o..o...o",
    "o.oo.oo.o",
    "o.o.o..o.",
    ".o.o.oo.o",
    "o..oo.o.o",
    "o.o..o.o.",
    ".o.oo..o.",
    "..o..oo..",
])
em('e_ball', 5, 5, [
    ".ooo.",
    "owdwo",
    "owwwo",
    "odwdo",
    ".ooo.",
])
em('e_bball', 5, 5, [
    ".ooo.",
    "onHno",
    "oHHHo",
    "onHno",
    ".ooo.",
])
em('e_puff', 9, 7, [
    ".........",
    "...ooo...",
    "..owwwo..",
    ".owwwWgo.",
    "..oWWgo..",
    "...ooo...",
    ".........",
], [
    "..oo.ooo.",
    ".owwowwwo",
    "owwwwwwWo",
    "owwwwwWWo",
    ".oWwwWWgo",
    "..oWooGo.",
    "...o..o..",
], [
    ".ww...Wg.",
    "w..w.W..g",
    ".........",
    ".w.....W.",
    "W.......g",
    ".W..g..g.",
    "..gg.gg..",
])
em('e_steam', 5, 9, [
    "..wg.",
    ".wg..",
    ".wg..",
    "..wg.",
    "...wg",
    "...wg",
    "..wg.",
    ".wg..",
    ".wg..",
], [
    ".wg..",
    "..wg.",
    "...wg",
    "...wg",
    "..wg.",
    ".wg..",
    ".wg..",
    "..wg.",
    "...wg",
])
em('e_book', 9, 7, [
    ".ooo.ooo.",
    "owwwowwwo",
    "owGGoGGwo",
    "owwwowwwo",
    "owGGoGGwo",
    "oBBBoBBBo",
    ".ooooooo.",
])
em('e_apple', 7, 8, [
    "...oee.",
    ".oohEo.",
    "orrrrro",
    "orwrrRo",
    "orrrrRo",
    "orrrrRo",
    ".orrRo.",
    "..ooo..",
])
em('e_plus', 7, 7, [
    "..ooo..",
    "..oeo..",
    "oooeooo",
    "oeeeeEo",
    "oooeooo",
    "..oEo..",
    "..ooo..",
])
em('e_rain', 9, 10, [
    "...ooo...",
    ".oogggoo.",
    "ogwgggggo",
    "ogggggGGo",
    "oGGGGGGGo",
    ".ooooooo.",
    "..B..B...",
    ".b..b..B.",
    "...B..b..",
    "..b..B...",
])
em('e_whistle', 9, 7, [
    ".....rr..",
    "....r..r.",
    "ooooooooo",
    "owwwgoogo",
    "oooogggGo",
    "...ogGGo.",
    "....ooo..",
])
em('e_thumb', 8, 8, [
    "..oo....",
    ".osso...",
    ".osso...",
    ".ossooo.",
    "osssssSo",
    "ossSSSSo",
    "osssssSo",
    ".oooooo.",
])
em('e_bird', 7, 5, [
    "o.....o",
    "dd.Y.dd",
    ".ddddd.",
    "..ddd..",
    "...o...",
], [
    "...Y...",
    ".ddddd.",
    "ddddddd",
    "o.ddd.o",
    "...o...",
])
em('e_butterfly', 5, 4, [
    "pp.pp",
    "ppopp",
    "PpoPp",
    ".P.P.",
], [
    ".p.p.",
    ".pop.",
    ".PoP.",
    ".....",
])


# ---------------------------------------------------------------- slagsmalsmoln 28 x 22
FW, FH = 28, 22
# per ruta: (knytnave, sko, arm) som vinklar i grader, 0 = hoger, 90 = nedat
FIGHT = [
    {'fist': -35, 'shoe': 150, 'arm': -150, 'stars': [(22, 16), (5, 4)]},
    {'fist': 200, 'shoe': -65, 'arm': 30, 'stars': [(22, 4), (6, 17)]},
    {'fist': 75, 'shoe': -8, 'arm': -125, 'stars': [(4, 13), (20, 3)]},
    {'fist': -105, 'shoe': 40, 'arm': 172, 'stars': [(23, 7), (9, 18)]},
]
BLOBS = [(14, 11, 5), (9, 11, 4), (19, 11, 4), (11, 13, 4), (17, 13, 4), (12, 9, 4), (17, 9, 4)]


def _end(a, rx=11.0, ry=8.0):
    r = math.radians(a)
    return int(round(14 + rx * math.cos(r))), int(round(10.5 + ry * math.sin(r))), math.cos(r), math.sin(r)


def _clampbox(x0, y0, x1, y1):
    dx = max(0, 1 - x0) - max(0, x1 - (FW - 2))
    dy = max(0, 1 - y0) - max(0, y1 - (FH - 2))
    return x0 + dx, y0 + dy, x1 + dx, y1 + dy


def _limb(L, kind, a):
    ex, ey, cx, cy = _end(a)
    col, dk = {'fist': (B2, B3), 'shoe': (B3, B4), 'arm': (G2, G3)}[kind]
    L.line(13, 10, ex, ey, col, 2)
    L.line(13, 11, ex, ey + 1, dk, 1)
    x0, y0, x1, y1 = _clampbox(ex - 1, ey - 1, ex + 2, ey + 2)
    if kind == 'fist':
        L.rect(x0, y0, x1, y1, SK1)
        L.hl(x0 + 1, x1, y1, SK2); L.vl(x1, y0 + 1, y1, SK2)
        # knogar pa den sida som pekar utat
        if abs(cx) >= abs(cy):
            xk = x1 if cx > 0 else x0
            L.px(xk, y0 + 1, SK3); L.px(xk, y0 + 2, SK3)
        else:
            yk = y1 if cy > 0 else y0
            L.px(x0 + 1, yk, SK3); L.px(x0 + 2, yk, SK3)
    elif kind == 'shoe':
        L.rect(x0, y0, x1, y1, R1)
        L.hl(x0 + 1, x1, y1, R2); L.px(x0 + 1, y0 + 1, W1)
        # vit sula pa utsidan
        if abs(cx) >= abs(cy):
            L.vl(x1 if cx > 0 else x0, y0, y1, W1)
        else:
            L.hl(x0, x1, y1 if cy > 0 else y0, W1)
    else:
        # oppen hand med spretande fingrar
        L.rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1, SK1)
        if abs(cx) >= abs(cy):
            xk = x1 if cx > 0 else x0
            L.px(xk, y0, SK1); L.px(xk, y0 + 2, SK1); L.px(xk, y1, SK2)
            L.px(xk - (1 if cx > 0 else -1), y0, SK1)
        else:
            yk = y1 if cy > 0 else y0
            L.px(x0, yk, SK1); L.px(x0 + 2, yk, SK1); L.px(x1, yk, SK2)
            L.px(x0, yk - (1 if cy > 0 else -1), SK1)


def fight(i):
    cfg = FIGHT[i]
    rnd = random.Random(40 + i)
    c = C(FW, FH)
    L = C(FW, FH)
    for kind in ('fist', 'shoe', 'arm'):
        _limb(L, kind, cfg[kind])
    L.outline()
    c.blit(L)
    # molnet: bubblor som flyttar sig lite i varje ruta
    K = C(FW, FH)
    for j, (x, y, r) in enumerate(BLOBS):
        if j:
            x += rnd.choice([-1, 0, 0, 1]); y += rnd.choice([-1, 0, 1]); r += rnd.choice([-1, 0, 0])
        K.ell(x - r, y - r, x + r, y + r, W1)
    K.rect(0, 0, FW - 1, 3, None); K.rect(0, 18, FW - 1, FH - 1, None)
    K.rect(0, 0, 3, FH - 1, None); K.rect(24, 0, FW - 1, FH - 1, None)
    sh = []
    for y in range(FH):
        for x in range(FW):
            if K.get(x, y):
                if not K.get(x + 1, y + 1):
                    sh.append((x, y, W3))
                elif not K.get(x + 2, y + 2) or not K.get(x, y + 2):
                    sh.append((x, y, W2))
    for x, y, col in sh:
        K.px(x, y, col)
    # virvlar inne i molnet
    swirl = [[(0, 1), (0, 0), (1, -1), (2, -1), (3, 0)], [(0, 0), (1, 1), (2, 1), (3, 0), (3, -1)],
             [(0, 0), (1, 0), (2, 1)], [(0, 1), (1, 0), (2, 0)]]
    spots = [(8, 9), (15, 7), (16, 13), (11, 14), (19, 10), (12, 10)]
    rnd.shuffle(spots)
    for (sx, sy), sw in zip(spots[:4], swirl):
        for dx, dy in sw:
            if K.get(sx + dx, sy + dy) == W1:
                K.px(sx + dx, sy + dy, W3 if (dx + dy) % 2 else W4)
    K.outline()
    c.blit(K)
    # stjarnor
    S = C(FW, FH)
    for n, (x, y) in enumerate(cfg['stars']):
        if n == 0:
            S.pts([(x, y - 1), (x - 1, y), (x + 1, y), (x, y + 1)], Y1); S.px(x, y, W1)
            S.px(x, y + 1, Y2); S.px(x + 1, y, Y2)
        else:
            S.pts([(x, y), (x + 1, y)], Y1); S.pts([(x, y + 1)], Y1); S.px(x + 1, y + 1, Y2)
    S.outline()
    c.blit(S)
    return c


def all_emotes():
    """namn -> lista med dukar (en per ruta)."""
    out = {}
    for name, (w, h, frames) in E.items():
        out[name] = [grid(f, w, h) for f in frames]
    out['e_fight'] = [fight(i) for i in range(4)]
    return out


SIZES = {n: (w, h, len(f)) for n, (w, h, f) in E.items()}
SIZES['e_fight'] = (FW, FH, 4)

ORDER = ['e_idea', 'e_heart', 'e_note', 'e_anger', 'e_sweat', 'e_exclaim', 'e_question', 'e_sparkle', 'e_zzz',
         'e_hand', 'e_plane', 'e_scribble', 'e_ball', 'e_bball', 'e_puff', 'e_fight', 'e_steam', 'e_book',
         'e_apple', 'e_plus', 'e_rain', 'e_whistle', 'e_thumb', 'e_bird', 'e_butterfly']


def build():
    man = {}
    for name in ORDER:
        frames = all_emotes()[name]
        if len(frames) == 1:
            frames[0].save('emotes/%s.png' % name)
            man[name] = 'emotes/%s.png' % name
        else:
            files = []
            for i, f in enumerate(frames):
                rel = 'emotes/%s_%d.png' % (name, i)
                f.save(rel); files.append(rel)
            man[name] = {'file': files[0], 'frames': files}
    return man
