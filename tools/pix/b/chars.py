# -*- coding: utf-8 -*-
"""Parametrisk figurgenerator - School Tycoon (grafiker B).

Ett ark per figur: 64 x 72 px = 4 kolumner x 3 rader, rutan 16 x 24, fotterna pa nedersta raden.
Kolumner: 0 sta, 1 ga steg 1, 2 ga steg 2, 3 sitter/arbetar.
Rader:    0 framifran (soder), 1 bakifran (norr), 2 fran hoger (oster).
"""
from common import *

# huvudets form: (forsta, sista) lokala x per rad, 10 brett x 9 hogt
HEAD = [(2, 7), (1, 8), (0, 9), (0, 9), (0, 9), (0, 9), (0, 9), (1, 8), (2, 7)]
HX = 3
WHITE = h('fbf7ef')
LGREY = h('e6e0d4')
GREY = h('c4bdb0')
DGREY = h('948c80')
WOOD = h('b87a45')
WOOD_D = h('8f5a32')

SHORT_SLEEVE = ('tee', 'dress', 'uniform', 'apron')


def draw(spec, view, pose):
    c = Canvas(16, 24)
    px, hline, rect = c.px, c.hline, c.rect
    adult = spec.get('adult', False)
    work = spec.get('work', 'sit')
    item = spec.get('item')
    working = pose == 'work'
    sit = working and work == 'sit'
    walk = pose in ('walk1', 'walk2')
    dy = 1 if walk else (2 if sit else 0)
    hy = (3 if adult else 6) + dy
    th = 7 if adult else 5
    t0 = hy + 9
    t1 = t0 + th - 1
    L0 = t1 + 1
    n = 23 - L0                      # benrader utan skoraden

    si = spec['skin']
    skin, skin_s = SKIN[si], SKIN[si + 1]
    hb, hs, hh_ = HAIR[spec['hair'][0]]
    style = spec['hair'][1]
    top = spec['top']
    c1, c1s = RAMP[spec['c1']]
    c2, c2s = RAMP[spec.get('c2', 'white')]
    bkind, bname = spec['bottom']
    pb, ps = RAMP[bname]
    shoe = RAMP[spec.get('shoes', 'charcoal')][0]
    acc = spec.get('acc', ())
    tights = RAMP[spec['tights']] if spec.get('tights') else None
    socks = spec.get('socks', False)
    sl = (2 if adult else 1) if bkind == 'skirt' else 0     # kjolens langd i rader
    if top == 'labcoat':
        coat = 2
    else:
        coat = 0

    # ------------------------------------------------------------------ ben
    def legcol(i, far=False):
        if bkind == 'pants':
            return ps if far else pb
        if bkind == 'shorts' and i == 0:
            return ps if far else pb
        if tights:
            return tights[1] if far else tights[0]
        if socks and i == n - 1:
            return LGREY if far else WHITE
        return skin_s if far else skin

    lap = pb

    def legs_front():
        lift = {'walk1': (0, 1), 'walk2': (1, 0)}.get(pose, (0, 0))
        for k, (a, b) in enumerate(((5, 6), (9, 10))):
            m = n - lift[k]
            for i in range(m):
                hline(L0 + i, a, b, legcol(i))
            hline(L0 + m, a, b, shoe)
            if walk and not lift[k]:
                px(a - 1 if k == 0 else b + 1, L0 + m, shoe)
        if bkind in ('pants', 'shorts'):
            hline(L0, 7, 8, ps)
        if top == 'track' and bkind == 'pants':
            for k, x in enumerate((5, 10)):
                for i in range(n - lift[k]):
                    px(x, L0 + i, WHITE)
        for j in range(min(sl, n)):
            hline(L0 + j, 4, 11, pb)
            if j == min(sl, n) - 1:
                hline(L0 + j, 9, 11, ps)
        if sit and view == 'front':
            pass

    def legs_side():
        if sit:
            for y in range(L0, 23):
                hline(y, 10, 11, legcol(y - L0 + 1))
            hline(23, 10, 12, shoe)
            return

        def straight(far):
            for i in range(n):
                hline(L0 + i, 7, 9, legcol(i, far))
            hline(23, 7, 10, shoe)

        def fwd(far):
            o = 0
            for i in range(n):
                o = (i + 1) // 2
                hline(L0 + i, 7 + o, 9 + o, legcol(i, far))
            hline(23, 8 + o - (1 if n == 2 else 0), 11 + o - (1 if n == 2 else 0), shoe)

        def back(far):
            for i in range(n - 1):
                hline(L0 + i, 6 - i, 8 - i, legcol(i, far))
            hline(L0 + n - 1, 4, 6, shoe)

        if pose == 'walk1':
            back(True)
            fwd(False)
        elif pose == 'walk2':
            fwd(True)
            back(False)
        else:
            straight(False)
        if top == 'track' and bkind == 'pants' and not walk:
            for i in range(n):
                px(8, L0 + i, WHITE)
        for j in range(min(sl, n)):
            hline(L0 + j, 5 if walk else 6, 10, pb)
            if j == min(sl, n) - 1:
                hline(L0 + j, 5 if walk else 6, 6, ps)

    # ------------------------------------------------------------------ armar
    def sleeve(i):
        """farg for armens rad i (0 = axel)."""
        if top in SHORT_SLEEVE and i >= 2:
            return skin
        if top in ('overall', 'vest'):
            return c2s
        if top == 'labcoat':
            return LGREY
        if top == 'plaid':
            return c1s if i % 2 == 0 else c2
        if top == 'track' and i == 1:
            return WHITE
        if top == 'cardigan':
            return c1s
        return c1s

    def arm_front(x, length, start=0):
        for i in range(start, length - 1):
            px(x, t0 + i, sleeve(i))
        px(x, t0 + length - 1, skin)

    # ------------------------------------------------------------------ overkropp
    def T(tx, ty, col):
        px(5 + tx, t0 + ty, col)

    def torso_front():
        rect(5, t0, 10, t1, c1)
        if top == 'tee':
            T(2, 0, skin); T(3, 0, skin)
            pr = spec.get('print')
            if pr == 'stripe':
                for ty in range(1, th, 2):
                    for tx in range(6):
                        T(tx, ty, c2)
            elif pr == 'star':
                T(2, 2, c2); T(3, 2, c2); T(2, 3, c2) if th > 5 else None
            elif pr == 'band':
                for tx in range(6):
                    T(tx, 2, c2)
        elif top == 'hoodie':
            for tx in range(6):
                T(tx, 0, c1s)
            T(2, 0, skin); T(3, 0, skin)
            T(2, 1, WHITE); T(3, 1, WHITE)
            for tx in range(1, 5):
                T(tx, th - 2, c1s)
        elif top == 'plaid':
            for ty in range(th):
                for tx in range(6):
                    if ty % 2 == 1:
                        T(tx, ty, c1s)
                    if tx in (1, 4):
                        T(tx, ty, c2 if ty % 2 == 0 else c1s)
            T(2, 0, WHITE); T(3, 0, WHITE)
        elif top == 'dress':
            T(2, 0, skin); T(3, 0, skin)
            T(1, 0, WHITE); T(4, 0, WHITE)
            for tx in range(6):
                T(tx, th - 1, c1s)
            if spec.get('print') == 'dots':
                T(1, 2, c2); T(4, 3, c2); T(3, 1, c2)
        elif top == 'track':
            T(2, 0, WHITE); T(3, 0, WHITE)
            for tx in range(6):
                T(tx, 1, WHITE)
            for ty in range(2, th):
                T(3, ty, c1s)
        elif top == 'shirt_tie':
            T(1, 0, c1s); T(4, 0, c1s)
            for ty in range(0, th - 2):
                T(2, ty, c2); T(3, ty, c2)
            T(2, th - 3, c2s); T(3, th - 3, c2s)
            T(2, 0, c2s); T(3, 0, c2s)
        elif top == 'blazer':
            for ty in range(0, 3):
                T(2, ty, c2); T(3, ty, c2)
            if spec.get('tie'):
                tb, ts = RAMP[spec['tie']]
                for ty in range(0, 3):
                    T(2, ty, tb); T(3, ty, tb)
                T(2, 0, c2); T(3, 0, c2)
                T(2, 1, tb); T(3, 1, tb)
            T(1, 0, c1s); T(4, 0, c1s); T(1, 1, c1s); T(4, 1, c1s)
            T(2, 2, c1s) if False else None
            T(3, th - 3, h('f2b33d'))
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'cardigan':
            for ty in range(th):
                T(2, ty, c2); T(3, ty, c2)
                T(1, ty, c1s); T(4, ty, c1s)
            T(2, 0, skin); T(3, 0, skin)
            for ty in range(2, th, 2):
                T(1, ty, h('ffd95c'))
        elif top == 'sweater':
            for tx in range(1, 5):
                T(tx, 0, c2)
            pat = spec.get('print', 'zig')
            if pat == 'zig':
                for tx in range(6):
                    T(tx, 2 if tx % 2 == 0 else 3, c2)
                if th > 5:
                    for tx in range(6):
                        T(tx, 5, c1s)
            elif pat == 'heart':
                T(1, 1, c2); T(3, 1, c2); T(1, 2, c2); T(2, 2, c2); T(3, 2, c2); T(2, 3, c2)
            elif pat == 'stripes':
                for ty in range(2, th, 2):
                    for tx in range(6):
                        T(tx, ty, c2)
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'uniform':
            T(2, 0, skin); T(3, 0, skin)
            T(1, 0, WHITE); T(4, 0, WHITE)
            T(2, 1, WHITE); T(3, 1, WHITE)
            T(4, 3, WHITE); T(4, 4, WHITE)
            T(1, 2, h('f29bb5'))
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'labcoat':
            for ty in range(th):
                T(2, ty, c2); T(3, ty, c2)
            T(2, 0, skin); T(3, 0, skin)
            T(1, 0, LGREY); T(4, 0, LGREY); T(1, 1, LGREY); T(4, 1, LGREY)
            T(0, 3, h('3b6fc2')); T(0, 4, LGREY); T(1, 4, LGREY)
            T(4, 3, GREY); T(4, 5, GREY)
        elif top == 'overall':
            rect(5, t0, 10, t1, c2)
            rect(6, t0 + 1, 9, t1, c1)
            T(1, 0, c1); T(4, 0, c1)
            T(1, 1, h('ffd95c')); T(4, 1, h('ffd95c'))
            T(2, 3, c1s); T(3, 3, c1s)
            for tx in range(6):
                T(tx, th - 1, c1)
            T(2, 0, skin); T(3, 0, skin)
        elif top == 'apron':
            T(2, 0, skin); T(3, 0, skin)
            T(1, 0, WHITE); T(4, 0, WHITE)
            rect(6, t0 + 1, 9, t1, WHITE)
            T(2, 4, LGREY); T(3, 4, LGREY)
        elif top == 'vest':
            T(2, 0, c2); T(3, 0, c2); T(2, 1, c2); T(3, 1, c2)
            T(1, 0, c1s); T(4, 0, c1s)
            if spec.get('tie'):
                tb = RAMP[spec['tie']][0]
                T(2, 1, tb); T(3, 1, tb)
            for tx in range(6):
                T(tx, th - 1, c1s)
            for tx in (1, 4):
                T(tx, 3, c1s)

    def torso_back():
        rect(5, t0, 10, t1, c1)
        if top == 'tee':
            pr = spec.get('print')
            if pr == 'stripe':
                for ty in range(1, th, 2):
                    for tx in range(6):
                        T(tx, ty, c2)
            elif pr == 'band':
                for tx in range(6):
                    T(tx, 2, c2)
        elif top == 'hoodie':
            for tx in range(1, 5):
                T(tx, 0, c1s)
            for tx in range(1, 5):
                T(tx, 1, c1s)
            T(2, 2, c1s); T(3, 2, c1s)
        elif top == 'plaid':
            for ty in range(th):
                for tx in range(6):
                    if ty % 2 == 1:
                        T(tx, ty, c1s)
                    if tx in (1, 4):
                        T(tx, ty, c2 if ty % 2 == 0 else c1s)
        elif top == 'dress':
            for tx in range(6):
                T(tx, th - 1, c1s)
            T(2, 0, WHITE); T(3, 0, WHITE)
        elif top == 'track':
            for tx in range(6):
                T(tx, 1, WHITE)
        elif top in ('shirt_tie',):
            T(2, 0, c1s); T(3, 0, c1s)
        elif top in ('blazer', 'vest', 'uniform'):
            for tx in range(6):
                T(tx, th - 1, c1s)
            for ty in range(th - 3, th - 1):
                T(3, ty, c1s) if top == 'blazer' else None
        elif top == 'cardigan':
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'sweater':
            for tx in range(1, 5):
                T(tx, 0, c2)
            pat = spec.get('print', 'zig')
            if pat == 'zig':
                for tx in range(6):
                    T(tx, 2 if tx % 2 == 0 else 3, c2)
                if th > 5:
                    for tx in range(6):
                        T(tx, 5, c1s)
            elif pat == 'stripes':
                for ty in range(2, th, 2):
                    for tx in range(6):
                        T(tx, ty, c2)
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'labcoat':
            for tx in range(6):
                T(tx, th - 2, LGREY)
            T(2, th - 2, GREY); T(3, th - 2, GREY)
        elif top == 'overall':
            rect(5, t0, 10, t1, c2)
            rect(5, t0 + 3, 10, t1, c1)
            T(1, 0, c1); T(4, 0, c1); T(2, 1, c1); T(3, 1, c1); T(2, 2, c1); T(3, 2, c1)
            T(1, 1, c1); T(4, 1, c1)
            T(1, 4, c1s); T(4, 4, c1s)
        elif top == 'apron':
            T(1, 0, WHITE); T(4, 0, WHITE)
            for tx in range(6):
                T(tx, th - 3, WHITE)
            T(2, th - 2, WHITE); T(3, th - 2, WHITE)
            T(2, th - 3, LGREY); T(3, th - 3, LGREY)

    def torso_side():
        rect(6, t0, 10, t1, c1)

        def S(x, ty, col):
            px(x, t0 + ty, col)
        if top == 'tee':
            pr = spec.get('print')
            if pr == 'stripe':
                for ty in range(1, th, 2):
                    hline(t0 + ty, 6, 10, c2)
            elif pr == 'band':
                hline(t0 + 2, 6, 10, c2)
            elif pr == 'star':
                S(10, 2, c2)
        elif top == 'hoodie':
            S(5, 0, c1s); S(5, 1, c1s); S(6, 0, c1s); S(6, 1, c1s)
            S(10, 1, WHITE)
            S(9, th - 2, c1s); S(10, th - 2, c1s)
        elif top == 'plaid':
            for ty in range(th):
                for x in range(6, 11):
                    if ty % 2 == 1:
                        S(x, ty, c1s)
                    if x in (6, 9):
                        S(x, ty, c2 if ty % 2 == 0 else c1s)
            S(10, 0, WHITE)
        elif top == 'dress':
            hline(t1, 6, 10, c1s)
            S(10, 0, WHITE)
        elif top == 'track':
            hline(t0 + 1, 6, 10, WHITE)
            S(10, 0, WHITE)
        elif top == 'shirt_tie':
            for ty in range(0, th - 2):
                S(10, ty, c2)
            S(9, 0, c1s)
        elif top == 'blazer':
            S(10, 0, c2); S(10, 1, c2)
            if spec.get('tie'):
                S(10, 1, RAMP[spec['tie']][0]); S(10, 2, RAMP[spec['tie']][0])
            S(9, 0, c1s); S(9, 1, c1s)
            hline(t1, 6, 10, c1s)
        elif top == 'cardigan':
            for ty in range(th):
                S(10, ty, c2)
                S(9, ty, c1s)
            hline(t1, 6, 9, c1s)
        elif top == 'sweater':
            S(9, 0, c2); S(10, 0, c2); S(8, 0, c2)
            pat = spec.get('print', 'zig')
            if pat == 'zig':
                for x in range(6, 11):
                    S(x, 2 if x % 2 == 1 else 3, c2)
                if th > 5:
                    hline(t0 + 5, 6, 10, c1s)
            elif pat == 'heart':
                S(10, 1, c2); S(10, 2, c2)
            elif pat == 'stripes':
                for ty in range(2, th, 2):
                    hline(t0 + ty, 6, 10, c2)
            hline(t1, 6, 10, c1s)
        elif top == 'uniform':
            S(10, 0, WHITE); S(10, 1, WHITE)
            hline(t1, 6, 10, c1s)
        elif top == 'labcoat':
            for ty in range(th):
                S(10, ty, c2)
            S(9, 0, LGREY); S(9, 1, LGREY)
            S(6, th - 2, LGREY)
        elif top == 'overall':
            rect(6, t0, 10, t1, c2)
            rect(9, t0 + 1, 10, t1, c1)
            hline(t1, 6, 10, c1)
            hline(t1 - 1, 6, 10, c1)
            S(9, 0, c1); S(6, 1, c1); S(6, 2, c1) if th > 5 else None
            S(10, 1, h('ffd95c'))
        elif top == 'apron':
            rect(9, t0 + 1, 10, t1, WHITE)
            S(9, 0, WHITE)
            S(6, th - 3, WHITE); S(5, th - 3, WHITE); S(5, th - 2, WHITE)
        elif top == 'vest':
            S(10, 0, c2); S(10, 1, c2)
            hline(t1, 6, 10, c1s)

    # ------------------------------------------------------------------ saker i handerna
    ITEMS_FRONT = {
        'clipboard': ['AGGA', 'AwwA', 'AwwA', 'AAAA'],
        'flask':     ['.ww.', '.cc.', 'elee', 'eeEe'],
        'pot':       ['wGGw', 'gggG', 'GggG'],
    }
    ITEMS_SIDE = {
        'clipboard': ['.A', 'wA', 'wA', '.A'],
        'flask':     ['.w.', '.c.', 'ele', 'eeE'],
        'pot':       ['wGw', 'ggG', 'GgG'],
    }
    HAND_ITEM = {   # litet foremal i handerna nar man sitter
        'pencil': None,
        'notepad': ['yy', 'yY'],
        'cup': ['ww', 'wW'],
        'paper': ['ww', 'wG'],
    }

    # ------------------------------------------------------------------ rita kroppen
    if view in ('front', 'back'):
        legs_front()
        if coat:
            for j in range(min(coat, n)):
                hline(L0 + j, 5, 10, WHITE)
                if view == 'front':
                    px(7, L0 + j, c.get(7, L0 + j) if False else (ps if bkind == 'pants' else skin_s))
                    px(8, L0 + j, ps if bkind == 'pants' else skin_s)
                else:
                    px(7 if j else 99, L0 + j, LGREY)
        if top == 'apron' and view == 'front':
            for j in range(min(sl, n)):
                hline(L0 + j, 6, 9, WHITE)
        (torso_front if view == 'front' else torso_back)()
        if sit and view == 'front':
            hline(t1, 5, 10, lap)
            if bkind != 'skirt':
                px(7, t1, ps); px(8, t1, ps)
            if top == 'apron':
                hline(t1, 6, 9, WHITE)
        # armar
        if sit or (working and work == 'clip'):
            if view == 'front':
                for x, hx_ in ((4, 6), (11, 9)):
                    px(x, t0, sleeve(0)); px(x, t0 + 1, sleeve(1))
                    px(5 if x == 4 else 10, t0 + 2, sleeve(2))
                    if sit:
                        px(hx_, t0 + 2, skin)
                if sit:
                    it = item or ('pencil' if not adult else None)
                    if it == 'pencil':
                        px(9, t0 + 1, h('ffd95c')); px(9, t0, h('d9493d')) if False else None
                    elif it in HAND_ITEM:
                        c.grid(7, t0 + 1, HAND_ITEM[it])
                else:
                    g = ITEMS_FRONT[item]
                    oy = t0 + 1 if len(g) == 4 else t0 + 1
                    c.grid(6, oy, g)
                    hy_ = oy + len(g) - 2
                    px(5, hy_, skin); px(10, hy_, skin)
                    px(5, hy_ - 1, sleeve(2)); px(10, hy_ - 1, sleeve(2))
                    if item == 'pot':
                        px(9, t0, GREY); px(10, t0 - 1, GREY)
            else:
                for x in (4, 11):
                    px(x, t0, sleeve(0)); px(x, t0 + 1, sleeve(1))
                    px(x, t0 + 2, sleeve(2)) if not sit else None
        elif working and work == 'raise':
            arm_front(4, th)
            px(11, t0, sleeve(0)); px(12, t0, sleeve(1)); px(13, t0 - 1, sleeve(2))
            px(13, t0 - 2, skin)
            if item == 'chalk':
                px(13, t0 - 3, WHITE) if False else None
                px(14, t0 - 3, WHITE); px(14, t0 - 4, WHITE)
            else:
                px(14, t0 - 3, WOOD); px(14, t0 - 4, WOOD); px(14, t0 - 5, WOOD); px(14, t0 - 6, h('d9a066'))
        elif working and work == 'broom':
            arm_front(4, th)
            for y in range(t0 - 2, 21):
                px(13, y, WOOD)
            hline(21, 12, 14, WOOD_D)
            hline(22, 12, 14, h('ffd95c'))
            hline(23, 12, 14, h('f2b33d'))
            px(13, 22, h('f2b33d'))
            px(11, t0, sleeve(0)); px(11, t0 + 1, sleeve(1)); px(12, t0 + 2, sleeve(2))
            px(13, t0 + 2, skin)
        else:
            la = {'walk1': (th - 1, th), 'walk2': (th, th - 1)}.get(pose, (th, th))
            arm_front(4, la[0])
            arm_front(11, la[1])
        if 'backpack' in acc:
            bb, bs = RAMP[spec.get('bag', 'green')]
            if view == 'front':
                for ty in range(0, min(3, th - 2)):
                    px(5, t0 + ty, bb); px(10, t0 + ty, bs)
            else:
                rect(5, t0 + 1, 10, t1 - 1, bb)
                hline(t0, 6, 9, bb)
                rect(6, t0 + 2, 9, t1 - 1, bs)
                hline(t0 + 2, 6, 9, bb)
                px(7, t0, bs); px(8, t0, bs)
                px(10, t0 + 1, bs)
        if 'scarf' in acc:
            sb_, ss_ = RAMP[spec.get('scarf', 'yellow')]
            hline(t0, 5, 10, sb_)
            if view == 'front':
                px(9, t0 + 1, sb_); px(9, t0 + 2, ss_)
            else:
                px(6, t0 + 1, ss_)
    else:   # sidan (oster)
        # bortre armen (syns bara nar man gar)
        if pose == 'walk1':
            px(11, t0 + 2, sleeve(2) if top not in SHORT_SLEEVE else skin_s)
            px(12, t0 + 3, skin_s)
        elif pose == 'walk2':
            px(5, t0 + 2, sleeve(2) if top not in SHORT_SLEEVE else skin_s)
            px(4, t0 + 3, skin_s)
        legs_side()
        if 'backpack' in acc:
            bb, bs = RAMP[spec.get('bag', 'green')]
            rect(4, t0 + 1, 5, t1 - 1, bb)
            px(4, t0 + 1, bs) if False else None
            vl = [(4, y) for y in range(t0 + 2, t1)]
            for x, y in vl:
                px(x, y, bs)
            px(5, t0, bb)
        torso_side()
        if coat and not sit:
            for j in range(min(coat, n)):
                hline(L0 + j, 6, 9, WHITE)
                px(6, L0 + j, LGREY)
        if 'backpack' in acc:
            bb, bs = RAMP[spec.get('bag', 'green')]
            px(6, t0, bb); px(7, t0, bb); px(7, t0 + 1, bb) if False else None
        if sit:
            lc = lap
            rect(6, t1 - 1, 11, t1, lc)
            hline(t1, 6, 11, ps if bkind != 'skirt' else ps)
            if top == 'apron':
                hline(t1 - 1, 8, 11, WHITE)
        if 'scarf' in acc:
            sb_, ss_ = RAMP[spec.get('scarf', 'yellow')]
            hline(t0, 6, 10, sb_)
            px(6, t0 + 1, ss_); px(5, t0 + 1, sb_) if False else None
        # narmaste armen
        nrows = th - 2

        def sh(i):
            return (i - 1) * 2 // max(1, nrows - 1)
        if sit:
            for x in range(7, 12):
                px(x, t0 + 1, sleeve(1 if x < 9 else 2))
            px(12, t0 + 1, skin)
            px(7, t0, sleeve(0)) if False else None
            it = item or ('pencil' if not adult else None)
            if it == 'pencil':
                px(12, t0, h('ffd95c'))
            elif it in HAND_ITEM:
                c.grid(12, t0 - 1, HAND_ITEM[it])
        elif working and work == 'clip':
            hline(t0 + 1, 7, 8, sleeve(1))
            hline(t0 + 2, 8, 10, sleeve(2))
            g = ITEMS_SIDE[item]
            c.grid(11, t0 + 2 - len(g), g)
            hline(t0 + 2, 11, 12, skin)
        elif working and work == 'raise':
            hline(t0 + 1, 8, 10, sleeve(1))
            px(11, t0 + 1, sleeve(2)); px(12, t0, sleeve(2))
            px(13, t0 - 1, skin)
            if item == 'chalk':
                px(14, t0 - 2, WHITE); px(14, t0 - 3, WHITE)
            else:
                px(14, t0 - 2, WOOD); px(14, t0 - 3, WOOD); px(14, t0 - 4, WOOD); px(14, t0 - 5, h('d9a066'))
        elif working and work == 'broom':
            hline(t0 + 1, 7, 9, sleeve(1))
            hline(t0 + 2, 9, 11, sleeve(2))
            for y in range(t0 - 2, 21):
                px(13, y, WOOD)
            hline(21, 12, 14, WOOD_D)
            hline(22, 12, 14, h('ffd95c'))
            hline(23, 12, 14, h('f2b33d'))
            hline(t0 + 2, 12, 13, skin)
        else:
            sgn = {'walk1': -1, 'walk2': 1}.get(pose, 0)
            last = t0 + nrows + (1 if not walk else 0)
            i = 1
            for y in range(t0 + 1, last + 1):
                s = sh(min(i, nrows)) * sgn
                col = skin if y == last else sleeve(i)
                hline(y, 7 + s, 8 + s, col)
                i += 1

    # ------------------------------------------------------------------ huvud
    def hm(ly, a, b, col):
        lo, hi = HEAD[ly]
        for lx in range(max(a, lo), min(b, hi) + 1):
            px(HX + lx, hy + ly, col)

    def hu(ly, a, b, col):
        for lx in range(a, b + 1):
            px(HX + lx, hy + ly, col)

    for ly in range(9):
        hm(ly, 0, 9, skin)

    eye = OUT
    blush = h('f29bb5') if si == 0 else (h('ee7b3a') if si == 1 else skin_s)
    if si >= 3:
        blush = h('a8323a') if si == 3 else h('8a5236')
        blush = SKIN[si - 1] if si == 4 else h('b8774f') if False else blush
    if si == 3:
        blush = h('b8432f')
    if si == 2:
        blush = h('d9734f')
    if si == 1:
        blush = h('ee8a6a')
    mouthc = SKIN[min(si + 2, 5)]
    if si == 0:
        mouthc = h('b8774f')

    if view == 'front':
        for ly in range(3, 7):
            hu(ly, 9, 9, skin_s)
        hm(8, 2, 7, skin_s) if False else None
        hu(4, 2, 2, eye); hu(5, 2, 2, eye)
        hu(4, 7, 7, eye); hu(5, 7, 7, eye)
        hu(6, 1, 1, blush); hu(6, 8, 8, blush)
        m = spec.get('mouth', 'smile')
        if working and work == 'raise':
            hu(7, 4, 5, h('a8323a'))
        elif m == 'smile':
            hu(7, 4, 5, mouthc)
        elif m == 'flat':
            hu(7, 3, 5, mouthc)
        elif m == 'grin':
            hu(7, 3, 6, mouthc); hu(7, 4, 5, WHITE)
        elif m == 'o':
            hu(7, 4, 4, mouthc)
        if 'freckles' in acc:
            hu(6, 3, 3, skin_s); hu(5, 0, 0, skin_s) if False else None
            hu(6, 6, 6, skin_s)
        if 'brows' in acc:
            hu(3, 2, 3, hs if spec['hair'][0] not in ('grey', 'white') else DGREY)
            hu(3, 6, 7, hs if spec['hair'][0] not in ('grey', 'white') else DGREY)
    elif view == 'side':
        hu(4, 7, 7, eye); hu(5, 7, 7, eye)
        hu(6, 8, 8, blush)
        hu(7, 8, 8, mouthc)
        hu(5, 10, 10, skin)        # nasa
        hu(5, 4, 4, skin_s)        # ora
        if 'freckles' in acc:
            hu(6, 6, 6, skin_s)
    else:
        hm(8, 0, 9, skin_s)

    # ------------------------------------------------------------------ skagg
    if 'beard' in acc and view != 'back':
        if view == 'front':
            hu(5, 0, 0, hb); hu(5, 9, 9, hb)
            hm(6, 0, 1, hb); hm(6, 8, 9, hb)
            hm(7, 0, 9, hb); hm(8, 0, 9, hb)
            hu(6, 3, 6, hb)
            hu(7, 4, 5, mouthc)
            hu(8, 4, 5, hs)
        else:
            hu(5, 4, 4, hb)
            hm(6, 5, 6, hb); hu(6, 8, 9, hb)
            hm(7, 4, 9, hb); hm(8, 4, 9, hb)
            hu(7, 8, 8, mouthc)
    if 'moustache' in acc and view != 'back':
        if view == 'front':
            hu(6, 3, 6, hb); hu(7, 2, 2, hb); hu(7, 7, 7, hb)
        else:
            hu(6, 7, 9, hb); hu(7, 7, 7, hb)

    # ------------------------------------------------------------------ har
    def cap(r0, r1, col=None):
        for ly in range(r0, r1 + 1):
            hm(ly, 0, 9, col or hb)

    if view == 'front':
        if style == 'bald':
            for ly in (2, 3, 4):
                hu(ly, 0, 0, hb); hu(ly, 9, 9, hb)
            hu(1, 3, 4, SKIN[max(si - 1, 0)] if si else WHITE)
        elif style == 'buzz':
            cap(0, 1); hu(2, 0, 0, hb); hu(2, 9, 9, hb); hu(3, 0, 0, hb); hu(3, 9, 9, hb)
            hu(2, 1, 1, hb); hu(2, 8, 8, hb)
        else:
            cap(0, 2)
            hu(1, 2, 3, hh_)
        if style == 'short':
            hu(3, 0, 0, hb); hu(3, 9, 9, hb); hu(3, 1, 1, hb)
        elif style == 'side':
            hu(3, 0, 5, hb); hu(4, 0, 1, hb); hu(3, 9, 9, hb); hu(4, 0, 0, hb)
            hu(2, 5, 6, hs)
        elif style == 'bowl':
            hu(3, 0, 9, hb); hu(4, 0, 0, hb); hu(4, 9, 9, hb)
            hu(3, 4, 4, hs)
        elif style == 'spiky':
            for lx in (1, 3, 6, 8):
                hu(-1, lx, lx, hb)
            hu(-2, 4, 4, hb); hu(-1, 4, 5, hb)
            for lx in (0, 1, 3, 6, 9):
                hu(3, lx, lx, hb)
        elif style == 'long':
            for ly in range(3, 8):
                hu(ly, 0, 0, hb); hu(ly, 9, 9, hb)
            hu(3, 1, 2, hb); hu(3, 8, 8, hb)
            for ly in range(8, 12):
                hu(ly, 0, 1, hb); hu(ly, 8, 9, hb)
            hu(11, 0, 0, hs); hu(11, 9, 9, hs); hu(11, 1, 1, hs); hu(11, 8, 8, hs)
        elif style == 'bob':
            hu(3, 0, 9, hb)
            for ly in range(4, 8):
                hu(ly, 0, 0, hb); hu(ly, 9, 9, hb)
            for ly in range(5, 8):
                hu(ly, -1, -1, hb); hu(ly, 10, 10, hb)
            hu(7, -1, 0, hs); hu(7, 9, 10, hs)
        elif style == 'ponytail':
            hu(3, 0, 2, hb); hu(3, 9, 9, hb); hu(4, 0, 0, hb)
            hu(-1, 6, 8, hb)
            for ly in range(1, 6):
                hu(ly, 10, 10, hb)
            hu(5, 10, 10, hs); hu(0, 9, 10, hb)
        elif style == 'pigtails':
            hu(3, 0, 1, hb); hu(3, 8, 9, hb)
            for ly in range(5, 10):
                hu(ly, -1, -1, hb); hu(ly, 10, 10, hb)
            for ly in range(6, 9):
                hu(ly, -2, -2, hb); hu(ly, 11, 11, hb)
            hu(9, -1, -1, hs); hu(9, 10, 10, hs)
            ac = RAMP[spec.get('accent', 'red')][0]
            hu(4, -1, -1, ac); hu(4, 10, 10, ac)
        elif style == 'puffs':
            hu(3, 0, 0, hb); hu(3, 9, 9, hb)
            for ly in (-1, 0, 1):
                hu(ly, -1, 0, hb); hu(ly, 9, 10, hb)
            hu(0, -2, -2, hb); hu(0, 11, 11, hb); hu(-2, -1, 0, hb); hu(-2, 9, 10, hb)
            hu(-1, -1, -1, hh_); hu(-1, 9, 9, hh_)
        elif style == 'bun':
            hu(-2, 3, 6, hb); hu(-1, 3, 6, hb); hu(-2, 4, 4, hh_)
            hu(0, 3, 6, hs)
            hu(3, 0, 0, hb); hu(3, 9, 9, hb)
        elif style == 'afro':
            hu(-2, 2, 7, hb)
            hu(-1, 0, 9, hb)
            for ly in (0, 1, 2):
                hu(ly, -1, 10, hb)
            hu(3, -1, 0, hb); hu(3, 9, 10, hb); hu(4, -1, -1, hb); hu(4, 10, 10, hb)
            hu(3, 1, 1, hb); hu(3, 8, 8, hb)
            hu(0, 2, 3, hh_); hu(-1, 3, 3, hh_)
        elif style == 'curly':
            for lx in (2, 3, 5, 6, 8):
                hu(-1, lx, lx, hb)
            hu(0, 0, 1, hb); hu(0, 8, 9, hb); hu(1, -1, -1, hb); hu(2, -1, -1, hb); hu(1, 10, 10, hb); hu(2, 10, 10, hb)
            for lx in (0, 1, 3, 4, 7, 9):
                hu(3, lx, lx, hb)
            hu(4, 0, 0, hb); hu(4, 9, 9, hb)
    elif view == 'back':
        if style == 'bald':
            for ly in (4, 5, 6):
                hm(ly, 0, 9, hb)
            hm(6, 0, 9, hs)
            hu(1, 3, 4, SKIN[max(si - 1, 0)] if si else WHITE)
        elif style == 'buzz':
            cap(0, 5); hm(5, 0, 9, hs)
        elif style == 'bowl':
            cap(0, 5); hm(5, 0, 9, hs); hu(1, 2, 3, hh_)
        elif style == 'long':
            cap(0, 8)
            for ly in range(7, 12):
                hu(ly, 0, 9, hb)
            hu(12, 1, 8, hb)
            hu(12, 1, 8, hs)
            hu(11, 0, 0, hs); hu(11, 9, 9, hs)
            for ly in range(5, 10):
                hu(ly, 3, 3, hs)
            for ly in range(7, 12):
                hu(ly, 6, 6, hs)
            hu(1, 2, 3, hh_)
        elif style == 'bob':
            cap(0, 7)
            hu(7, 0, 9, hb)
            for ly in range(5, 8):
                hu(ly, -1, -1, hb); hu(ly, 10, 10, hb)
            hu(7, -1, 10, hs)
            hu(1, 2, 3, hh_)
        else:
            cap(0, 6); hm(6, 0, 9, hs); hu(1, 2, 3, hh_)
        if style == 'spiky':
            for lx in (1, 3, 6, 8):
                hu(-1, lx, lx, hb)
            hu(-2, 5, 5, hb); hu(-1, 4, 5, hb)
        elif style == 'ponytail':
            hu(-1, 3, 5, hb) if False else None
            for ly in range(5, 11):
                hu(ly, 3, 6, hb)
            hu(11, 4, 5, hb)
            hu(5, 3, 3, hs); hu(6, 3, 3, hs); hu(5, 6, 6, hs); hu(6, 6, 6, hs)
            for ly in range(5, 10):
                hu(ly, 4, 4, hh_)
            hu(10, 6, 6, hs); hu(11, 5, 5, hs)
            ac = RAMP[spec.get('accent', 'red')][0]
            hu(4, 4, 5, ac)
        elif style == 'pigtails':
            for ly in range(5, 10):
                hu(ly, -1, -1, hb); hu(ly, 10, 10, hb)
            for ly in range(6, 9):
                hu(ly, -2, -2, hb); hu(ly, 11, 11, hb)
            hu(9, -1, -1, hs); hu(9, 10, 10, hs)
            ac = RAMP[spec.get('accent', 'red')][0]
            hu(4, -1, -1, ac); hu(4, 10, 10, ac)
            for ly in range(0, 6):
                hu(ly, 4, 4, hs) if ly % 2 == 0 else hu(ly, 5, 5, hs)
        elif style == 'puffs':
            for ly in (-1, 0, 1):
                hu(ly, -1, 0, hb); hu(ly, 9, 10, hb)
            hu(0, -2, -2, hb); hu(0, 11, 11, hb); hu(-2, -1, 0, hb); hu(-2, 9, 10, hb)
            hu(-1, -1, -1, hh_); hu(-1, 9, 9, hh_)
        elif style == 'bun':
            hu(-2, 3, 6, hb); hu(-1, 3, 6, hb); hu(-2, 4, 4, hh_)
            hu(0, 3, 6, hs)
        elif style == 'afro':
            hu(-2, 2, 7, hb)
            hu(-1, 0, 9, hb)
            for ly in (0, 1, 2, 3, 4):
                hu(ly, -1, 10, hb)
            hu(5, 0, 9, hb)
            hu(0, 2, 3, hh_); hu(-1, 3, 3, hh_)
        elif style == 'curly':
            for lx in (2, 3, 5, 6, 8):
                hu(-1, lx, lx, hb)
            hu(1, -1, -1, hb); hu(2, -1, -1, hb); hu(1, 10, 10, hb); hu(2, 10, 10, hb)
            for lx in (1, 4, 7):
                hu(3, lx, lx, hs); hu(5, lx + 1, lx + 1, hs)
    else:   # sidan
        if style == 'bald':
            for ly in (3, 4, 5):
                hu(ly, 0, 3, hb)
            hu(6, 1, 2, hb)
            hu(1, 5, 6, SKIN[max(si - 1, 0)] if si else WHITE)
        elif style == 'buzz':
            cap(0, 1)
            for ly in (2, 3, 4):
                hu(ly, 0, 3, hb)
            hu(2, 4, 5, hb)
        else:
            cap(0, 2)
            for ly in (3, 4, 5):
                hu(ly, 0, 3, hb)
            hu(6, 0, 2, hb)
            hu(3, 4, 4, hb)
            hu(1, 4, 5, hh_)
        if style == 'side':
            hu(3, 4, 8, hb); hu(2, 6, 7, hs)
        elif style == 'short':
            hu(3, 9, 9, hb)
        elif style == 'bowl':
            hu(3, 0, 9, hb); hu(4, 0, 4, hb); hu(5, 0, 3, hb)
        elif style == 'spiky':
            for lx in (1, 3, 5, 7):
                hu(-1, lx, lx, hb)
            hu(-1, 8, 9, hb); hu(-2, 6, 6, hb); hu(3, 8, 9, hb); hu(2, 10, 10, hb)
        elif style == 'long':
            for ly in range(3, 9):
                hu(ly, 0, 3, hb)
            for ly in range(7, 12):
                hu(ly, 0, 3, hb)
            hu(11, 0, 3, hs)
            hu(3, 4, 5, hb); hu(3, 9, 9, hb)
            hu(6, 2, 2, hs); hu(8, 1, 1, hs)
        elif style == 'bob':
            hu(3, 0, 9, hb)
            for ly in range(3, 8):
                hu(ly, -1 if ly >= 5 else 0, 4, hb)
            hu(7, -1, 4, hs)
        elif style == 'ponytail':
            hu(3, 8, 9, hb)
            for ly in range(1, 8):
                hu(ly, -1, -1, hb)
            for ly in range(3, 8):
                hu(ly, -2, -2, hb)
            hu(7, -2, -1, hs)
            ac = RAMP[spec.get('accent', 'red')][0]
            hu(2, 0, 0, ac)
        elif style == 'pigtails':
            hu(3, 8, 9, hb)
            for ly in range(5, 10):
                hu(ly, -1, 1, hb)
            hu(6, -2, -2, hb); hu(7, -2, -2, hb); hu(8, -2, -2, hb)
            hu(9, -1, 1, hs)
            ac = RAMP[spec.get('accent', 'red')][0]
            hu(4, 0, 1, ac)
        elif style == 'puffs':
            hu(3, 9, 9, hb)
            for ly in (-1, 0, 1):
                hu(ly, 0, 2, hb)
            hu(-2, 0, 2, hb); hu(0, -1, -1, hb); hu(-1, -1, -1, hb)
            hu(-1, 1, 1, hh_)
        elif style == 'bun':
            hu(3, 9, 9, hb)
            hu(-2, 1, 4, hb); hu(-1, 1, 4, hb); hu(-2, 2, 2, hh_)
            hu(0, 2, 4, hs)
        elif style == 'afro':
            hu(-2, 2, 7, hb)
            hu(-1, 0, 9, hb)
            for ly in (0, 1, 2):
                hu(ly, -1, 10, hb)
            for ly in (3, 4):
                hu(ly, -1, 4, hb)
            hu(5, 0, 3, hb)
            hu(3, 9, 10, hb)
            hu(0, 3, 4, hh_); hu(-1, 4, 4, hh_)
        elif style == 'curly':
            for lx in (1, 2, 4, 5, 7, 8):
                hu(-1, lx, lx, hb)
            for ly in (1, 2, 3, 4):
                hu(ly, -1, -1, hb)
            hu(3, 5, 5, hb); hu(3, 8, 9, hb); hu(2, 10, 10, hb)
            hu(4, 2, 2, hs); hu(5, 1, 1, hs)

    # ------------------------------------------------------------------ accessoarer pa huvudet
    if 'cap' in acc:
        cb, cs = RAMP[spec.get('capc', 'red')]
        hu(-1, 2, 7, cb)
        cap(0, 2, cb)
        if view == 'front':
            hu(3, 0, 9, cs); hu(2, 0, 9, cb)
            hu(1, 4, 5, WHITE)
            hu(4, 1, 8, cs) if False else None
        elif view == 'back':
            hu(3, 0, 9, cb); hu(3, 3, 6, cs); hu(2, 4, 5, cs) if False else None
        else:
            hu(3, 0, 4, cb)
            hu(3, 5, 11, cs)
            hu(1, 7, 7, WHITE)
    if 'beanie' in acc:
        cb, cs = RAMP[spec.get('capc', 'blue')]
        hu(-1, 2, 7, cb)
        cap(0, 1, cb)
        hu(2, 0, 9, cs); hu(3, 0, 9, cs)
        hu(-1, 3, 3, WHITE) if False else None
        for lx in range(0, 10, 2):
            hu(3, lx, lx, cb)
        if view == 'side':
            pass
    if 'hairnet' in acc:
        nc, nd = h('a6d8f0'), h('5fa8e0')
        hu(-2, 2, 7, nc); hu(-1, 0, 9, nc)
        for ly in (0, 1):
            hu(ly, -1, 10, nc)
        hu(2, 0, 9, nd)
        if view == 'back':
            hu(2, -1, 10, nc); hu(3, 0, 9, nc); hu(4, 0, 9, nd)
        if view == 'side':
            hu(2, -1, 9, nc); hu(3, -1, 3, nc); hu(4, 0, 3, nd); hu(2, 5, 9, nd); hu(3, 4, 4, nd)
        for lx, ly in ((1, -1), (4, 0), (7, -1), (9, 1), (0, 1), (5, -2), (3, 1), (6, 1)):
            hu(ly, lx, lx, WHITE)
    if 'nursecap' in acc:
        if view == 'side':
            hu(-1, 4, 7, WHITE); hu(0, 4, 7, WHITE); hu(0, 6, 6, h('3aa89a'))
        else:
            hu(-1, 3, 6, WHITE); hu(0, 2, 7, WHITE)
            if view == 'front':
                hu(0, 4, 5, h('3aa89a'))
            else:
                hu(0, 2, 7, LGREY)
    if 'headband' in acc:
        ac = RAMP[spec.get('accent', 'red')][0]
        hm(1, 0, 9, ac)
    if 'bow' in acc:
        ab, as_ = RAMP[spec.get('accent', 'red')]
        if view == 'front':
            hu(-1, 6, 6, ab); hu(0, 6, 6, ab); hu(-1, 8, 8, ab); hu(0, 8, 8, ab); hu(0, 7, 7, as_)
        elif view == 'back':
            hu(-1, 1, 1, ab); hu(0, 1, 1, ab); hu(-1, 3, 3, ab); hu(0, 3, 3, ab); hu(0, 2, 2, as_)
        else:
            hu(-1, 3, 3, ab); hu(0, 3, 3, ab); hu(-1, 5, 5, ab); hu(0, 5, 5, ab); hu(0, 4, 4, as_)
    if 'headphones' in acc:
        ab, as_ = RAMP[spec.get('accent', 'red')]
        band = h('615a52')
        if view in ('front', 'back'):
            hu(-1, 1, 8, band); hu(0, 0, 0, band); hu(0, 9, 9, band); hu(1, -1, -1, band); hu(1, 10, 10, band)
            hu(2, -1, -1, band); hu(2, 10, 10, band)
            for ly in (3, 4, 5):
                hu(ly, -1, 0, ab); hu(ly, 9, 10, ab)
            hu(5, -1, 0, as_); hu(5, 9, 10, as_)
        else:
            for ly in (-1, 0, 1, 2):
                hu(ly, 3, 4, band)
            for ly in (3, 4, 5):
                hu(ly, 2, 5, ab)
            hu(6, 3, 4, as_); hu(4, 3, 4, as_)
    if 'glasses' in acc and view != 'back':
        fc = RAMP[spec['frames']][1] if spec.get('frames') else OUT2
        lens = h('a6d8f0')
        if view == 'front':
            for lx in (1, 3, 6, 8):
                hu(4, lx, lx, lens); hu(5, lx, lx, lens)
            hu(3, 1, 3, fc); hu(3, 6, 8, fc)
            hu(4, 4, 5, fc)
            hu(4, 0, 0, fc); hu(4, 9, 9, fc)
            hu(6, 1, 1, skin); hu(6, 8, 8, skin)
        else:
            hu(4, 6, 6, lens); hu(5, 6, 6, lens); hu(4, 8, 8, lens); hu(5, 8, 8, lens)
            hu(3, 6, 8, fc); hu(4, 3, 5, fc)
    if 'goggles' in acc:
        fc = h('ee7b3a')
        lens = h('a6d8f0')
        if view == 'front':
            hu(3, 0, 9, fc)
            for lx in (1, 3, 6, 8):
                hu(4, lx, lx, lens); hu(5, lx, lx, lens)
            hu(4, 0, 0, fc); hu(4, 9, 9, fc); hu(5, 0, 0, fc); hu(5, 9, 9, fc)
            hu(4, 4, 5, fc); hu(5, 4, 5, fc)
            hu(6, 1, 3, fc); hu(6, 6, 8, fc)
        elif view == 'back':
            hu(4, 0, 9, fc)
        else:
            hu(3, 5, 9, fc); hu(4, 0, 5, fc)
            hu(4, 6, 6, lens); hu(5, 6, 6, lens); hu(4, 8, 8, lens); hu(5, 8, 8, lens)
            hu(4, 9, 9, fc); hu(5, 9, 9, fc); hu(5, 5, 5, fc); hu(6, 6, 8, fc)

    c.outline(OUT)
    return c


VIEWS = ('front', 'back', 'side')
POSES = ('stand', 'walk1', 'walk2', 'work')


def sheet(spec):
    s = Canvas(64, 72)
    for r, v in enumerate(VIEWS):
        for k, p in enumerate(POSES):
            s.blit(draw(spec, v, p), k * 16, r * 24)
    return s


# ---------------------------------------------------------------------- figurerna
def S(**kw):
    return kw


CHARS = {
    # ---- elever
    'student_01': S(skin=0, hair=('dbrown', 'short'), top='hoodie', c1='red', bottom=('pants', 'royal'),
                    shoes='white', acc=('backpack',), bag='green'),
    'student_02': S(skin=2, hair=('black', 'afro'), top='tee', c1='yellow', c2='orange', print='stripe',
                    bottom=('shorts', 'royal'), socks=True, shoes='red'),
    'student_03': S(skin=0, hair=('lblond', 'pigtails'), top='dress', c1='pink', c2='white', print='dots',
                    bottom=('skirt', 'pink'), socks=True, shoes='dred', accent='blue'),
    'student_04': S(skin=1, hair=('ginger', 'side'), top='plaid', c1='green', c2='yellow',
                    bottom=('pants', 'tan'), shoes='dbrown', acc=('glasses', 'freckles')),
    'student_05': S(skin=3, hair=('black', 'ponytail'), top='track', c1='teal', bottom=('pants', 'dteal'),
                    shoes='white', accent='yellow'),
    'student_06': S(skin=0, hair=('brown', 'bowl'), top='tee', c1='blue', c2='white', print='band',
                    bottom=('shorts', 'charcoal'), socks=True, shoes='orange', acc=('backpack',), bag='orange'),
    'student_07': S(skin=4, hair=('black', 'puffs'), top='dress', c1='yellow', c2='orange',
                    bottom=('skirt', 'yellow'), tights='violet', shoes='white', acc=('bow',), accent='pink'),
    'student_08': S(skin=1, hair=('blond', 'long'), top='hoodie', c1='violet', bottom=('pants', 'navy'),
                    shoes='pink', acc=('headphones',), accent='teal'),
    'student_09': S(skin=2, hair=('dbrown', 'curly'), top='plaid', c1='red', c2='navy',
                    bottom=('pants', 'royal'), shoes='charcoal', acc=('backpack',), bag='blue'),
    'student_10': S(skin=0, hair=('ginger', 'spiky'), top='track', c1='red', bottom=('pants', 'dred'),
                    shoes='white', acc=('freckles',), mouth='grin'),
    'student_11': S(skin=1, hair=('blueblack', 'bob'), top='sweater', c1='teal', c2='white', print='zig',
                    bottom=('skirt', 'navy'), tights='charcoal', shoes='dred', acc=('glasses',), frames='red'),
    'student_12': S(skin=3, hair=('black', 'short'), top='tee', c1='lime', c2='forest', print='star',
                    bottom=('shorts', 'tan'), socks=True, shoes='blue', acc=('cap', 'backpack'), capc='royal',
                    bag='yellow'),
    # ---- larare
    'teacher_01': S(adult=True, skin=0, hair=('brown', 'bun'), top='cardigan', c1='pink', c2='white',
                    bottom=('skirt', 'violet'), tights='charcoal', shoes='dred', acc=('glasses',), frames='red',
                    work='raise', item='pointer'),
    'teacher_02': S(adult=True, skin=1, hair=('dbrown', 'short'), top='shirt_tie', c1='white', c2='red',
                    bottom=('pants', 'charcoal'), shoes='dbrown', acc=('moustache',), work='raise', item='chalk'),
    'teacher_03': S(adult=True, skin=0, hair=('grey', 'bald'), top='blazer', c1='brown', c2='white', tie='forest',
                    bottom=('pants', 'dbrown'), shoes='charcoal', acc=('beard', 'glasses'), work='raise',
                    item='pointer'),
    'teacher_04': S(adult=True, skin=3, hair=('black', 'afro'), top='sweater', c1='yellow', c2='orange',
                    print='zig', bottom=('pants', 'forest'), shoes='dbrown', work='raise', item='chalk'),
    'teacher_05': S(adult=True, skin=2, hair=('black', 'curly'), top='vest', c1='green', c2='white', tie='red',
                    bottom=('pants', 'tan'), shoes='dbrown', acc=('glasses',), work='raise', item='pointer'),
    'teacher_06': S(adult=True, skin=1, hair=('red', 'long'), top='blazer', c1='royal', c2='white',
                    bottom=('skirt', 'navy'), tights='charcoal', shoes='charcoal', work='raise', item='chalk'),
    # ---- personal
    'nurse': S(adult=True, skin=0, hair=('blond', 'ponytail'), top='uniform', c1='teal', bottom=('pants', 'dteal'),
               shoes='white', acc=('nursecap',), accent='red', work='clip', item='clipboard'),
    'principal': S(adult=True, skin=1, hair=('grey', 'bun'), top='blazer', c1='navy', c2='white', tie='red',
                   bottom=('skirt', 'navy'), tights='charcoal', shoes='charcoal', acc=('brows',), mouth='flat',
                   work='sit', item='paper'),
    'psychologist': S(adult=True, skin=0, hair=('dbrown', 'side'), top='cardigan', c1='tan', c2='sky',
                      bottom=('pants', 'dbrown'), shoes='charcoal', acc=('glasses', 'beard'), work='sit',
                      item='notepad'),
    'counselor': S(adult=True, skin=2, hair=('dbrown', 'long'), top='sweater', c1='pink', c2='white',
                   print='heart', bottom=('pants', 'violet'), shoes='dbrown', acc=('scarf',), scarf='yellow',
                   work='sit', item='cup'),
    'researcher': S(adult=True, skin=1, hair=('blueblack', 'spiky'), top='labcoat', c1='white', c2='teal',
                    bottom=('pants', 'charcoal'), shoes='dbrown', acc=('goggles',), work='clip', item='flask'),
    'janitor': S(adult=True, skin=0, hair=('brown', 'short'), top='overall', c1='royal', c2='tan',
                 bottom=('pants', 'royal'), shoes='dbrown', acc=('beanie', 'moustache'), capc='orange',
                 work='broom'),
    'lunch_lady': S(adult=True, skin=0, hair=('red', 'bun'), top='apron', c1='pink', c2='white',
                    bottom=('skirt', 'pink'), tights='lgrey', shoes='white', acc=('hairnet',), mouth='grin',
                    work='clip', item='pot'),
}


def build():
    out = {}
    for name, spec in CHARS.items():
        s = sheet(spec)
        save(s, 'chars/%s.png' % name)
        out[name] = 'chars/%s.png' % name
    return out


def zoom(names, K=10, fn='b-zoom.png'):
    im = Image.new('RGBA', (len(names) * (64 * K + 10) + 10, 72 * K + 20), h('e6e0d4'))
    for i, nme in enumerate(names):
        im.alpha_composite(up(sheet(CHARS[nme]), K), (10 + i * (64 * K + 10), 10))
    im.save(os.path.join(PREV, fn))


def preview():
    os.makedirs(PREV, exist_ok=True)
    names = list(CHARS)
    K = 4
    cols = 5
    rows = (len(names) + cols - 1) // cols
    cw, ch = 64 * K + 16, 72 * K + 26
    im = Image.new('RGBA', (cols * cw + 16, rows * ch + 16), h('d8d2c4'))
    d = ImageDraw.Draw(im)
    f = font(12)
    for i, nme in enumerate(names):
        x = 16 + (i % cols) * cw
        y = 8 + (i // cols) * ch
        # schackruta sa att konturen syns mot bade ljust och morkt
        d.rectangle([x, y + 18, x + 64 * K - 1, y + 18 + 72 * K - 1], fill=h('efe9dc'))
        d.rectangle([x + 32 * K, y + 18, x + 64 * K - 1, y + 18 + 72 * K - 1], fill=h('8fa7a0'))
        sh_ = up(sheet(CHARS[nme]), K)
        im.alpha_composite(sh_, (x, y + 18))
        d.text((x, y + 2), nme, fill=(40, 30, 45, 255), font=f)
    im.save(os.path.join(PREV, 'b-chars.png'))

    # gacykeln: steg1, sta, steg2, sta for tre riktningar + arbetsrutan
    pick = ['student_01', 'student_03', 'student_07', 'student_10', 'teacher_01', 'teacher_03', 'nurse', 'janitor']
    K = 6
    seq = ['walk1', 'stand', 'walk2', 'stand']
    w = (len(seq) * 3 + 3) * 16 * K + 5 * 12
    im = Image.new('RGBA', (w + 16, len(pick) * (24 * K + 10) + 30), h('e6e0d4'))
    d = ImageDraw.Draw(im)
    d.text((8, 4), 'gacykel: steg1 - sta - steg2 - sta   (framifran | bakifran | fran hoger)   + arbetsrutan x3', fill=(40, 30, 45, 255), font=f)
    for j, nme in enumerate(pick):
        y = 24 + j * (24 * K + 10)
        x = 8
        for v in VIEWS:
            for p in seq:
                im.alpha_composite(up(draw(CHARS[nme], v, p), K), (x, y))
                x += 16 * K
            x += 12
        for v in VIEWS:
            im.alpha_composite(up(draw(CHARS[nme], v, 'work'), K), (x, y))
            x += 16 * K
    im.save(os.path.join(PREV, 'b-walk.png'))

    # animerad gif (for manniskor): alla figurer gar at alla hall
    frames = []
    K = 4
    for t in range(4):
        fr = Image.new('RGBA', (len(names) * 17 * K + 8, 3 * 25 * K + 8), h('e6e0d4'))
        for i, nme in enumerate(names):
            for r, v in enumerate(VIEWS):
                fr.alpha_composite(up(draw(CHARS[nme], v, seq[t]), K), (4 + i * 17 * K, 4 + r * 25 * K))
        frames.append(fr.convert('P', palette=Image.ADAPTIVE))
    frames[0].save(os.path.join(PREV, 'b-walk.gif'), save_all=True, append_images=frames[1:], duration=160, loop=0)


if __name__ == '__main__':
    build()
    preview()
    print('figurer klara:', len(CHARS))
