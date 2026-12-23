# -*- coding: utf-8 -*-
"""Ritverktyget for omritningen (23 dec 2026): paletten, duken och formerna. Allt i spelet ritas med det har.

Reglerna (samma i hela spelet):
- 1 bildpunkt = 1 spelpixel, ljuset uppifran vanster, platta ytor i 5-6 toner per material (ljus mot gult, skugga mot violett).
- Sel-out-kontur: konturen ar en mork ton av fargen innanfor, aldrig svart (kontur()). Marken har ingen kontur.
- Alfa ar 0 eller 255. Skuggan under sakerna ritar spelet (js/render.js).
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
UT = os.path.join(ROOT, 'assets')


def h(s):
    s = s.lstrip('#')
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


INK = h('2a1c1e')


def R(s):
    return [h(x) for x in s.split()]


# varje ramp: 0 glans, 1 ljus, 2 bas, 3 skugga, 4 mork, 5 linje
P = {
    'white':  R('fffdf6 fbf3e4 ebdfcd cfbfb0 a28f8c 6e5c62'),
    'stone':  R('f2ebdf dacfc2 b9aca2 91857f 685c60 473d46'),
    'steel':  R('f2f8fa d0dee4 a4b8c4 768c9e 526578 38455a'),
    'iron':   R('b4aeb0 8c868e 67616e 4c4656 383242 28222e'),
    'wood':   R('ffdca4 efb87a d2925a a86c40 7e4c30 583224'),
    'oak':    R('e0a86e bd7d4a 965a36 703f2a 502b22 371c1a'),
    'dark':   R('b07c54 8a5a3c 68402e 4c2c26 361e1e 26161a'),
    'sand':   R('fff2c4 f6dc9c e6c078 c89a58 9c7044 6c4a34'),
    'yellow': R('fff8c0 ffe272 fac242 dc922e ac6424 743e20'),
    'gold':   R('fffad0 ffe070 f2b03c c67c2c 8e5226 5c3220'),
    'orange': R('ffd694 ffaa58 f07c38 c6542e 923826 602420'),
    'red':    R('ffb8a2 f67c66 dc4c44 ae343c 7c2638 501c2c'),
    'wine':   R('f08a80 ce5454 a43a48 7c2a40 581e34 3a1628'),
    'pink':   R('ffe2e4 fcb8c4 f08eaa ca6694 984a7c 663456'),
    'purple': R('eed4ff ca9eea a274ce 7852aa 563a86 3a285e'),
    'violet': R('c8a0ec 9e72cc 7a50aa 5a3a88 422a68 2c1c48'),
    'sky':    R('f0fcff c8ecfa 96d2f0 64aada 4484b6 305e8c'),
    'blue':   R('ccecff 8eccf6 58a2e4 3c74c4 2e4e98 24366c'),
    'royal':  R('a8ccf8 6c9ce8 4470cc 3452a4 2a3a7c 1e2856'),
    'navy':   R('8ca4dc 5c76be 40549a 303e7a 242c5a 1a1c40'),
    'teal':   R('d4fff0 92e8d4 54c8b4 329c94 267274 1c4e5a'),
    'sea':    R('9ce8d8 5cc4b4 389a94 2a7478 1f535e 183a48'),
    'lime':   R('f2fcb0 cdee74 9ed452 6cae46 48803e 305a38'),
    'green':  R('dcf694 a6de68 6cc04e 469848 30703f 234c38'),
    'forest': R('a4d870 6cb450 468c46 306a40 244c38 1a342c'),
    'board':  R('8fb49a 5f8a72 42695a 2f4f46 233c38 1a2c2c'),
    'skin0':  R('fff0d8 ffe0c0 f8c6a0 e09e7e b8705e 844a48'),
    'skin1':  R('ffe4bc f6cc9e e6a87a c47f5a 965842 663a34'),
    'skin2':  R('f0c496 dca474 c08254 9a603f 704232 4c2a28'),
    'skin3':  R('cc9468 b27850 93593a 70402e 502a26 381c1e'),
    'skin4':  R('a87050 8c583e 6e402e 502c26 3a1e20 28161a'),
    # haret
    'h_black':     R('6c5c74 4a3e50 362b3a 2a202c 201822 1a1218'),
    'h_blueblack': R('8088b8 565c8a 40446a 303250 24243c 1a1a2c'),
    'h_dbrown':    R('b07c54 875638 643c2a 4a2a22 361e1e 26161a'),
    'h_brown':     R('e0a468 ba7a46 92592f 6e4028 4e2c22 361e1c'),
    'h_blond':     R('fff0a4 f8d068 e2a844 b87a34 86522a 583420'),
    'h_lblond':    R('fffbd0 fbe896 ebca6c c69a4e 946a3c 63442c'),
    'h_red':       R('f8a470 dc6e44 b84a34 8e322e 662428 42181e'),
    'h_ginger':    R('ffd084 ffa04c ee7632 c04e2a 8a3426 5a2220'),
    'h_grey':      R('fbf7f0 dcd4ce b6aca8 8c8288 645a66 443c48'),
    'h_white':     R('ffffff f6f0ea dcd2cc b4a8a8 8a7e84 5e5460'),
}
# de gamla fargnamnen i figurernas beskrivningar → ramp
GAMLA = {'lgrey': 'white', 'grey': 'stone', 'dgrey': 'iron', 'charcoal': 'iron', 'tan': 'wood', 'brown': 'oak', 'dbrown': 'dark',
         'dred': 'wine', 'violet': 'violet', 'dteal': 'sea', 'blond': 'sand', 'gold': 'gold'}


def ramp(n):
    if isinstance(n, (list, tuple)):
        return n
    return P[GAMLA.get(n, n)] if GAMLA.get(n, n) in P else P[n]


def mix(a, b, k):
    return tuple(int(round(a[i] * (1 - k) + b[i] * k)) for i in range(3)) + (255,)


def linje(c):
    """konturens ton: mork ton av fargen innanfor"""
    return mix(tuple(int(v * 0.34) for v in c[:3]) + (255,), INK, 0.5)


def C(c):
    """farg: '#hex', (ramp, ton) som 'red2' eller en fardig fargtupel"""
    if c is None or isinstance(c, tuple):
        return c
    if c not in _MINNE:
        _MINNE[c] = h(c) if c[0] == '#' else ramp(c[:-1])[int(c[-1])]
    return _MINNE[c]


_MINNE = {}


class Pix:
    def __init__(s, w, hh):
        s.w, s.h = w, hh
        s.p = {}

    def px(s, x, y, c):
        if 0 <= x < s.w and 0 <= y < s.h:
            if c is None:
                s.p.pop((x, y), None)
            else:
                s.p[(x, y)] = C(c)
        return s

    def get(s, x, y):
        return s.p.get((x, y))

    def rect(s, x, y, w, hh, c):
        c = C(c)
        for j in range(hh):
            for i in range(w):
                s.px(x + i, y + j, c)
        return s

    def hl(s, x, y, w, c):
        return s.rect(x, y, w, 1, c)

    def vl(s, x, y, hh, c):
        return s.rect(x, y, 1, hh, c)

    def line(s, x0, y0, x1, y1, c, t=1):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
            s.rect(x, y, t, 1, c)
        return s

    def art(s, x, y, rader, leg):
        """teckenruta: leg = {tecken: farg}; mellanslag och punkt ar tomma"""
        for j, r in enumerate(rader):
            for i, ch in enumerate(r):
                if ch in ' .':
                    continue
                s.px(x + i, y + j, leg[ch])
        return s

    def blit(s, b, x, y, flip=False):
        for (i, j), c in b.p.items():
            s.px(x + ((b.w - 1 - i) if flip else i), y + j, c)
        return s

    # ---- former med ljus uppifran vanster
    def box(s, x, y, w, hh, r, t=2, botten=True):
        """plan framsida: ljus over- och vansterkant, skugga till hoger och nertill"""
        r = ramp(r)
        s.rect(x, y, w, hh, r[t])
        if w > 2:
            s.vl(x + w - 1, y, hh, r[min(5, t + 1)])
            s.vl(x, y, hh, r[max(0, t - 1)])
        if hh > 1:
            s.hl(x, y, w, r[max(0, t - 1)])
        if botten and hh > 2:
            s.hl(x, y + hh - 1, w, r[min(5, t + 1)])
        return s

    def skiva(s, x, y, w, hh, r):
        """bordsskiva sedd uppifran: ljus yta, glanskant upptill, framkant i skugga"""
        r = ramp(r)
        s.rect(x, y, w, hh, r[1])
        s.hl(x, y, w, r[0])
        s.px(x + w - 1, y, r[1])
        s.hl(x, y + hh - 1, w, r[2])
        s.vl(x + w - 1, y + 1, hh - 1, r[2])
        return s

    def cyl(s, x, y, w, hh, r):
        """staende rundstav/tunna"""
        r = ramp(r)
        for i in range(w):
            k = (i + 0.5) / w
            t = 1 if k < 0.2 else 0 if k < 0.38 and w > 4 else 1 if k < 0.42 else 2 if k < 0.7 else 3 if k < 0.9 or w < 5 else 4
            s.vl(x + i, y, hh, r[t])
        return s

    def ell(s, cx, cy, rx, ry, c):
        for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
            for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                    s.px(x, y, c)
        return s

    def boll(s, cx, cy, rx, ry, r, a=1, b=4, hard=0.0):
        """rund volym i tonerna a..b, ljuset uppifran vanster"""
        r = ramp(r)
        for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
            for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
                u, v = (x - cx) / rx, (y - cy) / ry
                d = u * u + v * v
                if d > 1.0:
                    continue
                n = (1 - d) ** 0.5
                l = -u * 0.45 - v * 0.62 + n * 0.64 + hard
                t = a if l > 0.80 else a + 1 if l > 0.42 else a + 2 if l > -0.05 else a + 3
                s.px(x, y, r[min(b, t)])
        return s

    def recolor(s, frm, to):
        frm, to = C(frm), C(to)
        for k, v in list(s.p.items()):
            if v == frm:
                s.p[k] = to
        return s

    def kontur(s, bara=None):
        """sel-out runt formen: varje tom punkt bredvid formen far en mork ton av grannfargen"""
        ny = {}
        for (x, y) in list(s.p):
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (x + dx, y + dy)
                if q in s.p or q in ny or not (0 <= q[0] < s.w and 0 <= q[1] < s.h):
                    continue
                g = [s.p[z] for z in ((q[0] - 1, q[1]), (q[0] + 1, q[1]), (q[0], q[1] - 1), (q[0], q[1] + 1)) if z in s.p]
                m = tuple(sum(c[i] for c in g) // len(g) for i in range(3)) + (255,)
                ny[q] = linje(m)
        s.p.update(ny)
        return s

    def img(s):
        tom = (0, 0, 0, 0)
        return Image.frombytes('RGBA', (s.w, s.h), bytes(v for y in range(s.h) for x in range(s.w) for v in s.p.get((x, y), tom)))


def spara(p, rel):
    f = os.path.join(UT, rel)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    im = p.img() if isinstance(p, Pix) else p
    if os.path.exists(f):
        g = Image.open(f)
        assert g.size == im.size, '%s: %s blev %s' % (rel, g.size, im.size)   # spelet raknar med storlekarna
    im.save(f, optimize=True)
    return rel


def karta(bilder, fil, K=4, bredd=1400, bg='8f9a8c', bg2=None):
    """oversikt: [(namn, Image|Pix)] forstorade K ganger"""
    ims = [(n, (b.img() if isinstance(b, Pix) else b)) for n, b in bilder]
    x = y = 8
    rh = 0
    pos = []
    for n, im in ims:
        if x + im.width * K > bredd - 8:
            x = 8
            y += rh + 10
            rh = 0
        pos.append((x, y))
        x += im.width * K + 10
        rh = max(rh, im.height * K)
    ut = Image.new('RGBA', (bredd, y + rh + 8), h(bg))
    for (n, im), (a, b) in zip(ims, pos):
        ut.alpha_composite(im.resize((im.width * K, im.height * K), 0), (a, b))
    d = os.path.join(ROOT, 'tools', 'out')
    os.makedirs(d, exist_ok=True)
    ut.save(os.path.join(d, fil))
