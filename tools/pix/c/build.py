# -*- coding: utf-8 -*-
"""Bygger allt for grafiker C: emotes, skolgardens lekredskap, manifest-c.json och forhandsvisningar.
Kor:  python build.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import emotes, yard, rot
from pal import ASSETS, PREV, rgba

K = 4


def load(rel):
    return Image.open(os.path.join(ASSETS, rel.replace('/', os.sep))).convert('RGBA')


def check(rel, size):
    im = load(rel)
    assert im.size == size, '%s: %r != %r' % (rel, im.size, size)
    assert sum(im.getchannel('A').histogram()[1:255]) == 0, 'halvgenomskinligt: ' + rel
    return im


def font(n=10):
    try:
        return ImageFont.truetype('arial.ttf', n)
    except Exception:
        return ImageFont.load_default()


def tiled(rel, w, h):
    t = load(rel)
    im = Image.new('RGBA', (w, h))
    for y in range(0, h, t.height):
        for x in range(0, w, t.width):
            im.alpha_composite(t, (x, y))
    return im


def flat(col, w, h):
    return Image.new('RGBA', (w, h), rgba(col))


def up(im):
    return im.resize((im.width * K, im.height * K), Image.NEAREST)


def preview_emotes(man):
    cells = []
    for name in emotes.ORDER:
        e = man[name]
        for i, rel in enumerate(e['frames'] if isinstance(e, dict) else [e]):
            cells.append((name[2:] + (' %d' % i if isinstance(e, dict) else ''), load(rel)))
    cols, cw, ch = 9, 30, 28
    rows = (len(cells) + cols - 1) // cols
    bgs = [flat('#fbf7ef', cols * cw, rows * ch), tiled('floors/grass_a.png', cols * cw, rows * ch),
           tiled('floors/wood_a.png', cols * cw, rows * ch), tiled('floors/paving_a.png', cols * cw, rows * ch)]
    sheet = Image.new('RGBA', (cols * cw * K, len(bgs) * rows * ch * K), (0, 0, 0, 255))
    f = font(10)
    for b, bg in enumerate(bgs):
        for i, (label, im) in enumerate(cells):
            x = (i % cols) * cw + (cw - im.width) // 2
            y = (i // cols) * ch + 1 + (22 - im.height) // 2
            bg.alpha_composite(im, (x, y))
        sheet.alpha_composite(up(bg), (0, b * rows * ch * K))
        d = ImageDraw.Draw(sheet)
        for i, (label, im) in enumerate(cells):
            d.text(((i % cols) * cw * K + 4, b * rows * ch * K + (i // cols) * ch * K + 24 * K + 1), label,
                   fill=(43, 29, 46, 255), font=f)
    os.makedirs(PREV, exist_ok=True)
    sheet.save(os.path.join(PREV, 'c_emotes.png'))


def preview_yard(man):
    names = [n for n, _, _, _ in yard.REG]
    ims = {n: load(man[n]) for n in names}
    W = sum(im.width for im in ims.values()) + 8 * (len(names) + 1) + 14 + 8
    H = 56
    parts = []
    for bgrel in ('floors/grass_a.png', 'floors/paving_a.png'):
        bg = tiled(bgrel, W, H)
        x = 8
        for n in names:
            bg.alpha_composite(ims[n], (x, H - 4 - ims[n].height))
            x += ims[n].width + 8
        bg.alpha_composite(ims['goal'].transpose(Image.FLIP_LEFT_RIGHT), (x, H - 4 - 36))
        parts.append(bg)
    sheet = Image.new('RGBA', (W * K, H * K * len(parts)))
    for i, p in enumerate(parts):
        sheet.alpha_composite(up(p), (0, i * H * K))
    d = ImageDraw.Draw(sheet)
    x = 8
    for n in names:
        d.text((x * K, 2), '%s %dx%d' % (n, ims[n].width, ims[n].height), fill=(43, 29, 46, 255), font=font(11))
        x += ims[n].width + 8
    sheet.save(os.path.join(PREV, 'c_yard.png'))


ROT_KEYS = ['bench', 'locker_red', 'locker_blue', 'locker_green', 'vending', 'water_fountain',
            'bookshelf_tall', 'trophy_case']


def preview_rot(man):
    """Rad per foremal: fram (A:s bild), sida, spegelvand sida, bak."""
    cw, ch, cols = 128, 46, 2
    rows = (len(ROT_KEYS) + cols - 1) // cols
    bg = tiled('floors/wood_a.png', cw * cols, ch * rows)
    labels = []
    for i, key in enumerate(ROT_KEYS):
        side = load(man[key + '_side']['file'])
        ims = [load('objects/%s.png' % key), side, side.transpose(Image.FLIP_LEFT_RIGHT),
               load(man[key + '_back']['file'])]
        x0, y0 = (i % cols) * cw, (i // cols) * ch
        x = x0 + 6
        for im, t in zip(ims, ('fram', 'sida', 'spegel', 'bak')):
            slot = max(im.width, 16) + 8
            bg.alpha_composite(im, (x + (slot - im.width) // 2, y0 + ch - 3 - im.height))
            labels.append(((x + 1) * K, (y0 + 1) * K - 2, t))
            x += slot
        labels.append(((x0 + 6) * K, (y0 + 1) * K + 9, key))
    sheet = up(bg)
    d = ImageDraw.Draw(sheet)
    for x, y, t in labels:
        d.text((x, y), t, fill=(43, 29, 46, 255), font=font(11))
    sheet.save(os.path.join(PREV, 'c_rot.png'))


def preview_open(man):
    """Per farg: stangt och oppet framifran, stangt och oppet fran sidan, och oppet spegelvant."""
    cols = ('red', 'blue', 'green')
    cw, ch = 138, 46
    bg = tiled('floors/wood_a.png', cw, ch * len(cols))
    labels = []
    for i, col in enumerate(cols):
        key = 'locker_' + col
        so = load(man[key + '_side_open']['file'])
        ims = [load('objects/%s.png' % key), load(man[key + '_open']['file']),
               load(man[key + '_side']['file']), so, so.transpose(Image.FLIP_LEFT_RIGHT)]
        x, y0 = 6, i * ch
        for im, t in zip(ims, ('fram', 'oppen', 'sida', 'oppen', 'spegel')):
            bg.alpha_composite(im, (x + 4, y0 + ch - 3 - im.height))
            labels.append(((x + 1) * K, (y0 + 1) * K - 2, t))
            x += 26
        labels.append((6 * K, (y0 + 1) * K + 9, key))
    sheet = up(bg)
    d = ImageDraw.Draw(sheet)
    for x, y, t in labels:
        d.text((x, y), t, fill=(43, 29, 46, 255), font=font(11))
    sheet.save(os.path.join(PREV, 'c_open.png'))


def main():
    man ={'tile': 16, 'emotes': emotes.build(), 'yard': yard.build(), 'objects': rot.build()}
    n = 0
    for name, e in man['emotes'].items():
        w, h, nf = emotes.SIZES[name]
        files = e['frames'] if isinstance(e, dict) else [e]
        assert len(files) == nf, name
        for rel in files:
            check(rel, (w, h)); n += 1
    for name, fn, w, h in yard.REG:
        check(man['yard'][name], (w, h)); n += 1
    for name, fn, w, h, fw, fh in rot.REG:
        check(man['objects'][name]['file'], (w, h))
    with open(os.path.join(ASSETS, 'manifest-c.json'), 'w', encoding='utf-8') as f:
        json.dump(man, f, indent=2, ensure_ascii=False)
        f.write('\n')
    preview_emotes(man['emotes'])
    preview_yard(man['yard'])
    preview_rot(man['objects'])
    preview_open(man['objects'])
    print('klart: %d emotes (%d bilder totalt), %d lekredskap, %d vridna foremal'
          % (len(man['emotes']), n, len(man['yard']), len(man['objects'])))


if __name__ == '__main__':
    main()
