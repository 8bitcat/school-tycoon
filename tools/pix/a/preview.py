# -*- coding: utf-8 -*-
"""Oversiktsbilder x4 och rumsscener."""
import os, json, random, sys
from PIL import Image, ImageDraw
from pal import ASSETS, rgba

PV = os.path.join(ASSETS, '_preview')
S = 4
_cache = {}


def load(rel):
    if rel not in _cache:
        _cache[rel] = Image.open(os.path.join(ASSETS, rel)).convert('RGBA')
    return _cache[rel]


def up(im, s=S):
    return im.resize((im.width * s, im.height * s), Image.NEAREST)


def sheet(cells, cols, cw, ch, path, bg='#8f9a8c', label=True):
    """cells: [(namn, bild)] - bilder i basupplosning, laggs i rutor cw x ch (baspixlar)."""
    rows = (len(cells) + cols - 1) // cols
    lab = 12 if label else 0
    W, H = cols * (cw * S + 8) + 8, rows * (ch * S + lab + 8) + 8
    im = Image.new('RGBA', (W, H), rgba('#3a3340'))
    d = ImageDraw.Draw(im)
    for i, (name, src) in enumerate(cells):
        x = 8 + (i % cols) * (cw * S + 8); y = 8 + (i // cols) * (ch * S + lab + 8)
        d.rectangle([x, y, x + cw * S - 1, y + ch * S - 1], fill=bg)
        big = up(src)
        im.alpha_composite(big, (x + (cw * S - big.width) // 2, y + ch * S - big.height))
        if label:
            d.text((x, y + ch * S), name, fill='#fbf7ef')
    im.save(path)
    return path


class Scene:
    def __init__(s, cols, rows):
        s.cols, s.rows = cols, rows
        s.im = Image.new('RGBA', (cols * 16, rows * 16), rgba('#2b1d2e'))
        s.objs = []
        s.rnd = random.Random(7)

    def floor(s, base, x0, y0, x1, y1, variants='ab'):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                v = s.rnd.choice(variants)
                s.im.alpha_composite(load('floors/%s_%s.png' % (base, v)), (x * 16, y * 16))

    def wall(s, name, x0, x1, y):
        for x in range(x0, x1 + 1):
            s.im.alpha_composite(load('walls/%s.png' % name), (x * 16, y * 16))

    def over(s, name, x, y):
        s.im.alpha_composite(load('walls/%s.png' % name), (x * 16, y * 16))

    def obj(s, name, tx, ty, dx=0):
        """tx,ty = fotavtryckets vanstra, nedersta ruta."""
        s.objs.append((ty, tx, name, dx))

    def render(s, path):
        for ty, tx, name, dx in sorted(s.objs):
            o = load('objects/%s.png' % name)
            s.im.alpha_composite(o, (tx * 16 + dx, (ty + 1) * 16 - o.height))
        up(s.im).save(path)
        return path
