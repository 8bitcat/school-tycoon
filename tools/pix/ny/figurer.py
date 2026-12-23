# -*- coding: utf-8 -*-
"""Alla manniskor: elever, tonaringar, studenter, larare, personal och professorer. En ritning for alla langder.
Vilka de ar (hud, har, klader) star i tools/pix/b/chars.py och c/older.py (CHARS); har ritas de.

Arket ar som forut: 4 kolumner (sta, steg 1, steg 2, sitter/arbetar) x 3 rader (fram, bak, hoger; professorn har en fjarde).
"""
import os
import sys
from kit import Pix, P, ramp, C, mix, spara, karta, HERE

sys.path.insert(0, os.path.join(HERE, '..', 'b'))
sys.path.insert(0, os.path.join(HERE, '..', 'c'))
import chars as _b          # noqa: E402  bara beskrivningarna
import older as _c          # noqa: E402

FIG = {}
for _n, _s in _b.CHARS.items():
    FIG[_n] = dict(_s, kind='adult' if _s.get('adult') else 'kid')
for _n, _s in _c.CHARS.items():
    FIG[_n] = dict(_s)

H = {'kid': 24, 'adult': 24, 'teen': 28, 'uni': 30, 'prof': 30}
HY = {'kid': 6, 'adult': 3, 'teen': 3, 'uni': 3, 'prof': 3}
TH = {'kid': 5, 'adult': 7, 'teen': 7, 'uni': 8, 'prof': 8}
SITT = {'kid': 2, 'adult': 2, 'teen': 4, 'uni': 5, 'prof': 5}
KORT = ('tee', 'dress', 'apron')
HUV = [(2, 7), (1, 8), (0, 9), (0, 9), (0, 9), (0, 9), (0, 9), (1, 8), (2, 7)]
HUVS = [(2, 7), (1, 8), (0, 9), (0, 9), (0, 9), (0, 9), (1, 9), (2, 9), (3, 8)]


def rita(spec, view, pose):
    k = spec['kind']
    c = Pix(16, H[k])
    BOT = H[k] - 1
    vuxen = k != 'kid'
    work = spec.get('work', 'sit') if k == 'adult' else 'sit'
    arb = pose == 'work'
    sitt = arb and work == 'sit'
    skriv = pose.startswith('skriv')
    steg = pose in ('walk1', 'walk2')
    dy = 1 if steg else SITT[k] if sitt else 0
    hy = HY[k] + dy
    th = TH[k]
    t0 = hy + 9
    L0 = t0 + th
    n = BOT - L0
    sk = P['skin%d' % spec['skin']]
    hr = P['h_' + spec['hair'][0]]
    st = spec['hair'][1]
    top = spec['top']
    a = ramp(spec['c1'])
    b = ramp(spec.get('c2', 'white'))
    if spec['c1'] in ('charcoal',):
        a = [mix(q, C('#2a1c2e'), 0.12) for q in a]
    bk, bn = spec['bottom']
    by = ramp(bn)
    if bn == spec['c1']:                       # byxor i samma farg som trojan: en ton morkare
        by = by[1:] + by[-1:]
    if bn == 'charcoal':
        by = by[1:] + by[-1:]
    sko = ramp(spec.get('shoes', 'charcoal'))
    acc = spec.get('acc', ())
    ti = ramp(spec['tights'])[1:] if spec.get('tights') else None
    sock = spec.get('socks')
    sula = spec.get('sole')
    cuff = ramp(spec['cuff']) if spec.get('cuff') else None
    vit = P['white']

    # ------------------------------------------------------------ ben
    kj = 0
    if bk == 'skirt':
        kj = spec.get('sl', {'kid': 1, 'adult': 2, 'teen': 3, 'uni': 4, 'prof': 4}[k])

    def ben(i, t):
        """farg for benets rad i, t = 0 ljussida, 1 skuggsida, 2 bortre ben"""
        if bk == 'pants':
            if cuff and i == n - 1 - (1 if sula else 0):
                return cuff[1 + t]
            return by[2 + t]
        if bk == 'shorts' and i < (1 if k == 'kid' else 3):
            return by[2 + t]
        if ti:
            return ti[min(5, 2 + t)]
        if sock and i >= n - 1 - (1 if sula else 0):
            return vit[1 + t]
        return sk[2 + t]

    def skon(x0, x1, y, fj=0):
        if y > BOT:
            return
        c.hl(x0, y, x1 - x0 + 1, sko[2 + fj])
        c.px(x0, y, sko[1 + fj])
        if sula:
            c.hl(x0, y, x1 - x0 + 1, vit[1 + fj])
            c.hl(x0, y - 1, x1 - x0 + 1, sko[2 + fj])

    if view in ('front', 'back'):
        lyft = {'walk1': (0, 1), 'walk2': (1, 0)}.get(pose, (0, 0))
        for j, (x0, x1) in enumerate(((5, 6), (9, 10))):
            m = n - lyft[j]
            for i in range(m):
                c.px(x0, L0 + i, ben(i, 0 if j == 0 else 1))
                c.px(x1, L0 + i, ben(i, 1))
            skon(x0, x1, L0 + m)
            if steg and not lyft[j]:
                c.px(x0 - 1 if j == 0 else x1 + 1, L0 + m, sko[2] if not sula else vit[1])
        if bk != 'skirt' and n > 0:
            c.hl(7, L0, 2, by[4])
        if top == 'track' and bk == 'pants':
            for i in range(n - 1):
                c.px(5, L0 + i, vit[1])
                c.px(10, L0 + i, vit[2])
        for j in range(min(kj, n)):
            for x in range(4, 12):
                c.px(x, L0 + j, by[1 if x == 4 else 2 if x < 8 else 3])
            if j == min(kj, n) - 1:
                for x in range(4, 12):
                    c.px(x, L0 + j, by[3 if x < 9 else 4])
            elif j:
                c.px(6, L0 + j, by[3])
                c.px(9, L0 + j, by[4])
    else:
        if sitt:
            c.rect(7, L0 - 1, 5, 2, by[2] if bk != 'skirt' or kj else by[2])
            c.hl(7, L0 - 1, 5, by[1])
            for y in range(L0 + 1, BOT):
                c.px(10, y, ben(y - L0 + 1, 0))
                c.px(11, y, ben(y - L0 + 1, 1))
            skon(10, 12, BOT)
        else:
            def rak():
                for i in range(n):
                    c.px(7, L0 + i, ben(i, 0)); c.px(8, L0 + i, ben(i, 0)); c.px(9, L0 + i, ben(i, 1))
                skon(7, 10, BOT)

            def fram(fj):
                o = 0
                for i in range(n):
                    o = (i + 1) // 2 if n < 7 else (i + 1) // 3 + (1 if i > 2 else 0)
                    c.px(7 + o, L0 + i, ben(i, fj)); c.px(8 + o, L0 + i, ben(i, fj)); c.px(9 + o, L0 + i, ben(i, max(1, fj)))
                skon(7 + o, 10 + o, BOT, 1 if fj else 0)

            def bak(fj):
                x = 6
                for i in range(n - 1):
                    x = 6 - (i if n < 6 else (i + 1) // 2)
                    c.px(x, L0 + i, ben(i, fj)); c.px(x + 1, L0 + i, ben(i, fj)); c.px(x + 2, L0 + i, ben(i, max(1, fj)))
                skon(max(2, x - 1), max(2, x - 1) + 2, L0 + n - 1, 1 if fj else 0)
            if pose == 'walk1':
                bak(2); fram(0)
            elif pose == 'walk2':
                fram(2); bak(0)
            else:
                rak()
            for j in range(min(kj, n)):
                x0 = 5 if steg else 6
                c.hl(x0, L0 + j, 11 - x0, by[2]); c.px(x0, L0 + j, by[3]); c.px(10, L0 + j, by[1])
                if j == min(kj, n) - 1:
                    c.hl(x0, L0 + j, 11 - x0, by[3])

    # ------------------------------------------------------------ armar
    def arm(i, t):
        """armens rad i (0 axel), t = 0 ljus, 1 skugga"""
        if top in KORT and i >= 2:
            return sk[2 + t]
        if top in ('overall', 'vest'):
            return b[2 + t]
        if top == 'labcoat':
            return vit[1 + t]
        if top == 'plaid':
            return a[2 + t] if i % 2 == 0 else a[3 + t]
        if top == 'track' and i == 1:
            return vit[1 + t]
        if spec.get('patch') and i == 3:
            return ramp(spec['patch'])[2 + t]
        return a[1 + t] if t == 0 else a[3]

    # ------------------------------------------------------------ overkroppen (5..10 fram, 6..10 fran sidan)
    fr = view == 'front'
    x0, x1 = (5, 10) if view != 'side' else (6, 10)

    def grund(r, y0=0, y1=None, lyx=0):
        y1 = th if y1 is None else y1
        for ty in range(y0, y1):
            for x in range(x0, x1 + 1):
                t = 1 if x == x0 else 3 if x >= x1 else 2
                if view == 'side':
                    t = 3 if x == x0 else 1 if x == x1 else 2
                if ty == th - 1:
                    t += 1
                if ty == 0 and t > 1 and x < x1:
                    t = 1 if view != 'side' else t
                c.px(x, t0 + ty, r[min(5, t + lyx)])

    def T(x, y, col):
        c.px(5 + x, t0 + y, col)

    grund(a)
    if top in ('overall',):
        grund(b, 0, 2)
        grund(a, 2)
        if fr:
            for y in (0, 1):
                T(1, y, a[1]); T(4, y, a[3])
            T(1, 2, P['gold'][1]); T(4, 2, P['gold'][2]); c.rect(7, t0 + 4, 2, 2, a[3]); c.hl(7, t0 + 4, 2, a[1])
        elif view == 'back':
            for y in (0, 1):
                T(1, y, a[2]); T(4, y, a[3]); T(2 if y else 1, y, a[2])
    elif top == 'tee':
        pr = spec.get('print')
        if pr == 'stripe':
            for ty in range(1, th, 2):
                for x in range(x0, x1 + 1):
                    c.px(x, t0 + ty, b[1 if x == x0 else 2 if x < x1 else 3])
        elif pr == 'band':
            for ty in (2,) if k == 'kid' else (2, 3):
                for x in range(x0, x1 + 1):
                    c.px(x, t0 + ty, b[1 if x < x1 else 3])
        elif pr in ('star', 'logo') and fr:
            T(2, 2, b[1]); T(3, 2, b[1]); T(2, 3, b[2]); T(3, 3, b[2]); T(1, 2, b[2]); T(4, 2, b[3])
    elif top in ('hoodie', 'jacket'):
        if top == 'jacket' and fr:
            for ty in range(th - (0 if th < 6 else 1)):
                T(2, ty, b[1]); T(3, ty, b[2])
            T(1, 0, a[1]); T(4, 0, a[3]); T(1, 1, a[3]); T(4, 1, a[4])
            T(4, th - 3, a[4])
        elif top == 'hoodie' and fr:
            T(1, 0, a[3]); T(4, 0, a[3]); T(2, 0, a[4]); T(3, 0, a[4])
            T(2, 1, vit[1]); T(3, 1, vit[2]); T(3, 2, vit[2])
            c.hl(6, t0 + th - 2, 4, a[3])
        elif view == 'back':
            c.hl(6, t0, 4, a[3]); c.hl(7, t0 + 1, 2, a[3])
        elif view == 'side':
            c.px(6, t0, a[3]); c.px(6, t0 + 1, a[4])
            if top == 'jacket':
                for ty in range(th - 1):
                    c.px(10, t0 + ty, b[1])
    elif top == 'plaid':
        for ty in range(th):
            for x in range(x0, x1 + 1):
                m = (x - x0) % 3 == 1
                if ty % 2 == 1:
                    c.px(x, t0 + ty, a[3] if not m else a[4])
                elif m:
                    c.px(x, t0 + ty, b[2])
        if fr:
            T(2, 0, vit[1]); T(3, 0, vit[2])
    elif top == 'dress':
        if fr:
            T(1, 0, vit[0]); T(4, 0, vit[2])
        c.hl(x0, t0 + th - 2, x1 - x0 + 1, ramp(spec.get('accent', 'red'))[2])
        if spec.get('print') == 'dots':
            for x, y in ((6, 1), (9, 2), (7, 3) if k == 'kid' else (7, 4)):
                c.px(x, t0 + y, b[0])
    elif top == 'track':
        c.hl(x0, t0 + 1, x1 - x0 + 1, vit[1]); c.px(x1, t0 + 1, vit[2])
        if fr:
            T(2, 0, vit[0]); T(3, 0, vit[2])
            for y in range(2, th):
                T(3, y, a[4])
    elif top in ('shirt_tie', 'shirt'):
        if fr:
            T(1, 0, a[0]); T(4, 0, a[2]); T(1, 1, a[3]); T(4, 1, a[3])
            if top == 'shirt_tie':
                T(2, 0, b[3]); T(3, 0, b[3])
                for y in range(1, th - 2):
                    T(2, y, b[1]); T(3, y, b[2])
                T(2, th - 2, b[3])
            else:
                for y in range(1, th, 2):
                    T(3, y, a[4])
        c.hl(x0, t0 + th - 1, x1 - x0 + 1, P['dark'][2])
        if fr:
            T(2, th - 1, P['gold'][1]); T(3, th - 1, P['gold'][2])
    elif top in ('blazer', 'cardigan', 'labcoat', 'uniform_skol'):
        if fr:
            inn = b
            dj = 4 if top == 'blazer' else th - 1
            for y in range(dj):
                T(2, y, inn[1]); T(3, y, inn[2])
            if spec.get('tie'):
                tr = ramp(spec['tie'])
                for y in range(dj):
                    T(3 if y % 2 == 0 and False else 2, y, tr[1]); T(3, y, tr[3])
                T(1, 0, vit[0]); T(4, 0, vit[1])
            for y in range(1, dj):
                T(1, y, a[3] if y > 1 else a[1]); T(4, y, a[4])
            if top == 'blazer':
                T(2, dj, a[3]); T(3, dj, a[3])
                T(3, min(th - 1, dj + 1), P['gold'][1])
                if th > 6:
                    T(4, 2, P['gold'][1])
            elif top == 'cardigan':
                for y in range(1, th, 2):
                    T(1, y, P['gold'][1] if spec['c1'] != 'tan' else P['white'][1])
                if spec.get('brooch'):
                    T(4, 1, P['gold'][0])
            else:
                T(4, 3, vit[4]); T(4, 2, P['blue'][2]); T(0, 4, vit[3])
        elif view == 'side':
            c.px(10, t0, b[1]); c.px(10, t0 + 1, b[1] if not spec.get('tie') else ramp(spec['tie'])[2])
            c.px(9, t0 + 1, a[3])
        else:
            c.vl(7, t0 + th - 3, 3, a[4])
        if spec.get('tweed'):
            for y in range(1, th):
                for x in range(x0, x1 + 1):
                    if (x + y * 2) % 4 == 0 and c.get(x, t0 + y) in (a[2], a[1], a[3]):
                        c.px(x, t0 + y, a[1] if x < 8 else a[4])
    elif top == 'vest':
        if fr:
            T(1, 0, b[0]); T(4, 0, b[1]); T(2, 1, b[1]); T(3, 1, b[2])
            T(2, 0, b[2]); T(3, 0, b[2])
            for y in range(2, th, 2):
                T(3, y, a[4])
            tr = ramp(spec.get('tie') or spec.get('bowtie') or 'red')
            T(2, 0, tr[1]); T(3, 0, tr[2])
            if spec.get('tie'):
                T(2, 1, tr[2]); T(2, 2, tr[3])
            if spec.get('print') == 'argyle':
                T(1, 3, a[0]); T(4, 3, a[1]); T(1, 5, a[0]); T(4, 5, a[1])
    elif top == 'uniform':
        if fr:
            T(1, 0, vit[0]); T(4, 0, vit[1]); T(2, 1, a[3]); T(3, 1, a[3])
            c.rect(9, t0 + 2, 1, 2, P['red'][2]); c.px(8, t0 + 2, vit[0]); c.px(8, t0 + 3, vit[1])
            c.hl(5, t0 + th - 2, 6, a[4])
        else:
            c.hl(x0, t0 + th - 2, x1 - x0 + 1, a[4])
    elif top == 'apron':
        if fr:
            for y in range(1, th):
                for x in range(1, 5):
                    T(x, y, vit[0 if x == 1 else 1 if x < 4 else 2])
            T(1, 0, vit[1]); T(4, 0, vit[2]); c.hl(6, t0 + 4, 4, vit[3])
        elif view == 'side':
            for y in range(1, th):
                c.px(10, t0 + y, vit[0]); c.px(9, t0 + y, vit[1])
        else:
            c.hl(5, t0 + 3, 6, vit[1]); c.px(7, t0 + 4, vit[1]); c.px(8, t0 + 5, vit[2])
    elif top in ('sweater', 'turtleneck'):
        pr = spec.get('print')
        if pr == 'zig':
            for x in range(x0, x1 + 1):
                c.px(x, t0 + (2 if x % 2 else 3), b[1 if x < x1 else 3])
            if th > 5:
                for x in range(x0, x1 + 1):
                    if x % 2 == 0:
                        c.px(x, t0 + 5, b[2])
        elif pr in ('stripes', 'stripe'):
            for y in range(1, th - 1, 2):
                for x in range(x0, x1 + 1):
                    c.px(x, t0 + y, b[1 if x < x1 else 3])
        elif pr == 'heart' and fr:
            T(1, 2, b[0]); T(4, 2, b[1]); c.hl(6, t0 + 3, 4, b[1]); c.hl(7, t0 + 4, 2, b[2])
        c.hl(x0, t0 + th - 1, x1 - x0 + 1, a[4])
        if top == 'turtleneck':
            c.hl(7, t0, 2, a[1]) if view != 'side' else c.px(9, t0, a[1])
    if top in ('labcoat', 'apron') and not sitt or spec.get('hem'):
        rr = vit if top in ('labcoat', 'apron') else a
        for j in range(spec.get('hem', 2)):
            if view == 'side':
                c.hl(6, L0 + j, 5, rr[2]); c.px(10, L0 + j, rr[1])
            elif not (top == 'apron' and view == 'back'):
                c.hl(5, L0 + j, 6, rr[2]); c.px(5, L0 + j, rr[1]); c.px(10, L0 + j, rr[3])
                if fr and top == 'labcoat':
                    c.px(7, L0 + j, rr[4])

    # halsringning och halsduk
    if fr and top in ('tee', 'dress', 'apron'):
        T(2, 0, sk[3]); T(3, 0, sk[3])
    if 'scarf' in acc:
        q = ramp(spec['scarf'])
        c.hl(x0, t0, x1 - x0 + 1, q[2]); c.px(x0, t0, q[1]); c.px(x1, t0, q[3])
        if view != 'back':
            c.px(9, t0 + 1, q[2]); c.px(9, t0 + 2, q[3])

    # vaskor
    if 'backpack' in acc:
        q = ramp(spec['bag'])
        if fr:
            c.vl(5, t0, min(4, th - 1), q[1]); c.vl(10, t0, min(4, th - 1), q[3])
        elif view == 'back':
            hh = th - (0 if k == 'kid' else 1)
            c.box(5, t0, 6, hh, q)
            c.hl(6, t0 + hh - 3, 4, q[1]); c.hl(6, t0 + hh - 2, 4, q[3]); c.px(7, t0, q[4]); c.px(8, t0, q[4])
        else:
            hh = min(6, th)
            c.rect(3, t0 + (0 if k != 'kid' else 0), 3, hh - 1, q[2]); c.vl(3, t0, hh - 1, q[1]); c.hl(3, t0 + hh - 2, 3, q[3]); c.px(4, t0 + 1, q[0])
    if 'messenger' in acc:
        q = ramp(spec['bag'])
        rem = ramp('dark')
        if view != 'side':
            for i in range(5):
                c.px((10 - i) if fr else (5 + i), t0 + i, rem[1])
        ex = 11 if fr else 2 if view == 'back' else 4
        c.box(ex if view != 'side' else 4, t0 + th - 2, 3, 4, q); c.px((ex if view != 'side' else 4) + 1, t0 + th, P['gold'][1])
    if 'tote' in acc:
        q = ramp(spec['bag'])
        ex = 2 if fr else 11
        if view == 'side':
            ex = 5
        c.vl(ex + 1, t0 + 2, th - 3, q[3]); c.box(ex, t0 + th - 2, 3, 4, q)

    # ------------------------------------------------------------ armarna sist
    la = th if k == 'kid' else th
    if view in ('front', 'back'):
        hojd = None
        if arb and work == 'raise' or skriv:
            # hoger arm (bakifran: hoger i bild) uppe vid tavlan
            up = {'skriv0': 0, 'skriv1': 1, 'skriv2': 2, 'skriv3': 1}.get(pose, 0)
            c.vl(12, hy + 5 + up, 5 - up + 1, arm(0, 0)); c.vl(13, hy + 4 + up, 3, arm(1, 1)); c.px(13, hy + 3 + up, sk[1]); c.px(13, hy + 2 + up, sk[2])
            c.px(11, t0 + 0, arm(0, 1)); c.px(12, t0, arm(0, 1))
            it = spec.get('item')
            if it == 'pointer':
                for q in range(5):
                    c.px(14, hy + 1 + up - q, P['wood'][0 if q > 2 else 1])
            else:
                c.px(13 + (up % 2), hy + 1 + up, vit[0])
            hojd = 'h'
        elif arb and work in ('clip', 'broom') and fr:
            hojd = 'h' if work == 'broom' else 'b'
        for sida, x in (('v', 4), ('h', 11)):
            t = 0 if sida == 'v' else 1
            if hojd == 'h' and sida == 'h' and (skriv or work == 'raise'):
                continue
            if hojd == 'b' or (sitt and fr):
                # handerna fram
                for i in range(3):
                    c.px(x, t0 + i, arm(i, t))
                c.px(x + (1 if sida == 'v' else -1), t0 + 3, arm(3, t)); c.px(x, t0 + 3, arm(3, t))
                c.px(x + (2 if sida == 'v' else -2), t0 + 3, sk[1 + t])
                continue
            sv = 0
            if steg:
                sv = -1 if (pose == 'walk1') == (sida == 'v') else 0
            ln = la - 1 + sv - (1 if vuxen and th > 7 else 0)
            for i in range(ln):
                c.px(x, t0 + i, arm(i, t))
            c.px(x, t0 + ln, sk[1 + t])
        if hojd == 'b':
            it = spec.get('item')
            if it == 'clipboard':
                c.box(6, t0 + 2, 4, 4, 'wood'); c.rect(7, t0 + 3, 2, 2, vit[0]); c.px(7, t0 + 2, P['steel'][2])
            elif it == 'flask':
                c.px(7, t0 + 1, P['sky'][1]); c.px(8, t0 + 1, P['sky'][2]); c.hl(6, t0 + 3, 4, P['green'][2]); c.hl(7, t0 + 2, 2, P['green'][1]); c.px(6, t0 + 3, P['green'][1])
            elif it == 'pot':
                c.rect(6, t0 + 2, 4, 3, P['steel'][2]); c.hl(6, t0 + 2, 4, P['steel'][0]); c.px(9, t0 + 4, P['steel'][3])
        elif sitt and fr:
            it = spec.get('item')
            if it in ('paper', 'notepad'):
                c.rect(7, t0 + 2, 2, 3, vit[0]); c.px(8, t0 + 3, vit[3])
            elif it == 'cup':
                c.rect(7, t0 + 2, 2, 2, vit[1]); c.px(7, t0 + 2, P['oak'][3])
        if arb and work == 'broom' and view != 'side' and False:
            pass
        it = spec.get('item')
        if k in ('uni',) and not sitt and fr and it in ('laptop', 'book'):
            q = ramp(spec.get('itemc', 'steel'))
            c.box(8, t0 + 3, 4, 4, q); c.px(9, t0 + 4, q[0]); c.px(8, t0 + 6, sk[1])
    else:
        # sidan: narmaste armen mitt pa kroppen, svanger med stegen
        if arb and work == 'raise':
            for i in range(3):
                c.px(9 + i, t0 + 1 - i, arm(i, 0)); c.px(9 + i, t0 + 2 - i, arm(i, 1))
            c.px(12, hy + 6, arm(2, 0)); c.px(13, hy + 5, sk[1]); c.px(13, hy + 6, sk[2])
            if spec.get('item') == 'pointer':
                for q in range(5):
                    c.px(14, hy + 4 - q, P['wood'][0 if q > 2 else 1])
            else:
                c.px(14, hy + 4, vit[0])
        elif arb and work in ('clip', 'sit') or sitt:
            for i in range(3):
                c.px(8, t0 + 1 + i, arm(i, 0)); c.px(7, t0 + 1 + i, arm(i, 1))
            c.px(9, t0 + 4, arm(3, 0)); c.px(8, t0 + 4, arm(3, 1)); c.px(10, t0 + 4, arm(3, 0)); c.px(11, t0 + 4, sk[1]); c.px(12, t0 + 4, sk[2])
            it = spec.get('item')
            if it in ('paper', 'notepad', 'clipboard'):
                c.rect(12, t0 + 1, 2, 3, vit[0]); c.px(13, t0 + 3, vit[3])
            elif it == 'cup':
                c.rect(12, t0 + 2, 2, 2, vit[1])
            elif it == 'flask':
                c.rect(12, t0 + 2, 2, 2, P['green'][2]); c.px(12, t0 + 1, P['sky'][1])
            elif it == 'pot':
                c.rect(12, t0 + 2, 3, 2, P['steel'][2]); c.hl(12, t0 + 2, 3, P['steel'][0])
        else:
            sv = {'walk1': -1, 'walk2': 1}.get(pose, 0)
            ln = la - 1 - (1 if vuxen and th > 7 else 0)
            for i in range(ln):
                o = 0 if i < 2 else sv if i < ln - 2 else sv * 2
                c.px(8 + o, t0 + i, arm(i, 0)); c.px(7 + o, t0 + i, arm(i, 1))
            o = sv * 2
            c.px(8 + o, t0 + ln, sk[1]); c.px(7 + o, t0 + ln, sk[3])

    # ------------------------------------------------------------ huvudet
    huvud(c, spec, view, hy, sk, hr, st, acc)
    c.kontur()
    # en tunn skugglinje mellan benen och under armarna finns redan i tonerna
    return c


def huvud(c, spec, view, hy, sk, hr, st, acc):
    vit = P['white']
    hud = {}
    form = HUVS if view == 'side' else HUV
    for ly, (a, b) in enumerate(form):
        for lx in range(a, b + 1):
            u, v = (lx - 4.5) / 5, (ly - 4) / 4.5
            t = 2
            if view == 'side':
                if lx <= 3 or ly == 8:
                    t = 3
                elif lx >= 7 and ly in (3, 4, 5):
                    t = 1
            else:
                if lx >= 8 or ly == 8 or (ly == 7 and lx >= 7):
                    t = 3
                elif lx <= 3 and ly in (4, 5, 6) and lx >= 1:
                    t = 1
            hud[(lx, ly)] = sk[t]
    # nacken
    if view == 'side':
        hud[(6, 8)] = sk[4]; hud[(5, 8)] = sk[4]

    har = {}

    def H_(ly, a, b):
        for lx in range(a, b + 1):
            har[(lx, ly)] = 1

    def bort(ly, a, b):
        for lx in range(a, b + 1):
            har.pop((lx, ly), None)

    fram, bak, sid = view == 'front', view == 'back', view == 'side'
    skalle = st == 'bald'
    if fram:
        if skalle:
            for ly in (3, 4, 5):
                H_(ly, -1, 0); H_(ly, 9, 10)
        elif st == 'buzz':
            H_(0, 2, 7); H_(1, 1, 8); H_(2, 0, 1); H_(2, 8, 9); H_(3, 0, 0); H_(3, 9, 9)
        else:
            H_(-1, 2, 7); H_(0, 1, 8); H_(1, 0, 9); H_(2, 0, 9); H_(3, 0, 0); H_(3, 9, 9)
        if st == 'short':
            H_(3, 0, 1); H_(3, 7, 9); H_(4, 0, 0); H_(4, 9, 9); bort(2, 4, 5)
            H_(2, 3, 3)
        elif st == 'side':
            H_(3, 0, 4); H_(4, 0, 1); H_(3, 8, 9); H_(4, 9, 9); H_(-1, 3, 8)
            bort(2, 7, 7)
        elif st == 'bowl':
            H_(3, 0, 9); H_(4, 0, 1); H_(4, 8, 9); H_(5, 0, 0); H_(5, 9, 9); bort(3, 3, 3)
        elif st == 'spiky':
            for lx in (1, 4, 7):
                H_(-2, lx, lx); H_(-1, lx - 1, lx + 1)
            H_(-1, 9, 9); H_(3, 0, 1); H_(3, 4, 4); H_(3, 7, 9); H_(-3, 4, 4)
        elif st == 'long':
            H_(3, 0, 3); H_(3, 7, 9)
            for ly in range(4, 8):
                H_(ly, -1, 0); H_(ly, 9, 10)
            for ly in range(8, 13):
                H_(ly, -1, 1); H_(ly, 8, 10)
            bort(12, -1, -1); bort(12, 10, 10)
        elif st == 'bob':
            H_(3, 0, 9); bort(3, 6, 6)
            for ly in range(2, 8):
                H_(ly, -1, 0); H_(ly, 9, 10)
            H_(7, 1, 1); H_(7, 8, 8); H_(8, -1, 0); H_(8, 9, 10)
        elif st == 'ponytail':
            H_(3, 0, 3); H_(3, 8, 9); H_(4, 0, 0); H_(-2, 6, 8); H_(-1, 5, 9)
            for ly in range(0, 6):
                H_(ly, 10, 10)
            H_(3, 11, 11); H_(4, 11, 11); H_(5, 11, 11)
        elif st == 'pigtails':
            H_(3, 0, 2); H_(3, 7, 9); H_(4, 0, 0); H_(4, 9, 9)
            for ly in range(4, 10):
                H_(ly, -2, -1); H_(ly, 10, 11)
            H_(10, -1, -1); H_(10, 10, 10); bort(4, -2, -2); bort(4, 11, 11)
        elif st == 'puffs':
            H_(3, 0, 1); H_(3, 8, 9)
            for ly, (a, b) in ((-3, (-1, 1)), (-2, (-2, 2)), (-1, (-2, 2)), (0, (-2, 1)), (1, (-1, 0))):
                H_(ly, a, b); H_(ly, 9 - b, 9 - a)
        elif st == 'bun':
            H_(-3, 3, 6); H_(-2, 2, 7); H_(3, 0, 2); H_(3, 8, 9); H_(4, 0, 0); H_(4, 9, 9)
        elif st == 'afro':
            H_(-3, 2, 7); H_(-2, 0, 9)
            for ly in range(-1, 4):
                H_(ly, -1, 10)
            H_(0, -2, 11); H_(1, -2, 11); H_(2, -2, 11)
            bort(3, 2, 7); H_(4, -1, 0); H_(4, 9, 10)
        elif st == 'curly':
            H_(-2, 1, 3); H_(-2, 5, 8); H_(-1, 0, 9); H_(0, -1, 10); H_(1, -1, 10); H_(2, -1, 10)
            H_(3, 0, 1); H_(3, 3, 4); H_(3, 7, 10); H_(4, -1, 0); H_(4, 9, 10)
    elif bak:
        if skalle:
            for ly in (3, 4, 5, 6):
                H_(ly, 0, 9)
            H_(4, -1, 10); H_(5, -1, 10); H_(7, 1, 8)
        elif st == 'buzz':
            H_(0, 2, 7); H_(1, 1, 8)
            for ly in range(2, 6):
                H_(ly, 0, 9)
        else:
            H_(-1, 2, 7); H_(0, 1, 8)
            for ly in range(1, 7):
                H_(ly, 0, 9)
            H_(7, 1, 8)
        if st == 'spiky':
            for lx in (1, 4, 7):
                H_(-2, lx, lx); H_(-1, lx - 1, lx + 1)
            H_(-3, 4, 4)
        elif st == 'long':
            for ly in range(4, 13):
                H_(ly, -1 if ly < 12 else 0, 10 if ly < 12 else 9)
        elif st == 'bob':
            for ly in range(2, 9):
                H_(ly, -1, 10)
        elif st == 'ponytail':
            H_(-2, 6, 8) if False else None
            for ly in range(4, 12):
                H_(ly, 3, 6)
            H_(12, 4, 5)
        elif st == 'pigtails':
            for ly in range(4, 10):
                H_(ly, -2, -1); H_(ly, 10, 11)
            H_(10, -1, -1); H_(10, 10, 10); bort(4, -2, -2); bort(4, 11, 11)
        elif st == 'puffs':
            for ly, (a, b) in ((-3, (-1, 1)), (-2, (-2, 2)), (-1, (-2, 2)), (0, (-2, 1)), (1, (-1, 0))):
                H_(ly, a, b); H_(ly, 9 - b, 9 - a)
        elif st == 'bun':
            H_(-3, 3, 6); H_(-2, 2, 7)
        elif st == 'afro':
            H_(-3, 2, 7); H_(-2, 0, 9)
            for ly in range(-1, 7):
                H_(ly, -1, 10)
            for ly in range(0, 5):
                H_(ly, -2, 11)
        elif st == 'curly':
            H_(-2, 1, 3); H_(-2, 5, 8)
            for ly in range(-1, 6):
                H_(ly, -1, 10)
            bort(-1, -1, -1); bort(-1, 10, 10)
    else:
        if skalle:
            for ly in (3, 4, 5):
                H_(ly, -1, 3)
            H_(6, 0, 3); H_(7, 1, 3)
        elif st == 'buzz':
            H_(0, 2, 7); H_(1, 1, 8); H_(2, 0, 5); H_(3, 0, 3); H_(4, 0, 2); H_(5, 0, 1)
        else:
            H_(-1, 2, 7); H_(0, 1, 8); H_(1, 0, 9); H_(2, 0, 9)
            H_(3, 0, 5); H_(4, 0, 3); H_(5, 0, 3); H_(6, 0, 2); H_(7, 1, 2)
        if st == 'short':
            H_(3, 8, 9) if False else None
            bort(2, 9, 9)
        elif st == 'side':
            H_(3, 0, 8); H_(2, 0, 9); H_(-1, 3, 9)
        elif st == 'bowl':
            H_(3, 0, 9); H_(4, 0, 4)
        elif st == 'spiky':
            H_(-2, 1, 1); H_(-2, 4, 5); H_(-2, 8, 9); H_(-1, 0, 9); H_(-3, 5, 5); H_(3, 8, 8)
        elif st == 'long':
            for ly in range(3, 13):
                H_(ly, -1, 3 if ly > 5 else 4)
            H_(12, 0, 2); bort(12, -1, -1); bort(12, 3, 3); H_(3, 5, 6)
        elif st == 'bob':
            H_(3, -1, 9); bort(3, 7, 7)
            for ly in range(3, 9):
                H_(ly, -1, 4)
        elif st == 'ponytail':
            H_(3, 7, 9)
            for ly in range(0, 9):
                H_(ly, -2 if ly > 1 else -1, -1)
            H_(9, -2, -2)
        elif st == 'pigtails':
            H_(3, 7, 9)
            for ly in range(5, 10):
                H_(ly, -1, 2)
            H_(10, 0, 1)
        elif st == 'puffs':
            for ly, (a, b) in ((-3, (0, 2)), (-2, (-1, 3)), (-1, (-1, 3)), (0, (-1, 2))):
                H_(ly, a, b)
            H_(3, 8, 9)
        elif st == 'bun':
            H_(-3, 0, 3); H_(-2, -1, 4); H_(-1, 0, 7); H_(3, 8, 9)
        elif st == 'afro':
            H_(-3, 2, 7); H_(-2, 0, 9)
            for ly in range(-1, 3):
                H_(ly, -2, 10)
            for ly in (3, 4, 5):
                H_(ly, -2, 4)
            H_(3, 9, 10); H_(6, -1, 3)
        elif st == 'curly':
            H_(-2, 1, 3); H_(-2, 5, 8); H_(-1, 0, 9)
            for ly in range(0, 5):
                H_(ly, -1, 1)
            H_(0, -1, 9); H_(1, -1, 10); H_(2, 0, 10); H_(3, 8, 9)

    mossa = {}
    if 'cap' in acc or 'beanie' in acc:
        q = ramp(spec.get('capc', 'red'))
        for key in list(har):
            if key[1] <= 2 and ('cap' in acc or key[1] <= 3):
                har.pop(key)
        rader = {-1: (2, 7), 0: (1, 8), 1: (0, 9), 2: (0, 9)}
        if 'beanie' in acc:
            rader = {-2: (3, 6), -1: (1, 8), 0: (0, 9), 1: (0, 9), 2: (0, 9), 3: (-1, 10)}
        for ly, (a, b) in rader.items():
            for lx in range(a, b + 1):
                t = 1 if lx <= 3 and ly <= 0 else 3 if lx >= 8 else 2
                mossa[(lx, ly)] = q[t]
        if 'beanie' in acc:
            for lx in range(-1, 11):
                mossa[(lx, 3)] = q[2 if lx % 2 else 3]
            for lx in range(0, 10):
                if lx % 3 == 1:
                    mossa[(lx, 1)] = q[3]; mossa[(lx, 2)] = q[3]
        else:
            if fram:
                for lx in range(0, 10):
                    mossa[(lx, 3)] = q[4 if lx > 6 else 3]
                for lx in range(1, 9):
                    mossa[(lx, 2)] = q[1 if lx < 6 else 2]
                mossa[(4, 0)] = vit[0]; mossa[(5, 0)] = vit[1]; mossa[(4, 1)] = vit[1]; mossa[(5, 1)] = vit[2]
            elif sid:
                for lx in range(6, 13):
                    mossa[(lx, 3)] = q[3]
                for lx in range(6, 12):
                    mossa[(lx, 2)] = q[1]
                mossa[(7, 0)] = vit[0]
            else:
                for lx in range(3, 7):
                    mossa[(lx, 2)] = q[4]
                mossa[(4, 2)] = hr[2]; mossa[(5, 2)] = hr[2]
        if 'cap' in acc:
            pass
    if 'hairnet' in acc:
        q = P['sky']
        for key in list(har):
            if key[1] <= 2:
                har.pop(key)
        for ly, (a, b) in {-3: (3, 6), -2: (1, 8), -1: (0, 9), 0: (-1, 10), 1: (-1, 10), 2: (0, 9)}.items():
            for lx in range(a, b + 1):
                mossa[(lx, ly)] = q[0] if (lx + ly * 2) % 4 == 0 else q[1 if lx < 5 else 2]
        for lx in range(0, 10):
            mossa[(lx, 2)] = q[3]

    # rita: har bakom ansiktet ar med i samma lager
    for (lx, ly), col in hud.items():
        c.px(3 + lx, hy + ly, col)
    ph = {}
    ymin = min([y for _, y in har] or [0])
    for (lx, ly) in har:
        u, v = (lx - 4.5) / 6.0, (ly - ymin) / 10.0
        l = 0.55 - u * 0.55 - v * 1.0
        t = 1 if l > 0.62 else 2 if l > -0.02 else 3
        # nederkanten och kanten mot ansiktet i skugga
        if (lx, ly + 1) not in har and ly > 0:
            t = min(4, t + 1)
        # lockar och testar
        if st in ('curly', 'afro', 'puffs'):
            if (lx * 3 + ly * 5) % 7 == 0:
                t = min(4, t + 1)
            elif (lx * 5 + ly * 3) % 11 == 0:
                t = max(1, t - 1)
        elif ly > 2 and (lx * 2 + (ly // 3)) % 5 == 1:
            t = min(4, t + 1)
        ph[(lx, ly)] = t
    # glansbandet
    if not skalle and st not in ('buzz',):
        for lx, ly in (((1, 1), (2, 0), (3, 0)) if view != 'side' else ((3, 0), (4, 0), (5, 0))):
            if (lx, ly) in ph:
                ph[(lx, ly)] = 0 if lx in (2, 3, 4) else 1
        if bak:
            for lx, ly in ((2, 2), (3, 1), (4, 1)):
                if (lx, ly) in ph:
                    ph[(lx, ly)] = 0
    if st == 'bun':                            # knuten har en egen form: morkt under den, glans pa toppen
        for lx in range(-1, 8):
            if (lx, -1) in ph:
                ph[(lx, -1)] = 4 if (0 <= lx <= 4 if view == 'side' else 2 <= lx <= 7) else ph[(lx, -1)]
        for lx, ly in (((1, -3), (0, -2)) if view == 'side' else ((3, -3), (4, -3))):
            if (lx, ly) in ph:
                ph[(lx, ly)] = 0
    for (lx, ly), t in ph.items():
        c.px(3 + lx, hy + ly, hr[t])
    for (lx, ly), col in mossa.items():
        c.px(3 + lx, hy + ly, col)
    tackt = set(har) | set(mossa)
    # skugga i pannan under luggen
    if not bak:
        for (lx, ly) in hud:
            if (lx, ly - 1) in tackt and (lx, ly) not in tackt and ly <= 4:
                c.px(3 + lx, hy + ly, sk[3])
    if skalle and not bak:
        c.px(5, hy + 1, sk[0]); c.px(6, hy + 1, sk[1]); c.px(5, hy + 2, sk[1])
    if skalle and bak:
        c.px(5, hy + 1, sk[0]); c.px(6, hy + 1, sk[1])

    # ansiktet
    oga = C('#2a1c2e')
    kind = mix(sk[2], C('#f0708a'), 0.42 if spec['skin'] < 3 else 0.3)
    ram = ramp(spec['frames'])[3] if spec.get('frames') and spec['frames'] != 'lgrey' else P['iron'][4]
    if spec.get('frames') == 'lgrey':
        ram = vit[2]
    X = lambda lx, ly, col: c.px(3 + lx, hy + ly, col)     # noqa: E731
    if fram:
        X(2, 4, oga); X(2, 5, oga); X(7, 4, oga); X(7, 5, oga)
        X(3, 4, vit[0]); X(6, 4, vit[0]); X(3, 5, mix(vit[1], sk[2], .35)); X(6, 5, mix(vit[1], sk[2], .35))
        X(1, 6, kind); X(8, 6, kind); X(2, 6, kind)
        X(4, 6, sk[1]); X(5, 6, sk[3])
        m = spec.get('mouth')
        if m == 'grin':
            X(3, 7, sk[4]); X(4, 7, vit[0]); X(5, 7, vit[0]); X(6, 7, sk[4])
        elif m == 'flat':
            X(4, 7, sk[4]); X(5, 7, sk[4])
        else:
            X(4, 7, mix(sk[4], C('#a02840'), .3)); X(5, 7, mix(sk[4], C('#a02840'), .3)); X(3, 7, sk[3])
        if 'brows' in acc:
            for lx in (2, 3, 6, 7):
                X(lx, 3, hr[3])
        if 'freckles' in acc:
            X(3, 6, sk[3]); X(6, 6, sk[3])
    elif sid:
        X(7, 4, oga); X(7, 5, oga); X(8, 4, vit[0]); X(8, 5, mix(vit[1], sk[2], .35))
        X(7, 6, kind); X(6, 6, kind)
        X(10, 5, sk[2]); X(10, 6, sk[3])
        X(4, 5, sk[3]) if (4, 5) not in tackt else None
        X(8, 7, mix(sk[4], C('#a02840'), .3)); X(9, 7, mix(sk[4], C('#a02840'), .3))
        if 'freckles' in acc:
            X(8, 6, sk[3])
    # skagg
    if 'beard' in acc and not bak:
        if fram:
            for lx in range(0, 10):
                X(lx, 7, hr[2 if lx < 7 else 3])
            for lx in range(1, 9):
                X(lx, 8, hr[3])
            for lx in (0, 1, 8, 9):
                X(lx, 6, hr[2 if lx < 5 else 3])
            for lx in range(3, 7):
                X(lx, 6, hr[1 if lx < 5 else 2])
            X(4, 7, mix(sk[4], C('#a02840'), .4)); X(5, 7, mix(sk[4], C('#a02840'), .4))
        else:
            for lx in range(4, 10):
                X(lx, 7, hr[2]); X(lx, 8, hr[3]) if lx < 9 else None
            X(4, 6, hr[2]); X(5, 6, hr[2]); X(8, 6, hr[1]); X(9, 6, hr[1])
            X(8, 7, mix(sk[4], C('#a02840'), .4))
    if 'moustache' in acc and not bak:
        if fram:
            for lx in range(2, 8):
                X(lx, 7, hr[2 if lx < 5 else 3])
            for lx in range(3, 7):
                X(lx, 6, hr[1 if lx < 5 else 2])
        else:
            X(7, 7, hr[2]); X(8, 6, hr[1]); X(9, 6, hr[1]); X(8, 7, hr[3]); X(9, 7, hr[3])
    # glasogon
    if 'glasses' in acc and not bak:
        gl = P['sky']
        if fram:
            for lx in (1, 6):
                for i in range(3):
                    X(lx + i, 3, ram)
                X(lx, 4, gl[1]); X(lx, 5, gl[2]); X(lx + 2, 4, gl[1]); X(lx + 2, 5, gl[2])
            X(2, 4, oga); X(2, 5, oga); X(7, 4, oga); X(7, 5, oga)
            X(4, 4, ram); X(5, 4, ram); X(0, 4, ram) if (0, 4) not in tackt else None; X(9, 4, ram) if (9, 4) not in tackt else None
            for lx in (1, 2, 3, 6, 7, 8):
                X(lx, 6, ram if lx in (1, 3, 6, 8) and False else sk[3])
        else:
            for lx in (6, 7, 8):
                X(lx, 3, ram)
            X(6, 4, gl[1]); X(6, 5, gl[2]); X(8, 4, gl[1]); X(8, 5, gl[2]); X(9, 4, ram); X(5, 4, ram); X(4, 4, ram)
            X(7, 4, oga); X(7, 5, oga)
    if 'goggles' in acc:
        q, gl = P['orange'], P['sky']
        if fram:
            for lx in range(0, 10):
                X(lx, 3, q[1 if lx < 5 else 2])
            for ly in (4, 5):
                X(0, ly, q[1]); X(9, ly, q[3]); X(4, ly, q[2]); X(5, ly, q[2])
                for lx in (1, 3, 6, 8):
                    X(lx, ly, gl[1 if ly == 4 else 2])
            for lx in (1, 2, 3, 6, 7, 8):
                X(lx, 6, q[3])
            X(2, 4, oga); X(2, 5, oga); X(7, 4, oga); X(7, 5, oga)
        elif bak:
            for lx in range(-0, 10):
                X(lx, 4, q[2 if lx < 6 else 3])
        else:
            for lx in range(0, 5):
                X(lx, 4, q[2])
            for lx in range(5, 10):
                X(lx, 3, q[1]); X(lx, 6, q[3])
            for ly in (4, 5):
                X(5, ly, q[2]); X(6, ly, gl[1]); X(8, ly, gl[2]); X(9, ly, q[3])
            X(7, 4, oga); X(7, 5, oga)
    ac = ramp(spec.get('accent', 'red'))
    if st == 'ponytail':
        if bak:
            X(3, 3, ac[2]); X(4, 3, ac[1]); X(5, 3, ac[2]); X(6, 3, ac[3])
        elif sid:
            X(-1, 1, ac[1]); X(-1, 2, ac[3])
        else:
            X(9, -1, ac[2])
    if st == 'pigtails':
        if sid:
            X(0, 4, ac[1]); X(1, 4, ac[2])
        else:
            X(-1, 4, ac[1]); X(10, 4, ac[2])
    if 'bow' in acc:
        ox = 6 if fram else 1 if bak else 4
        for lx, ly, t in ((0, -1, 1), (0, 0, 2), (2, -1, 2), (2, 0, 3), (1, 0, 4), (1, -1, 2)):
            X(ox + lx, ly, ac[t])
    if 'nursecap' in acc:
        a, b = (2, 7) if not sid else (3, 8)
        for lx in range(a, b + 1):
            X(lx, 0, vit[1 if lx < b else 2]); X(lx, 1, vit[3])
        for lx in range(a + 1, b):
            X(lx, -1, vit[0]); X(lx, -2, vit[0] if lx in (a + 2, a + 3) else None) if False else None
        if not bak:
            X(4 + (1 if sid else 0), -1, P['red'][2]); X(5 + (1 if sid else 0), -1, P['red'][2])
    if 'headphones' in acc:
        bd = P['iron']
        if not sid:
            for lx in range(1, 9):
                X(lx, -2, bd[1 if lx < 5 else 2])
            X(0, -1, bd[2]); X(9, -1, bd[3]); X(-1, 0, bd[2]); X(10, 0, bd[3]); X(-1, 1, bd[2]); X(10, 1, bd[3]); X(-1, 2, bd[2]); X(10, 2, bd[3])
            for ly in (3, 4, 5):
                X(-1, ly, ac[1]); X(0, ly, ac[2]); X(9, ly, ac[2]); X(10, ly, ac[3])
        else:
            for ly in (-2, -1, 0, 1, 2):
                X(4, ly, bd[2]); X(3, ly, bd[1]) if ly < 2 else None
            for ly in (3, 4, 5):
                X(3, ly, ac[1]); X(4, ly, ac[2]); X(5, ly, ac[3])
            X(4, 4, ac[0]); X(4, 6, ac[3])
    if 'earring' in acc and not bak:
        if fram:
            X(0, 6, P['gold'][1]); X(9, 6, P['gold'][2])
        else:
            X(4, 6, P['gold'][1])


VYER = ('front', 'back', 'side')
POSER = ('stand', 'walk1', 'walk2', 'work')


def ark(spec):
    hh = H[spec['kind']]
    prof = spec['kind'] == 'prof'
    s = Pix(64, hh * (4 if prof else 3))
    for r, v in enumerate(VYER):
        for i, p in enumerate(POSER):
            s.blit(rita(spec, v, p), i * 16, r * hh)
    if prof:
        for i in range(4):
            s.blit(rita(spec, 'back', 'skriv%d' % i), i * 16, 3 * hh)
    return s


def uniform(spec):
    """Lyxpaketets skoluniform: marinbla kavaj med rod slips, gra byxor eller kjol"""
    u = dict(spec, top='blazer', c1='navy', c2='white', tie='red', print=None)
    u['bottom'] = (spec['bottom'][0] if spec['bottom'][0] == 'skirt' else 'pants', 'stone' if spec['bottom'][0] != 'skirt' else 'wine')
    u.pop('cuff', None)
    u.pop('scarf', None)
    u['acc'] = tuple(x for x in spec.get('acc', ()) if x != 'scarf')
    return u


def bygg():
    n = 0
    for namn, spec in FIG.items():
        spara(ark(spec), 'chars/%s.png' % namn)
        n += 1
        if namn.split('_')[0] in ('student', 'teen', 'uni'):
            spara(ark(uniform(spec)), 'chars/uniform_%s.png' % namn)
            n += 1
    return n


if __name__ == '__main__':
    import argparse
    q = argparse.ArgumentParser(); q.add_argument('--prov', action='store_true'); q = q.parse_args()
    if not q.prov:
        print(bygg(), 'figurark')
    nn = list(FIG)
    karta([(k, ark(FIG[k])) for k in nn[:25]], 'ny-figurer1.png', 4, 1376, 'b8b09c')
    karta([(k, ark(FIG[k])) for k in nn[25:]] + [(k, ark(uniform(FIG[k]))) for k in ('student_01', 'student_03', 'teen_02', 'uni_04')], 'ny-figurer2.png', 4, 1376, 'b8b09c')
