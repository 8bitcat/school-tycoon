# -*- coding: utf-8 -*-
"""Gemensamma hjalpmedel for grafiker B (figurer, ikoner, menyer) - School Tycoon."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
ASSETS = os.path.join(ROOT, 'assets')
PREV = os.path.join(ASSETS, '_preview')


def h(s):
    s = s.lstrip('#')
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


OUT = h('2b1d2e')
OUT2 = h('3d2a3f')

# hud: bas -> skugga ar nasta ton; sista ar en extra mork ton for skuggan pa morkaste huden
SKIN = [h(x) for x in ('f6c9a3', 'e0a47c', 'b8774f', '8a5236', '5c3524', '42251a')]

# (bas, skugga)
RAMP = {
    'white':    (h('fbf7ef'), h('e6e0d4')),
    'lgrey':    (h('e6e0d4'), h('c4bdb0')),
    'grey':     (h('c4bdb0'), h('948c80')),
    'dgrey':    (h('948c80'), h('615a52')),
    'charcoal': (h('615a52'), h('3d2a3f')),
    'tan':      (h('d9a066'), h('b87a45')),
    'brown':    (h('b87a45'), h('8f5a32')),
    'dbrown':   (h('8f5a32'), h('6b3f22')),
    'yellow':   (h('ffd95c'), h('f2b33d')),
    'gold':     (h('f2b33d'), h('b87a45')),
    'orange':   (h('ee7b3a'), h('d9493d')),
    'red':      (h('d9493d'), h('a8323a')),
    'dred':     (h('a8323a'), h('7a2430')),
    'pink':     (h('f29bb5'), h('c77ab8')),
    'purple':   (h('c77ab8'), h('8d5ba8')),
    'violet':   (h('8d5ba8'), h('5e3d78')),
    'sky':      (h('a6d8f0'), h('5fa8e0')),
    'blue':     (h('5fa8e0'), h('3b6fc2')),
    'royal':    (h('3b6fc2'), h('2c4a8a')),
    'navy':     (h('2c4a8a'), h('1f3260')),
    'lime':     (h('b8e07a'), h('6cc05a')),
    'green':    (h('6cc05a'), h('3e8f4a')),
    'forest':   (h('3e8f4a'), h('2a6142')),
    'teal':     (h('7fd8c8'), h('3aa89a')),
    'dteal':    (h('3aa89a'), h('2a6142')),
}

# (bas, skugga, glans)
HAIR = {
    'black':     (h('2e2224'), h('2b1d2e'), h('3b3b52')),
    'blueblack': (h('3b3b52'), h('2e2224'), h('615a52')),
    'dbrown':    (h('5a3a24'), h('2e2224'), h('9a5c2e')),
    'brown':     (h('9a5c2e'), h('5a3a24'), h('d9a441')),
    'blond':     (h('d9a441'), h('9a5c2e'), h('e8d07a')),
    'lblond':    (h('e8d07a'), h('d9a441'), h('fbf7ef')),
    'red':       (h('b8432f'), h('7a2430'), h('ee7b3a')),
    'ginger':    (h('ee7b3a'), h('b8432f'), h('f2b33d')),
    'grey':      (h('c4bdb0'), h('948c80'), h('e6e0d4')),
    'white':     (h('e6e0d4'), h('c4bdb0'), h('fbf7ef')),
}

# teckenkarta for ritade rutnat (ikoner, menyer)
LEG = {
    '.': None,
    'o': h('2b1d2e'), 'O': h('3d2a3f'),
    'w': h('fbf7ef'), 'W': h('e6e0d4'), 'g': h('c4bdb0'), 'G': h('948c80'), 'd': h('615a52'),
    'y': h('ffd95c'), 'Y': h('f2b33d'), 'n': h('ee7b3a'),
    'r': h('d9493d'), 'R': h('a8323a'),
    'p': h('f29bb5'), 'P': h('c77ab8'), 'v': h('8d5ba8'),
    'c': h('a6d8f0'), 'b': h('5fa8e0'), 'B': h('3b6fc2'), 'N': h('2c4a8a'),
    'l': h('b8e07a'), 'e': h('6cc05a'), 'E': h('3e8f4a'), 'F': h('2a6142'),
    't': h('7fd8c8'), 'T': h('3aa89a'),
    's': h('f6c9a3'), 'S': h('e0a47c'), 'k': h('b8774f'), 'K': h('8a5236'),
    'a': h('d9a066'), 'A': h('b87a45'), 'h': h('8f5a32'), 'H': h('6b3f22'),
    'x': h('2f4a3a'), 'X': h('24382d'),
    'm': h('5a3a24'), 'M': h('2e2224'),
    '~': h('c4bdb0'), '^': h('fbf7ef'),      # ritas utan kontur (anga, glans)
}
LEG['!'] = h('d9493d')
LEG['%'] = h('3b6fc2')
NOOUT = 'oO~^!%'


class Canvas:
    def __init__(self, w, hh):
        self.w, self.h = w, hh
        self.p = [[None] * w for _ in range(hh)]

    def px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.p[y][x] = c

    def get(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            return self.p[y][x]
        return None

    def hline(self, y, x0, x1, c):
        for x in range(x0, x1 + 1):
            self.px(x, y, c)

    def vline(self, x, y0, y1, c):
        for y in range(y0, y1 + 1):
            self.px(x, y, c)

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            self.hline(y, x0, x1, c)

    def grid(self, ox, oy, rows, leg=None):
        leg = leg or LEG
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == ' ':
                    continue
                c = leg[ch]
                if c is not None:
                    self.px(ox + i, oy + j, c)

    def outline(self, col=OUT, diag=False, skip=()):
        add = []
        skip = set(skip)
        for y in range(self.h):
            for x in range(self.w):
                if self.p[y][x] is not None:
                    continue
                nb = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]
                if diag:
                    nb += [(x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1), (x + 1, y + 1)]
                if any(self.get(a, b) is not None and (a, b) not in skip for a, b in nb):
                    add.append((x, y))
        for x, y in add:
            self.p[y][x] = col
        return self

    def blit(self, other, ox, oy):
        for y in range(other.h):
            for x in range(other.w):
                c = other.p[y][x]
                if c is not None:
                    self.px(ox + x, oy + y, c)

    def image(self):
        im = Image.new('RGBA', (self.w, self.h), (0, 0, 0, 0))
        pp = im.load()
        for y in range(self.h):
            for x in range(self.w):
                c = self.p[y][x]
                if c is not None:
                    pp[x, y] = c
        return im


def from_grid(rows, w=None, hh=None, leg=None, outline=False, col=OUT):
    w = w or max(len(r) for r in rows)
    hh = hh or len(rows)
    for r in rows:
        if len(r) != w:
            raise ValueError('radbredd %d != %d: %r' % (len(r), w, r))
    if len(rows) != hh:
        raise ValueError('antal rader %d != %d' % (len(rows), hh))
    c = Canvas(w, hh)
    c.grid(0, 0, rows, leg)
    if outline:
        skip = [(x, y) for y, r in enumerate(rows) for x, ch in enumerate(r) if ch in NOOUT]
        c.outline(col, skip=skip)
    return c


def save(im, rel):
    if isinstance(im, Canvas):
        im = im.image()
    path = os.path.join(ASSETS, rel.replace('/', os.sep))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path)
    return path


def up(im, k):
    if isinstance(im, Canvas):
        im = im.image()
    return im.resize((im.width * k, im.height * k), Image.NEAREST)


def font(size=11):
    try:
        return ImageFont.truetype('arial.ttf', size)
    except Exception:
        return ImageFont.load_default()


def check_alpha(im):
    """Alfa far bara vara 0 eller 255."""
    if im.mode != 'RGBA':
        return True
    lo, hi = im.getchannel('A').getextrema()
    hist = im.getchannel('A').histogram()
    return sum(hist[1:255]) == 0


def nine_slice(im, s, w, hh):
    """Dra ut en 9-slice-bild till w x h (hornen s x s tojs inte, mitten/kanter tojs med nearest)."""
    W, H = im.size
    out = Image.new('RGBA', (w, hh), (0, 0, 0, 0))
    xs = [(0, s, 0, s), (s, W - s, s, w - s), (W - s, W, w - s, w)]
    ys = [(0, s, 0, s), (s, H - s, s, hh - s), (H - s, H, hh - s, hh)]
    for (sy0, sy1, dy0, dy1) in ys:
        for (sx0, sx1, dx0, dx1) in xs:
            if dx1 <= dx0 or dy1 <= dy0:
                continue
            part = im.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), Image.NEAREST)
            out.paste(part, (dx0, dy0))
    return out
