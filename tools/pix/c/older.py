# -*- coding: utf-8 -*-
"""Aldre elever, studenter, professorer och forelasningssalens mobler - School Tycoon (grafiker C).

Figurark (samma uppstallning som B:s ark, men hogre rutor, fotterna pa rutans nedersta rad):
  teen_01..10       64 x 84   rutan 16 x 28   3 rader
  uni_01..08        64 x 90   rutan 16 x 30   3 rader
  professor_01..04  64 x 120  rutan 16 x 30   4 rader
Kolumner: 0 sta, 1 ga steg 1, 2 ga steg 2, 3 sitter.
Rader:    0 framifran, 1 bakifran, 2 fran hoger, (professor) 3 skriver pa tavlan bakifran, 4 rutor.

Huvud, har och huvudbonader lanas fran B:s generator (tools/pix/b/chars.py) sa att stilen ar exakt
densamma. Kroppen ritas har, eftersom den ar langre.

Mobler i assets/lecture/: lecture_board, lecture_board_clean, lectern, lecture_row, lecture_row_back,
projector_screen.

Kor:  python tools/pix/c/older.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', 'b'))

import pal as P                      # C:s palett och duk (hexstrangar) - moblerna
import common as B                   # B:s duk och fargskalor (RGBA) - figurerna
import chars as BCH                  # B:s figurgenerator - huvudena
from PIL import Image, ImageDraw

h = B.h
OUT = B.OUT
SKIN, RAMP, HAIR = B.SKIN, B.RAMP, B.HAIR
WHITE, LGREY, GREY, DGREY = h('fbf7ef'), h('e6e0d4'), h('c4bdb0'), h('948c80')
SENT = (255, 0, 255, 255)
RAMP['_k'] = (SENT, SENT)

CELL = {'teen': 28, 'uni': 30, 'prof': 30}
TORSO = {'teen': 7, 'uni': 8, 'prof': 8}
SITDROP = {'teen': 4, 'uni': 5, 'prof': 5}
HY = 3                               # huvudets oversta rad i rutan (sta)
SHORT_SLEEVE = ('tee', 'dress')
HEAD_KEYS = ('accent', 'capc', 'frames', 'mouth')
HEAD_ACC = ('glasses', 'beard', 'moustache', 'cap', 'beanie', 'headphones', 'bow', 'headband', 'freckles', 'brows')


# ---------------------------------------------------------------------- huvudet (fran B)
def head_px(spec, view):
    """Huvudets pixlar som {(x, y rel. huvudets topp): farg}, utan kontur."""
    hs = dict(adult=True, skin=spec['skin'], hair=spec['hair'], top='sweater', print='stripes',
              c1='_k', c2='_k', bottom=('pants', '_k'), shoes='_k',
              acc=tuple(a for a in spec.get('acc', ()) if a in HEAD_ACC))
    for k in HEAD_KEYS:
        if k in spec:
            hs[k] = spec[k]
    keep = B.Canvas.outline
    B.Canvas.outline = lambda self, *a, **k: self
    try:
        c = BCH.draw(hs, view, 'stand')
    finally:
        B.Canvas.outline = keep
    out = {}
    for y in range(0, 17):           # B:s vuxna: huvud rad 3..11, langt har ner till rad 15
        for x in range(16):
            col = c.p[y][x]
            if col is None or col == SENT:
                continue
            out[(x, y - 3)] = col
    return out


# ---------------------------------------------------------------------- kroppen
def draw(spec, view, pose):
    kind = spec['kind']
    H = CELL[kind]
    c = B.Canvas(16, H)
    px, hline, rect = c.px, c.hline, c.rect
    th = spec.get('th', TORSO[kind])
    walk = pose in ('walk1', 'walk2')
    sit = pose == 'sit'
    write = pose.startswith('write')
    dy = 1 if walk else (SITDROP[kind] if sit else 0)
    hy = HY + dy
    t0 = hy + 9
    t1 = t0 + th - 1
    L0 = t1 + 1
    BOT = H - 1
    n = BOT - L0                      # benrader utan skoraden

    si = spec['skin']
    skin, skin_s = SKIN[si], SKIN[si + 1]
    top = spec['top']
    c1, c1s = RAMP[spec['c1']]
    c2, c2s = RAMP[spec.get('c2', 'white')]
    bkind, bname = spec['bottom']
    pb, ps = RAMP[bname]
    shoe = RAMP[spec.get('shoes', 'charcoal')][0]
    sole = spec.get('sole', False)
    acc = spec.get('acc', ())
    tights = RAMP[spec['tights']] if spec.get('tights') else None
    socks = spec.get('socks', False)
    cuff = RAMP[spec['cuff']][0] if spec.get('cuff') else None
    sl = 0
    if bkind == 'skirt':
        sl = spec.get('sl', 3 if kind == 'teen' else 4)
    hem = spec.get('hem', 0)          # kavaj/kofta som gar ner over hoften
    item = spec.get('item')
    patch = RAMP[spec['patch']][0] if spec.get('patch') else None
    tweed = spec.get('tweed', False)

    def legcol(i, far=False, m=None):
        m = n if m is None else m
        if bkind == 'pants':
            if cuff and i == m - 1 - (1 if sole else 0):
                return cuff
            return ps if far else pb
        if bkind == 'shorts' and i < 3:
            return ps if far else pb
        if tights:
            return tights[1] if far else tights[0]
        if socks and i >= m - 1 - (1 if sole else 0):
            return LGREY if far else WHITE
        return skin_s if far else skin

    def shoes(y, a, b):
        """Sko pa rad y (med vit sula: skon en rad upp och sulan pa rad y)."""
        if sole:
            hline(y - 1, a, b, shoe)
            hline(y, a, b, WHITE)
        else:
            hline(y, a, b, shoe)

    # ------------------------------------------------------------------ ben
    def legs_front():
        lift = {'walk1': (0, 1), 'walk2': (1, 0)}.get(pose, (0, 0))
        for k, (a, b) in enumerate(((5, 6), (9, 10))):
            m = n - lift[k]
            for i in range(m):
                hline(L0 + i, a, b, legcol(i, m=m))
            shoes(L0 + m, a, b)
            if walk and not lift[k]:
                px(a - 1 if k == 0 else b + 1, L0 + m, WHITE if sole else shoe)
        if bkind in ('pants', 'shorts'):
            hline(L0, 7, 8, ps)
            if not sit:
                hline(L0 + 1, 7, 8, ps) if bkind == 'pants' and kind != 'teen' else None
        for j in range(min(sl, n)):
            hline(L0 + j, 4, 11, pb)
            if j == min(sl, n) - 1:
                hline(L0 + j, 4, 11, ps)
            else:
                px(11, L0 + j, ps)

    def legs_side():
        if sit:
            for y in range(L0, BOT):
                hline(y, 10, 11, legcol(y - L0 + 2))
            shoes(BOT, 10, 12)
            return

        def straight():
            for i in range(n):
                hline(L0 + i, 7, 9, legcol(i))
            shoes(BOT, 7, 10)

        def fwd(far):
            o = 0
            for i in range(n):
                o = (i * 2 + (n - 1) // 2) // max(1, n - 1)
                hline(L0 + i, 7 + o, 9 + o, legcol(i, far))
            shoes(BOT, 7 + o, 10 + o)

        def back(far):
            o = 0
            for i in range(n - 1):
                o = (i * 2 + (n - 2) // 2) // max(1, n - 2)
                hline(L0 + i, 6 - o, 8 - o, legcol(i, far, n - 1))
            shoes(L0 + n - 1, 3, 5)

        if pose == 'walk1':
            back(True); fwd(False)
        elif pose == 'walk2':
            fwd(True); back(False)
        else:
            straight()
        for j in range(min(sl, n)):
            hline(L0 + j, 5 if walk else 6, 10, pb)
            px(5 if walk else 6, L0 + j, ps)
            if j == min(sl, n) - 1:
                hline(L0 + j, 5 if walk else 6, 10, ps)

    # ------------------------------------------------------------------ armar
    def sleeve(i):
        if top in SHORT_SLEEVE and i >= 2:
            return skin
        if top == 'vest':
            return c2s
        if top == 'plaid':
            return c1s if i % 2 == 0 else c2
        if top == 'tee_long':
            return c2s
        if patch and view != 'front' and i == th // 2:
            return patch
        return c1s

    def arm_front(x, length, start=0):
        for i in range(start, length - 1):
            px(x, t0 + i, sleeve(i))
        px(x, t0 + length - 1, skin)

    # ------------------------------------------------------------------ overkropp
    def T(tx, ty, col):
        px(5 + tx, t0 + ty, col)

    def weave(x0, x1):
        if not tweed:
            return
        for y in range(t0, t1 + 1):
            for x in range(x0, x1 + 1):
                if c.get(x, y) == c1 and (x + 2 * y) % 4 == 0:
                    px(x, y, c1s)

    def torso_front():
        rect(5, t0, 10, t1, c1)
        if top in ('tee', 'tee_long', 'dress'):
            T(2, 0, skin); T(3, 0, skin)
            pr = spec.get('print')
            if pr == 'stripe':
                for ty in range(1, th, 2):
                    for tx in range(6):
                        T(tx, ty, c2)
            elif pr == 'band':
                for tx in range(6):
                    T(tx, 2, c2); T(tx, 3, c2)
            elif pr == 'logo':
                T(2, 2, c2); T(3, 2, c2); T(2, 3, c2); T(3, 3, c2)
            if top == 'dress':
                T(1, 0, skin); T(4, 0, skin)
                for tx in range(6):
                    T(tx, th - 2, c1s)
        elif top == 'hoodie':
            for tx in range(6):
                T(tx, 0, c1s)
            T(2, 0, skin); T(3, 0, skin)
            T(2, 1, WHITE); T(3, 1, WHITE); T(2, 2, WHITE)
            for tx in range(1, 5):
                T(tx, th - 3, c1s); T(tx, th - 2, c1s)
            if spec.get('print') == 'logo':
                T(1, 2, c2) if False else None
        elif top == 'jacket':
            for ty in range(th):
                T(2, ty, c2); T(3, ty, c2)
                T(1, ty, c1s); T(4, ty, c1s)
            T(2, 0, skin); T(3, 0, skin)
            T(1, 0, c1); T(4, 0, c1)
            for tx in (0, 1, 4, 5):
                T(tx, th - 1, c1s)
        elif top == 'plaid':
            for ty in range(th):
                for tx in range(6):
                    if ty % 2 == 1:
                        T(tx, ty, c1s)
                    if tx in (1, 4):
                        T(tx, ty, c2 if ty % 2 == 0 else c1s)
            T(2, 0, WHITE); T(3, 0, WHITE)
        elif top == 'sweater':
            for tx in range(1, 5):
                T(tx, 0, c2)
            pat = spec.get('print')
            if pat == 'zig':
                for tx in range(6):
                    T(tx, 2 if tx % 2 == 0 else 3, c2)
            elif pat == 'stripes':
                for ty in range(2, th - 1, 2):
                    for tx in range(6):
                        T(tx, ty, c2)
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'turtleneck':
            for tx in range(1, 5):
                T(tx, 0, c1s)
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'shirt':
            T(1, 0, WHITE); T(4, 0, WHITE)
            T(2, 0, skin); T(3, 0, skin)
            for ty in range(1, th):
                T(3, ty, c1s)
        elif top == 'blazer':
            for ty in range(0, 4):
                T(2, ty, c2); T(3, ty, c2)
            tie = spec.get('tie')
            if tie:
                tb = RAMP[tie][0]
                for ty in range(1, 4):
                    T(2, ty, tb); T(3, ty, tb)
            bow = spec.get('bowtie')
            if bow:
                bb = RAMP[bow]
                T(1, 0, bb[0]); T(2, 0, bb[1]); T(3, 0, bb[1]); T(4, 0, bb[0])
            else:
                T(1, 0, c1s); T(4, 0, c1s)
            T(1, 1, c1s); T(4, 1, c1s); T(1, 2, c1s); T(4, 2, c1s)
            T(2, 3, c1s) if not tie else None
            T(3, 4, c1s)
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
            if spec.get('brooch'):
                T(4, 1, RAMP[spec['brooch']][0])
        elif top == 'vest':
            T(2, 0, c2); T(3, 0, c2); T(2, 1, c2); T(3, 1, c2)
            T(1, 0, c2); T(4, 0, c2)
            bow = spec.get('bowtie')
            if bow:
                bb = RAMP[bow]
                T(1, 0, bb[0]); T(2, 0, bb[1]); T(3, 0, bb[1]); T(4, 0, bb[0])
            if spec.get('tie'):
                tb = RAMP[spec['tie']][0]
                T(2, 1, tb); T(3, 1, tb)
            T(1, 1, c1s); T(4, 1, c1s)
            if spec.get('print') == 'argyle':
                for ty in range(3, th - 1, 2):
                    T(1, ty, c1s); T(4, ty, c1s); T(2, ty + 1 if ty + 1 < th - 1 else ty, c1s)
            for tx in range(6):
                T(tx, th - 1, c1s)
        weave(5, 10)

    def torso_back():
        rect(5, t0, 10, t1, c1)
        if top in ('tee', 'tee_long', 'dress'):
            pr = spec.get('print')
            if pr == 'stripe':
                for ty in range(1, th, 2):
                    for tx in range(6):
                        T(tx, ty, c2)
            elif pr == 'band':
                for tx in range(6):
                    T(tx, 2, c2); T(tx, 3, c2)
            if top == 'dress':
                T(2, 0, skin); T(3, 0, skin)
                for tx in range(6):
                    T(tx, th - 2, c1s)
        elif top == 'hoodie':
            for tx in range(0, 6):
                T(tx, 0, c1s)
            for tx in range(1, 5):
                T(tx, 1, c1s); T(tx, 2, c1s)
            T(2, 3, c1s); T(3, 3, c1s)
            T(2, 1, c1); T(3, 1, c1)
        elif top == 'jacket':
            for tx in range(1, 5):
                T(tx, 0, c1s)
            for tx in range(6):
                T(tx, th - 1, c1s)
            T(1, 2, c1s); T(2, 2, c1s); T(3, 2, c1s); T(4, 2, c1s)
        elif top == 'plaid':
            for ty in range(th):
                for tx in range(6):
                    if ty % 2 == 1:
                        T(tx, ty, c1s)
                    if tx in (1, 4):
                        T(tx, ty, c2 if ty % 2 == 0 else c1s)
        elif top == 'sweater':
            for tx in range(1, 5):
                T(tx, 0, c2)
            pat = spec.get('print')
            if pat == 'zig':
                for tx in range(6):
                    T(tx, 2 if tx % 2 == 0 else 3, c2)
            elif pat == 'stripes':
                for ty in range(2, th - 1, 2):
                    for tx in range(6):
                        T(tx, ty, c2)
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'turtleneck':
            for tx in range(1, 5):
                T(tx, 0, c1s)
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'shirt':
            T(2, 0, WHITE); T(3, 0, WHITE); T(1, 0, WHITE); T(4, 0, WHITE)
            T(2, 2, c1s); T(3, 2, c1s)
        elif top == 'blazer':
            T(2, 0, c2); T(3, 0, c2)
            for tx in range(6):
                T(tx, th - 1, c1s)
            for ty in range(th - 4, th - 1):
                T(3, ty, c1s)
        elif top == 'cardigan':
            T(2, 0, c2); T(3, 0, c2)
            for tx in range(6):
                T(tx, th - 1, c1s)
        elif top == 'vest':
            T(1, 0, c2); T(2, 0, c2); T(3, 0, c2); T(4, 0, c2)
            for tx in range(6):
                T(tx, th - 1, c1s)
        weave(5, 10)

    def torso_side():
        rect(6, t0, 10, t1, c1)

        def S(x, ty, col):
            px(x, t0 + ty, col)
        if top in ('tee', 'tee_long', 'dress'):
            pr = spec.get('print')
            if pr == 'stripe':
                for ty in range(1, th, 2):
                    hline(t0 + ty, 6, 10, c2)
            elif pr == 'band':
                hline(t0 + 2, 6, 10, c2); hline(t0 + 3, 6, 10, c2)
            elif pr == 'logo':
                S(10, 2, c2); S(10, 3, c2)
            if top == 'dress':
                hline(t1 - 1, 6, 10, c1s)
        elif top == 'hoodie':
            S(5, 0, c1s); S(5, 1, c1s); S(5, 2, c1s); S(6, 0, c1s); S(6, 1, c1s); S(6, 2, c1s)
            S(10, 1, WHITE); S(10, 2, WHITE)
            S(9, th - 3, c1s); S(10, th - 3, c1s); S(9, th - 2, c1s); S(10, th - 2, c1s)
        elif top == 'jacket':
            for ty in range(th):
                S(10, ty, c2); S(9, ty, c1s)
            S(10, 0, c1)
            hline(t1, 6, 9, c1s)
        elif top == 'plaid':
            for ty in range(th):
                for x in range(6, 11):
                    if ty % 2 == 1:
                        S(x, ty, c1s)
                    if x in (6, 9):
                        S(x, ty, c2 if ty % 2 == 0 else c1s)
            S(10, 0, WHITE)
        elif top == 'sweater':
            S(8, 0, c2); S(9, 0, c2); S(10, 0, c2)
            pat = spec.get('print')
            if pat == 'zig':
                for x in range(6, 11):
                    S(x, 2 if x % 2 == 1 else 3, c2)
            elif pat == 'stripes':
                for ty in range(2, th - 1, 2):
                    hline(t0 + ty, 6, 10, c2)
            hline(t1, 6, 10, c1s)
        elif top == 'turtleneck':
            hline(t0, 7, 10, c1s)
            hline(t1, 6, 10, c1s)
        elif top == 'shirt':
            S(10, 0, WHITE); S(9, 0, WHITE)
            for ty in range(1, th):
                S(10, ty, c1s)
        elif top == 'blazer':
            S(10, 0, c2); S(10, 1, c2); S(10, 2, c2)
            if spec.get('tie'):
                S(10, 1, RAMP[spec['tie']][0]); S(10, 2, RAMP[spec['tie']][0])
            if spec.get('bowtie'):
                S(10, 0, RAMP[spec['bowtie']][0])
            S(9, 0, c1s); S(9, 1, c1s); S(9, 2, c1s)
            hline(t1, 6, 10, c1s)
        elif top == 'cardigan':
            for ty in range(th):
                S(10, ty, c2)
                S(9, ty, c1s)
            hline(t1, 6, 9, c1s)
        elif top == 'vest':
            S(10, 0, c2); S(9, 0, c2)
            if spec.get('bowtie'):
                S(10, 0, RAMP[spec['bowtie']][0])
            hline(t1, 6, 10, c1s)
        weave(6, 10)

    def coat_hem(x0, x1, front):
        for j in range(min(hem, n)):
            hline(L0 + j, x0, x1, c1)
            if j == hem - 1:
                hline(L0 + j, x0, x1, c1s)
            if front and top in ('blazer', 'cardigan', 'jacket'):
                px(7, L0 + j, ps if bkind == 'pants' else pb)
                px(8, L0 + j, ps if bkind == 'pants' else pb)

    bagc = RAMP[spec.get('bag', 'green')]

    # ------------------------------------------------------------------ rita kroppen
    if view in ('front', 'back'):
        legs_front()
        if hem and not sit:
            coat_hem(5, 10, view == 'front')
        (torso_front if view == 'front' else torso_back)()
        if sit and view == 'front':
            hline(t1, 5, 10, pb)
            if bkind != 'skirt':
                px(7, t1, ps); px(8, t1, ps)
        # armar
        if sit:
            if view == 'front':
                for x, hx_ in ((4, 6), (11, 9)):
                    px(x, t0, sleeve(0)); px(x, t0 + 1, sleeve(1)); px(x, t0 + 2, sleeve(2))
                    px(5 if x == 4 else 10, t0 + 3, sleeve(3))
                    px(hx_, t0 + 3, skin)
                if item == 'laptop':
                    rect(6, t0 + 1, 9, t0 + 3, DGREY)
                    hline(t0 + 1, 6, 9, GREY)
                    px(7, t0 + 2, WHITE); px(8, t0 + 2, WHITE)
                    hline(t0 + 4, 6, 9, GREY)
                elif item == 'book':
                    rect(6, t0 + 2, 9, t0 + 3, WHITE); px(7, t0 + 3, GREY); px(8, t0 + 2, LGREY)
                else:
                    px(9, t0 + 2, h('ffd95c'))
            else:
                for x in (4, 11):
                    px(x, t0, sleeve(0)); px(x, t0 + 1, sleeve(1)); px(x, t0 + 2, sleeve(2)); px(x, t0 + 3, sleeve(3))
        elif write:
            arm_front(4, th)
        else:
            la = {'walk1': (th - 1, th), 'walk2': (th, th - 1)}.get(pose, (th, th))
            arm_front(4, la[0])
            arm_front(11, la[1])
            if item in ('laptop', 'book') and view == 'front':
                ic = (GREY, DGREY) if item == 'laptop' else RAMP[spec.get('itemc', 'red')]
                rect(8, t0 + 3, 11, t0 + 5, ic[0])
                hline(t0 + 5, 8, 11, ic[1]); px(11, t0 + 3, ic[1]); px(11, t0 + 4, ic[1])
                if item == 'book':
                    hline(t0 + 4, 8, 10, WHITE)
                px(11, t0 + 6, skin); px(10, t0 + 6, skin)
                for i in range(7, th):
                    px(11, t0 + i, None)
            elif item in ('laptop', 'book'):
                ic = (GREY, DGREY) if item == 'laptop' else RAMP[spec.get('itemc', 'red')]
                px(4, t0 + 3, ic[1]); px(4, t0 + 4, ic[1]); px(4, t0 + 5, ic[1])
                px(4, t0 + 6, skin)
                for i in range(7, th):
                    px(4, t0 + i, None)
        if 'backpack' in acc:
            bb, bs = bagc
            if view == 'front':
                for ty in range(0, 4):
                    px(5, t0 + ty, bb); px(10, t0 + ty, bs)
            else:
                rect(5, t0 + 1, 10, t1 - 1, bb)
                hline(t0, 6, 9, bb)
                rect(6, t0 + 3, 9, t1 - 1, bs)
                hline(t0 + 3, 6, 9, bb)
                px(7, t0, bs); px(8, t0, bs)
                px(10, t0 + 1, bs); px(10, t0 + 2, bs)
                px(7, t0 + 5, bb) if th > 7 else None
        if 'tote' in acc and not sit:
            bb, bs = bagc
            if view == 'front':
                for ty in range(0, th - 3):
                    px(5, t0 + ty, bs)
                rect(2, t1 - 2, 4, t1 + 1, bb); hline(t1 + 1, 2, 4, bs); px(3, t1 - 1, bs)
            else:
                for ty in range(0, th - 3):
                    px(10, t0 + ty, bs)
                rect(11, t1 - 2, 13, t1 + 1, bb); hline(t1 + 1, 11, 13, bs); px(12, t1 - 1, bs)
        if 'messenger' in acc:
            bb, bs = bagc
            if view == 'front':
                for i in range(th - 1):
                    px(5 + min(5, i * 6 // (th - 1)), t0 + i, bs)
                if not sit:
                    rect(10, t1 - 1, 12, t1 + 2, bb); hline(t1 + 2, 10, 12, bs); hline(t1 - 1, 10, 12, bs)
            else:
                for i in range(th - 1):
                    px(10 - min(5, i * 6 // (th - 1)), t0 + i, bs)
                if not sit:
                    rect(3, t1 - 1, 5, t1 + 2, bb); hline(t1 + 2, 3, 5, bs); hline(t1 - 1, 3, 5, bs)
        if 'scarf' in acc:
            sb_, ss_ = RAMP[spec.get('scarf', 'yellow')]
            hline(t0, 5, 10, sb_)
            if view == 'front':
                px(9, t0 + 1, sb_); px(9, t0 + 2, sb_); px(9, t0 + 3, ss_)
            else:
                px(6, t0 + 1, ss_)
    else:   # fran hoger
        if pose == 'walk1':
            px(11, t0 + 2, sleeve(2) if top not in SHORT_SLEEVE else skin_s)
            px(11, t0 + 3, sleeve(3) if top not in SHORT_SLEEVE else skin_s)
            px(12, t0 + 4, skin_s)
        elif pose == 'walk2':
            px(5, t0 + 2, sleeve(2) if top not in SHORT_SLEEVE else skin_s)
            px(5, t0 + 3, sleeve(3) if top not in SHORT_SLEEVE else skin_s)
            px(4, t0 + 4, skin_s)
        legs_side()
        if 'backpack' in acc:
            bb, bs = bagc
            rect(3, t0 + 1, 5, t1 - 1, bb)
            for y in range(t0 + 2, t1):
                px(3, y, bs)
            hline(t1 - 1, 3, 5, bs)
            px(5, t0, bb)
        if 'messenger' in acc and not sit:
            bb, bs = bagc
            rect(4, t1 - 1, 5, t1 + 2, bb); hline(t1 + 2, 4, 5, bs)
        torso_side()
        if hem and not sit:
            for j in range(min(hem, n)):
                hline(L0 + j, 6, 9, c1)
                if j == hem - 1:
                    hline(L0 + j, 6, 9, c1s)
        if 'backpack' in acc:
            bb, bs = bagc
            px(6, t0, bb); px(7, t0, bb); px(8, t0 + 1, bb); px(8, t0 + 2, bb)
        if 'messenger' in acc:
            bs = bagc[1]
            for i in range(th - 1):
                px(10 - min(4, i * 5 // (th - 1)), t0 + i, bs)
        if sit:
            rect(6, t1 - 1, 11, t1, pb)
            hline(t1, 6, 11, ps)
        if 'scarf' in acc:
            sb_, ss_ = RAMP[spec.get('scarf', 'yellow')]
            hline(t0, 6, 10, sb_)
            px(6, t0 + 1, ss_); px(6, t0 + 2, ss_)
        # narmaste armen
        nrows = th - 2

        def sh(i):
            return (i - 1) * 2 // max(1, nrows - 1)
        if sit:
            px(7, t0 + 1, sleeve(1)); px(8, t0 + 1, sleeve(1))
            for x in range(7, 12):
                px(x, t0 + 2, sleeve(1 if x < 9 else 2))
            px(12, t0 + 2, skin)
            if item == 'laptop':
                px(13, t0, GREY); px(13, t0 + 1, GREY); px(14, t0 - 1, GREY) if False else None
                hline(t0 + 3, 11, 13, DGREY)
            elif item == 'book':
                hline(t0 + 3, 11, 13, WHITE)
            else:
                px(12, t0 + 1, h('ffd95c'))
        else:
            sgn = {'walk1': -1, 'walk2': 1}.get(pose, 0)
            last = t0 + nrows + (1 if not walk else 0)
            i = 1
            for y in range(t0 + 1, last + 1):
                s = sh(min(i, nrows)) * sgn
                col = skin if y == last else sleeve(i)
                hline(y, 7 + s, 8 + s, col)
                i += 1
            if item in ('laptop', 'book'):
                ic = (GREY, DGREY) if item == 'laptop' else RAMP[spec.get('itemc', 'red')]
                rect(10, t0 + 3, 11, t0 + 5, ic[0]); hline(t0 + 5, 10, 11, ic[1])
        if 'tote' in acc and not sit:
            bb, bs = bagc
            px(8, t0, bs)
            for y in range(t0 + 1, t1 - 2):
                px(9, y, bs)
            rect(7, t1 - 2, 10, t1 + 1, bb); hline(t1 + 1, 7, 10, bs); px(8, t1 - 1, bs); px(9, t1 - 1, bs)

    # ------------------------------------------------------------------ huvud
    for (x, y), col in head_px(spec, view).items():
        px(x, hy + y, col)
    if top == 'turtleneck':
        nk = (5, 10) if view != 'side' else (6, 10)
        for x in range(nk[0], nk[1] + 1):
            if c.get(x, hy + 8) in (skin, skin_s):
                px(x, hy + 8, c1 if view != 'back' else c1s)
    if 'earring' in acc and view == 'front':
        px(3, hy + 6, h('ffd95c')); px(12, hy + 6, h('ffd95c'))

    # ------------------------------------------------------------------ skriver pa tavlan (bakifran)
    if write:
        k = int(pose[-1])
        s0, s1, s2 = sleeve(0), sleeve(1), sleeve(2)
        chalk = WHITE
        if k == 0:        # armen hogt, kritan langst upp
            px(11, t0, s0); px(12, t0 - 1, s1); px(13, t0 - 2, s1); px(13, t0 - 3, s2); px(13, t0 - 4, s2)
            px(13, t0 - 5, skin); px(13, t0 - 6, chalk)
        elif k == 1:      # armen at hoger
            px(11, t0, s0); px(12, t0 - 1, s1); px(13, t0 - 2, s1); px(14, t0 - 3, s2)
            px(14, t0 - 4, skin); px(14, t0 - 5, chalk)
        elif k == 2:      # armen lagre
            px(11, t0, s0); px(12, t0, s1); px(13, t0 - 1, s1); px(14, t0 - 1, s2)
            px(14, t0 - 2, skin); px(14, t0 - 3, chalk)
        else:             # armen tillbaka nere till vanster
            px(11, t0, s0); px(11, t0 + 1, s1); px(12, t0 + 1, s1); px(13, t0, s2)
            px(13, t0 - 1, skin); px(13, t0 - 2, chalk)

    c.outline(OUT)
    return c


VIEWS = ('front', 'back', 'side')
POSES = ('stand', 'walk1', 'walk2', 'sit')
WRITE = ('write0', 'write1', 'write2', 'write3')


def sheet(spec):
    H = CELL[spec['kind']]
    rows = 4 if spec['kind'] == 'prof' else 3
    s = B.Canvas(64, H * rows)
    for r, v in enumerate(VIEWS):
        for k, p in enumerate(POSES):
            s.blit(draw(spec, v, p), k * 16, r * H)
    if rows == 4:
        for k, p in enumerate(WRITE):
            s.blit(draw(spec, 'back', p), k * 16, 3 * H)
    return s


def S(kind, **kw):
    kw['kind'] = kind
    return kw


CHARS = {
    # ---- tonaringar (hogstadium/gymnasium), rutan 16 x 28
    'teen_01': S('teen', skin=0, hair=('dbrown', 'side'), top='hoodie', c1='red', bottom=('pants', 'royal'),
                 shoes='charcoal', sole=True, acc=('backpack',), bag='forest'),
    'teen_02': S('teen', skin=3, hair=('black', 'long'), top='jacket', c1='blue', c2='white',
                 bottom=('skirt', 'dred'), tights='charcoal', shoes='white', acc=('earring',)),
    'teen_03': S('teen', skin=1, hair=('blond', 'short'), top='tee', c1='white', c2='navy', print='band',
                 bottom=('pants', 'navy'), cuff='sky', shoes='red', sole=True, acc=('headphones',), accent='orange'),
    'teen_04': S('teen', skin=2, hair=('black', 'short'), top='hoodie', c1='charcoal', bottom=('pants', 'grey'),
                 shoes='orange', sole=True, acc=('cap',), capc='forest'),
    'teen_05': S('teen', skin=0, hair=('ginger', 'ponytail'), top='sweater', c1='green', c2='white', print='stripes',
                 bottom=('pants', 'royal'), shoes='white', acc=('freckles', 'backpack'), bag='purple', accent='yellow'),
    'teen_06': S('teen', skin=4, hair=('black', 'afro'), top='jacket', c1='yellow', c2='charcoal',
                 bottom=('pants', 'charcoal'), shoes='white', sole=False),
    'teen_07': S('teen', skin=1, hair=('blueblack', 'bob'), top='tee', c1='violet', c2='pink', print='logo',
                 bottom=('skirt', 'navy'), socks=True, shoes='charcoal', acc=('glasses',), frames='dred'),
    'teen_08': S('teen', skin=0, hair=('lblond', 'long'), top='hoodie', c1='pink', bottom=('pants', 'sky'),
                 shoes='white', acc=('backpack',), bag='teal'),
    'teen_09': S('teen', skin=2, hair=('dbrown', 'curly'), top='plaid', c1='orange', c2='charcoal',
                 bottom=('pants', 'navy'), shoes='dbrown', acc=('messenger',), bag='tan'),
    'teen_10': S('teen', skin=3, hair=('black', 'buzz'), top='tee', c1='teal', c2='white', print='stripe',
                 bottom=('shorts', 'charcoal'), socks=True, shoes='royal', sole=True, acc=('beanie',), capc='dred'),
    # ---- universitetsstudenter, rutan 16 x 30
    'uni_01': S('uni', skin=0, hair=('brown', 'short'), top='jacket', c1='forest', c2='lgrey',
                bottom=('pants', 'navy'), shoes='dbrown', acc=('glasses', 'messenger'), bag='brown'),
    'uni_02': S('uni', skin=1, hair=('dbrown', 'bun'), top='turtleneck', c1='dred', bottom=('pants', 'charcoal'),
                shoes='white', acc=('tote',), bag='lgrey'),
    'uni_03': S('uni', skin=3, hair=('black', 'short'), top='shirt', c1='sky', bottom=('pants', 'tan'),
                shoes='dbrown', acc=('beard',), item='laptop'),
    'uni_04': S('uni', skin=0, hair=('red', 'long'), top='sweater', c1='yellow', c2='white', print='zig',
                bottom=('skirt', 'forest'), tights='charcoal', shoes='dbrown', acc=('scarf',), scarf='teal',
                item='book', itemc='royal'),
    'uni_05': S('uni', skin=4, hair=('black', 'curly'), top='hoodie', c1='royal', bottom=('pants', 'charcoal'),
                shoes='white', sole=True, acc=('backpack', 'headphones'), bag='orange', accent='lgrey'),
    'uni_06': S('uni', skin=2, hair=('blueblack', 'ponytail'), top='cardigan', c1='purple', c2='white',
                bottom=('pants', 'navy'), shoes='charcoal', acc=('glasses', 'tote'), frames='charcoal', bag='yellow',
                accent='pink'),
    'uni_07': S('uni', skin=1, hair=('blond', 'side'), top='plaid', c1='red', c2='charcoal',
                bottom=('pants', 'royal'), cuff='sky', shoes='dbrown', acc=('beard', 'beanie'), capc='charcoal',
                item='laptop'),
    'uni_08': S('uni', skin=0, hair=('dbrown', 'bob'), top='jacket', c1='tan', c2='navy',
                bottom=('pants', 'dgrey'), shoes='dred', acc=('backpack', 'freckles'), bag='navy'),
    # ---- professorer, rutan 16 x 30, 4 rader
    'professor_01': S('prof', skin=0, hair=('grey', 'side'), top='blazer', c1='brown', c2='white', tie='forest',
                      tweed=True, patch='tan', hem=1, bottom=('pants', 'charcoal'), shoes='dbrown',
                      acc=('glasses', 'brows', 'moustache')),
    'professor_02': S('prof', skin=1, hair=('dbrown', 'bun'), top='cardigan', c1='teal', c2='white', hem=1,
                      brooch='yellow', bottom=('skirt', 'navy'), sl=5, tights='charcoal', shoes='charcoal',
                      acc=('glasses',), frames='red'),
    'professor_03': S('prof', skin=3, hair=('black', 'short'), top='turtleneck', c1='charcoal',
                      bottom=('pants', 'dgrey'), shoes='charcoal', acc=('glasses',), frames='lgrey'),
    'professor_04': S('prof', skin=0, hair=('white', 'bald'), top='vest', c1='forest', c2='white', bowtie='red',
                      print='argyle', bottom=('pants', 'dbrown'), shoes='charcoal', acc=('beard', 'glasses')),
}


# ====================================================================== mobler (assets/lecture)
CH1, CH2, CHK = '#2f4a3a', '#24382d', '#cfe3d4'
F3 = {
    'E': ["###", "#..", "##.", "#..", "###"], '=': ["...", "###", "...", "###", "..."],
    'm': ["...", "##.", "###", "#.#", "#.#"], 'c': ["...", ".##", "#..", "#..", ".##"],
    'x': ["...", "#.#", ".#.", "#.#", "..."], '+': ["...", ".#.", "###", ".#.", "..."],
    'a': ["...", ".##", "#.#", "#.#", ".##"], 'b': ["#..", "##.", "#.#", "#.#", "##."],
    '2': ["##.", "..#", ".#.", "#..", "###"], 'y': ["...", "#.#", "#.#", ".#.", "#.."],
}


def chalk_text(c, x, y, s, col):
    for ch in s:
        c.art(x, y, F3[ch], {'#': col})
        x += 4


def board_base():
    c = P.C(64, 26)
    c.rect(1, 1, 62, 21, P.T2); c.hl(1, 62, 1, P.T1); c.vl(1, 1, 21, P.T1); c.hl(2, 62, 21, P.T3)
    c.vl(62, 2, 21, P.T3)
    c.rect(3, 3, 60, 19, CH1); c.hl(3, 60, 3, CH2); c.vl(3, 3, 19, CH2)
    # kritranna
    c.rect(3, 22, 60, 23, P.T3); c.hl(3, 60, 22, P.T1)
    c.hl(8, 10, 22, P.W1); c.px(14, 22, P.Y1); c.px(15, 22, P.Y1); c.px(19, 22, P.PK)
    c.rect(49, 21, 54, 22, P.W4); c.hl(49, 54, 21, P.B3)
    return c


def lecture_board_clean():
    c = board_base()
    # svaga spar efter svampen
    c.hl(9, 15, 8, CH2); c.hl(11, 19, 9, CH2); c.hl(38, 47, 14, CH2); c.hl(41, 50, 15, CH2)
    c.outline()
    return c


def lecture_board():
    c = board_base()
    # vanster: rubrik och anteckningsrader
    c.hl(6, 14, 5, P.Y1); c.hl(6, 14, 6, CH1)
    for y, segs in ((8, ((6, 9), (11, 16), (18, 19))), (10, ((6, 12), (14, 18))), (12, ((6, 8), (10, 15), (17, 20))),
                    (14, ((6, 13),)), (16, ((6, 10), (12, 17)))):
        for a, b in segs:
            c.hl(a, b, y, CHK)
    c.px(5, 10, P.PK); c.px(5, 14, P.PK)
    # mitten: en formel och en harledning under
    chalk_text(c, 24, 5, 'E=mc', P.W1)
    c.px(40, 4, P.W1); c.px(41, 5, P.W1); c.px(40, 6, P.W1); c.px(41, 6, P.W1); c.px(40, 5, CH1); c.px(41, 4, P.W1)
    c.hl(23, 42, 11, P.Y1)
    chalk_text(c, 24, 13, 'a+b=x', CHK)
    # hoger: axlar med en kurva
    c.vl(47, 5, 17, P.W1); c.hl(47, 59, 17, P.W1)
    c.px(46, 6, P.W1); c.px(48, 6, P.W1); c.px(58, 16, P.W1); c.px(58, 18, P.W1)
    for x, y in ((48, 15), (49, 15), (50, 14), (51, 13), (52, 11), (53, 9), (54, 8), (55, 7), (56, 7), (57, 8), (58, 9)):
        c.px(x, y, P.PK)
    for y in (9, 11, 13, 15):
        c.px(53, y, CHK)
    c.px(55, 5, P.Y1); c.px(56, 5, P.Y1)
    c.outline()
    return c


def lectern():
    c = P.C(16, 24)
    # lutande ovansida (lasplatta)
    c.rect(2, 3, 13, 7, P.T1); c.hl(2, 13, 3, P.FL1); c.vl(2, 3, 7, P.FL1)
    c.hl(2, 13, 8, P.T3)
    c.rect(5, 4, 10, 6, P.W1); c.hl(6, 9, 5, P.W3); c.px(10, 6, P.W2)
    # mikrofon
    c.px(12, 2, P.W5); c.px(12, 1, P.W5); c.px(11, 1, P.W4)
    # framsida
    c.rect(3, 9, 12, 20, P.T2); c.vl(3, 9, 20, P.T1); c.vl(12, 9, 20, P.T3)
    c.rect(5, 11, 10, 18, P.T3); c.rect(6, 12, 10, 18, P.T2); c.hl(6, 10, 18, P.T1) if False else None
    c.hl(5, 10, 11, P.T4); c.vl(5, 11, 18, P.T4)
    c.rect(7, 13, 8, 15, P.Y2); c.px(7, 13, P.Y1)
    # sockel
    c.rect(2, 21, 13, 22, P.T3); c.hl(2, 13, 21, P.T2); c.hl(2, 13, 22, P.T4)
    c.outline()
    return c


SEAT_X = (0, 16, 32)                 # rutans vansterkant for varje sittplats i raden


def seat_backs(full):
    """Tre faltsaten sedda bakifran: mork rygg, sits och ben."""
    l = P.C(48, 22)
    for sx in SEAT_X:
        x = sx + 3
        l.rect(x, 12, x + 9, 16, P.W5); l.hl(x, x + 9, 12, P.W4); l.hl(x, x + 9, 16, P.OUT2)
        l.vl(x + 9, 13, 15, P.OUT2); l.px(x + 1, 13, P.W4)
        l.rect(x + 1, 17, x + 8, 18, P.OUT2); l.hl(x + 1, x + 8, 17, P.W5)
        l.vl(x + 1, 19, 20, P.W5); l.vl(x + 8, 19, 20, P.W5)
    # trareling som binder ihop saten
    l.hl(1, 46, 18, P.T3)
    for sx in SEAT_X:
        l.hl(sx + 4, sx + 11, 18, P.OUT2)
    l.hl(1, 2, 17, P.T2); l.hl(45, 46, 17, P.T2)
    l.vl(1, 19, 20, P.T3); l.vl(46, 19, 20, P.T3)
    l.outline()
    return l


def desk_long():
    d = P.C(48, 22)
    d.rect(1, 1, 46, 6, P.T1); d.hl(1, 46, 1, P.FL1); d.vl(1, 1, 6, P.FL1)
    d.rect(1, 7, 46, 8, P.T2); d.hl(1, 46, 8, P.T3)
    for x in (16, 32):
        d.px(x - 1, 1, P.T1); d.vl(x - 1, 2, 6, P.T2)
    # papper, pennor och en mugg
    d.rect(4, 2, 8, 5, P.W1); d.hl(5, 7, 3, P.W3); d.hl(5, 6, 4, P.W3)
    d.pts([(10, 3), (11, 4)], P.B3)
    d.rect(20, 3, 25, 5, P.W1); d.hl(21, 24, 4, P.W3); d.px(27, 2, P.Y2); d.px(28, 3, P.Y2); d.px(29, 4, P.T4)
    d.rect(36, 2, 40, 5, P.W1); d.hl(37, 39, 3, P.W3); d.hl(37, 38, 4, P.W3)
    d.rect(42, 3, 43, 4, P.R1); d.px(42, 3, P.O1)
    # gavlar
    d.rect(1, 9, 2, 13, P.T3); d.rect(45, 9, 46, 13, P.T3); d.vl(1, 9, 13, P.T2); d.vl(45, 9, 13, P.T2)
    d.outline()
    return d


def lecture_row():
    c = P.C(48, 22)
    c.blit(desk_long())
    c.blit(seat_backs(True))
    return c


def lecture_row_back():
    """Bara saten: ritas efter de sittande, sa att ryggstodet skymmer hofter och ben."""
    return seat_backs(False)


def projector_screen():
    c = P.C(48, 26)
    c.rect(1, 1, 46, 3, P.W4); c.hl(1, 46, 1, P.W3); c.hl(1, 46, 3, P.W5)
    c.px(2, 2, P.W5); c.px(45, 2, P.W5)
    c.rect(3, 4, 44, 21, P.W1); c.vl(44, 4, 21, P.W2); c.hl(3, 44, 4, P.W3)
    # en bild pa duken: rubrik, punkter och ett stapeldiagram
    c.rect(6, 6, 22, 7, P.B3)
    for y, b in ((10, 18), (12, 15), (14, 20), (16, 13)):
        c.px(6, y, P.O1); c.hl(8, b, y, P.W3)
    c.hl(27, 41, 18, P.W4); c.vl(27, 8, 18, P.W4)
    c.rect(29, 14, 31, 17, P.B2); c.rect(33, 11, 35, 17, P.G2); c.rect(37, 8, 39, 17, P.R1)
    c.rect(3, 22, 44, 23, P.W4); c.hl(3, 44, 22, P.W3)
    c.px(23, 24, P.W5); c.px(24, 24, P.W5)
    c.outline()
    return c


FURN = {
    'lecture_board': lecture_board, 'lecture_board_clean': lecture_board_clean, 'lectern': lectern,
    'lecture_row': lecture_row, 'lecture_row_back': lecture_row_back, 'projector_screen': projector_screen,
}


# ====================================================================== bygg och forhandsvisning
def build():
    out = []
    for name, spec in CHARS.items():
        im = sheet(spec).image()
        assert B.check_alpha(im)
        out.append((B.save(im, 'chars/%s.png' % name), im.size))
    for name, fn in FURN.items():
        cv = fn()
        out.append((cv.save('lecture/%s.png' % name), (cv.w, cv.h)))
    return out


def _open(rel):
    return Image.open(os.path.join(P.ASSETS, rel.replace('/', os.sep))).convert('RGBA')


def cell(name, row, col):
    spec = CHARS[name]
    H = CELL[spec['kind']]
    return _open('chars/%s.png' % name).crop((col * 16, row * H, col * 16 + 16, row * H + H))


def preview():
    K = 4
    INK = (40, 30, 45, 255)
    f = B.font(12)
    W, Hh = 356, 500
    im = Image.new('RGBA', (W, Hh), h('d8d2c4'))
    lab = []                                           # (x, y, text) i 1x-koordinater

    # ---- 1. skala: barn, tonaring, student, professor (hela arken)
    x = 6
    for nme, rel in (('student_01', 'chars/student_01.png'), ('teen_01', 'chars/teen_01.png'),
                     ('uni_01', 'chars/uni_01.png'), ('professor_01', 'chars/professor_01.png')):
        sh_ = _open(rel)
        d = ImageDraw.Draw(im)
        d.rectangle([x, 12, x + 31, 12 + sh_.height - 1], fill=h('efe9dc'))
        d.rectangle([x + 32, 12, x + 63, 12 + sh_.height - 1], fill=h('8fa7a0'))
        im.alpha_composite(sh_, (x, 12))
        lab.append((x, 2, '%s  %dx%d' % (nme, sh_.width, sh_.height)))
        x += 70
    # alla fyra pa samma golvlinje
    d = ImageDraw.Draw(im)
    d.rectangle([286, 12, 349, 60], fill=h('efe9dc'))
    d.rectangle([286, 52, 349, 60], fill=h('d9a066'))
    for i, (nme, rel, H) in enumerate((('s', 'chars/student_01.png', 24), ('t', 'chars/teen_01.png', 28),
                                       ('u', 'chars/uni_01.png', 30), ('p', 'chars/professor_01.png', 30))):
        im.alpha_composite(_open(rel).crop((0, 0, 16, H)), (286 + i * 16, 56 - H))
    lab.append((286, 2, 'samma golvlinje'))
    d.rectangle([286, 76, 349, 126], fill=h('8fa7a0'))
    for i, (rel, H) in enumerate((('chars/student_01.png', 24), ('chars/teen_01.png', 28),
                                  ('chars/uni_01.png', 30), ('chars/professor_01.png', 30))):
        im.alpha_composite(_open(rel).crop((48, H, 64, 2 * H)), (286 + i * 16, 120 - H))
    lab.append((286, 66, 'sitter, bakifran'))

    # ---- 2. alla nya figurer, framifran sta
    y = 140
    names = [n for n in CHARS]
    d.rectangle([6, y + 10, 349, y + 44], fill=h('efe9dc'))
    for i, nme in enumerate(names):
        H = CELL[CHARS[nme]['kind']]
        im.alpha_composite(cell(nme, 0, 0), (6 + i * 15 + (4 if i >= 10 else 0) + (4 if i >= 18 else 0), y + 42 - H))
    lab.append((6, y, 'teen_01..10, uni_01..08, professor_01..04 (framifran)'))
    y = 190
    d.rectangle([6, y + 10, 349, y + 44], fill=h('8fa7a0'))
    for i, nme in enumerate(names):
        H = CELL[CHARS[nme]['kind']]
        xx = 6 + i * 15 + (4 if i >= 10 else 0) + (4 if i >= 18 else 0)
        im.alpha_composite(cell(nme, 1 if i % 2 else 2, 1 if i % 2 else 0), (xx, y + 42 - H))
    lab.append((6, y, 'fran hoger / bakifran i steg'))

    # ---- 3. professorerna skriver framfor tavlan
    y = 240
    wall = _open('walls/wall_class.png')
    floor = [_open('floors/wood_a.png'), _open('floors/wood_b.png')]
    for i, nme in enumerate(('professor_01', 'professor_02', 'professor_03', 'professor_04')):
        x0 = 6 + i * 86
        for tx in range(5):
            im.alpha_composite(wall, (x0 + tx * 16, y + 10))
            im.alpha_composite(wall, (x0 + tx * 16, y + 26))
            im.alpha_composite(floor[tx % 2], (x0 + tx * 16, y + 42))
            im.alpha_composite(floor[(tx + 1) % 2], (x0 + tx * 16, y + 58))
        im.alpha_composite(_open('lecture/lecture_board%s.png' % ('' if i % 2 == 0 else '_clean')), (x0 + 8, y + 14))
        for k in range(4):
            im.alpha_composite(cell(nme, 3, k), (x0 + 8 + k * 16, y + 62 - 30))
    lab.append((6, y, 'professor rad 3: skriver pa tavlan, ruta 0-3'))

    # ---- 4. liten forelasningssal
    y0 = 330
    x0 = 6
    TW, THh = 12, 10
    for tx in range(TW):
        im.alpha_composite(wall, (x0 + tx * 16, y0)); im.alpha_composite(wall, (x0 + tx * 16, y0 + 16))
        for ty in range(2, THh):
            im.alpha_composite(floor[(tx + ty) % 2], (x0 + tx * 16, y0 + ty * 16))
    im.alpha_composite(_open('lecture/lecture_board.png'), (x0 + 32, y0 + 4))
    im.alpha_composite(_open('lecture/projector_screen.png'), (x0 + 128, y0 + 4))
    draws = []                                         # (djup, bild, x, y)
    draws.append((y0 + 48, cell('professor_01', 3, 1), x0 + 64, y0 + 48 - 30))
    lec = _open('lecture/lectern.png')
    draws.append((y0 + 64, lec, x0 + 112, y0 + 64 - 24))
    draws.append((y0 + 64 - 1, cell('professor_02', 0, 0), x0 + 128, y0 + 62 - 30))
    row = _open('lecture/lecture_row.png')
    rowb = _open('lecture/lecture_row_back.png')
    unis = [n for n in CHARS if n.startswith('uni_')] + ['teen_02', 'teen_05', 'teen_09']
    q = 0
    for r, ty in enumerate((5, 7, 9)):
        base = y0 + (ty + 1) * 16                      # radens rutas nederkant
        for bx in (16, 112):
            draws.append((base, row, x0 + bx, base - 22))
            for sx in SEAT_X:
                q += 1
                if q % 5 == 0:
                    continue
                nme = unis[q % len(unis)]
                H = CELL[CHARS[nme]['kind']]
                draws.append((base + 0.5, cell(nme, 1, 3), x0 + bx + sx, base - 3 - H))
            if r != 1:
                draws.append((base + 0.7, rowb, x0 + bx, base - 22))
    for _, g, gx, gy in sorted(draws, key=lambda t: t[0]):
        im.alpha_composite(g, (gx, gy))
    lab.append((6, y0 - 10, 'forelasningssal (mittersta raden utan lecture_row_back ovanpa)'))

    # ---- mobler var for sig
    x = 210
    for nme in ('lectern', 'lecture_row', 'lecture_row_back'):
        g = _open('lecture/%s.png' % nme)
        im.alpha_composite(g, (x, y0 + 100))
        lab.append((x, y0 + 126, nme.replace('lecture_', '')))
        x += g.width + 8

    big = im.resize((W * K, Hh * K), Image.NEAREST)
    d = ImageDraw.Draw(big)
    for lx, ly, t in lab:
        d.text((lx * K, ly * K + 8), t, fill=INK, font=B.font(16))
    os.makedirs(P.PREV, exist_ok=True)
    path = os.path.join(P.PREV, 'c_older.png')
    big.save(path)
    return path


if __name__ == '__main__':
    for p_, size in build():
        print('%-28s %dx%d' % (os.path.relpath(p_, P.ROOT), size[0], size[1]))
    print(preview())
