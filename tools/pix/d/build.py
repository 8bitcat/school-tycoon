# -*- coding: utf-8 -*-
"""Bygger allt for grafiker D (Kunskapson, utbyggnaden 1.1): golv, vaggar, foremal, skoldjur, ikoner,
App Store-handelsens bilder, Game Center-medaljerna, manifest-d.json och forhandsbilder.
Kor:  python tools/pix/d/build.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import floors, walls, objects, pets, icons, event, medals
from pal import ASSETS, PREV, APP, ROOT, rgba

K = 4
INK = (43, 29, 46, 255)
BG = '#8e9a8e'
DARK = '#3a3440'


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


def tiled(rels, w, h):
    """Lagger golvrutor i ett rutnat; flera filer blandas i ett fast monster."""
    ts = [load(r) for r in rels]
    im = Image.new('RGBA', (w, h))
    for j, y in enumerate(range(0, h, 16)):
        for i, x in enumerate(range(0, w, 16)):
            im.alpha_composite(ts[(i * 7 + j * 3 + (i * j) % 3) % len(ts)], (x, y))
    return im


def flat(col, w, h):
    return Image.new('RGBA', (w, h), rgba(col))


def up(im, k=K):
    return im.resize((im.width * k, im.height * k), Image.NEAREST)


def save_prev(im, name):
    os.makedirs(PREV, exist_ok=True)
    im.save(os.path.join(PREV, name))


# ---------------------------------------------------------------- forhandsbilder
def preview_floors(man):
    groups = [('parquet', ['parquet_a', 'parquet_b']), ('paint', ['paint_a', 'paint_b']),
              ('starfloor', ['starfloor_a', 'starfloor_b']), ('sand', ['sand_a', 'sand_b', 'sand_c']),
              ('gymfloor', ['gymfloor_a', 'gymfloor_b']), ('pooltile', ['pooltile_a', 'pooltile_b'])]
    cells = []
    for g, names in groups:
        for n in names:
            cells.append((n, tiled([man[n]], 48, 48)))
        cells.append((g + ' (mix)', tiled([man[n] for n in names], 48, 48)))
    cols, cw, ch = 5, 52, 56
    rows = (len(cells) + cols - 1) // cols
    sheet = flat(DARK, cols * cw + 4, rows * ch + 2)
    for i, (label, im) in enumerate(cells):
        sheet.alpha_composite(im, (4 + (i % cols) * cw, 2 + (i // cols) * ch))
    sheet = up(sheet)
    d = ImageDraw.Draw(sheet)
    for i, (label, im) in enumerate(cells):
        d.text(((4 + (i % cols) * cw) * K, (2 + (i // cols) * ch + 49) * K), label, fill=(251, 247, 239, 255), font=font(11))
    save_prev(sheet, 'd-floors.png')


ROOMS = [
    ('Musiksalen', 'wall_music', ['parquet_a', 'parquet_b'],
     [('music_poster', 1, 'w'), ('piano', 2, 0), ('music_stand', 4, 1), ('drum_kit', 5, 0), ('guitar_stand', 7, 0),
      ('jukebox', 8, 0), ('golden_note', 9, 1), ('music_stand', 1, 1)]),
    ('Bildsalen', 'wall_art', ['paint_a', 'paint_b'],
     [('painting_sun', 5, 'w'), ('easel', 1, 0), ('art_table', 2, 1), ('pottery_wheel', 4, 0), ('sculpture', 6, 0),
      ('easel', 7, 1), ('golden_brush', 9, 0), ('pet_bed', 8, 2)]),
    ('Observatoriet', 'wall_observatory', ['starfloor_a', 'starfloor_b'],
     [('star_map', 4, 'w'), ('telescope', 1, 0), ('space_console', 2, 0), ('orrery', 5, 1), ('rocket_model', 6, 0),
      ('astronaut_statue', 7, 0), ('aquarium', 8, 1), ('golden_rocket', 0, 1), ('golden_paw', 0, 2)]),
    ('Gympasalen', 'wall_gym', ['gymfloor_a', 'gymfloor_b'],
     [('wall_bars', 4, 'w'), ('basket_hoop', 0, 0), ('basket_hoop', 9, 0), ('gym_mat', 2, 1), ('gym_bench', 5, 2), ('ball_cart', 7, 0), ('gym_mat', 6, 0)]),
    ('Simhallen', 'wall_pool', ['pooltile_a', 'pooltile_b'],
     [('pool', 2, 1), ('lifeguard_chair', 7, 0), ('swim_ring', 8, 2), ('swim_ring', 0, 2)]),
]


def preview_rooms(man):
    """Tre rum med vagg, golv och foremal + on med sand, palm, sten och snackrabatt + djuren."""
    W, RH = 10 * 16, 16 + 3 * 16 + 6
    sheet = flat(DARK, W + 8, (RH + 4) * (len(ROOMS) + 1) + 4)
    labels = []
    for r, (title, wall, fl, items) in enumerate(ROOMS):
        y0 = 4 + r * (RH + 4)
        room = tiled([man['floors'][f] for f in fl], W, 16 * 4)
        for i in range(10):
            room.alpha_composite(load(man['walls'][wall]), (i * 16, 0))
        for name, tx, ty in sorted(items, key=lambda it: (-1 if it[2] == 'w' else it[2])):
            im = load(man['objects'][name]['file'])
            if ty == 'w':
                room.alpha_composite(im, (tx * 16, 0))
            else:
                room.alpha_composite(im, (tx * 16, 16 + (ty + 1) * 16 - im.height))
        sheet.alpha_composite(room, (4, y0))
        labels.append((6, y0 + 16 * 4 + 1, title + '  (' + wall + ', ' + fl[0][:-2] + ')'))
    # on
    y0 = 4 + len(ROOMS) * (RH + 4)
    isl = tiled([man['floors'][f] for f in ('sand_a', 'sand_b', 'sand_a', 'sand_c', 'sand_b')], W, 16 * 4)
    for name, tx, ty in (('palm', 0, 2), ('rock', 3, 1), ('shell_bed', 4, 2), ('palm', 6, 3), ('rock', 8, 3), ('shell_bed', 9, 1)):
        im = load(man['objects'][name]['file'])
        isl.alpha_composite(im, (tx * 16, (ty + 1) * 16 - im.height))
    for i, pet in enumerate(pets.ORDER):
        sh = load(man['chars'][pet])
        isl.alpha_composite(sh.crop((0, 0, 16, 16)), (40 + i * 22, 44))
    sheet.alpha_composite(isl, (4, y0))
    labels.append((6, y0 + 16 * 4 + 1, 'Kunskapson (sand_a/b/c, palm, rock, shell_bed, skoldjuren)'))
    sheet = up(sheet)
    d = ImageDraw.Draw(sheet)
    for x, y, t in labels:
        d.text((x * K, y * K), t, fill=(251, 247, 239, 255), font=font(12))
    save_prev(sheet, 'd-rooms.png')


def preview_walls(man):
    names = list(man.keys())
    W = 8 * 16
    sheet = flat(DARK, (W + 6) * len(names) + 2, 16 + 32 + 12)
    fl = {'wall_music': 'parquet_a', 'wall_art': 'paint_a', 'wall_observatory': 'starfloor_a', 'wall_gym': 'gymfloor_a', 'wall_pool': 'pooltile_a'}
    for i, n in enumerate(names):
        im = tiled(['floors/%s.png' % fl[n]], W, 48)
        for k in range(8):
            im.alpha_composite(load(man[n]), (k * 16, 0))
        im.alpha_composite(load('walls/wall_window.png'), (48, 0))
        im.alpha_composite(load('walls/wall_door_closed.png'), (80, 0))
        sheet.alpha_composite(im, (4 + i * (W + 6), 2))
    sheet = up(sheet)
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names):
        d.text(((4 + i * (W + 6)) * K, 51 * K), n, fill=(251, 247, 239, 255), font=font(12))
    save_prev(sheet, 'd-walls.png')


def preview_objects(man):
    cells = []
    for name, e in man.items():
        for rel in e.get('frames', [e['file']]):
            cells.append((os.path.basename(rel)[:-4], load(rel), e))
    cols, cw, ch = 9, 36, 50
    rows = (len(cells) + cols - 1) // cols
    sheet = flat(DARK, cols * cw + 2, rows * ch + 2)
    for i, (label, im, e) in enumerate(cells):
        x0, y0 = 2 + (i % cols) * cw, 2 + (i // cols) * ch
        sheet.alpha_composite(flat(BG, cw - 2, ch - 8), (x0, y0))
        sheet.alpha_composite(im, (x0 + (cw - 2 - im.width) // 2, y0 + ch - 8 - 1 - im.height))
    sheet = up(sheet)
    d = ImageDraw.Draw(sheet)
    for i, (label, im, e) in enumerate(cells):
        x0, y0 = 2 + (i % cols) * cw, 2 + (i // cols) * ch
        d.text((x0 * K + 1, (y0 + ch - 8) * K + 2), '%s' % label, fill=(251, 247, 239, 255), font=font(10))
        d.text((x0 * K + 1, (y0 + ch - 8) * K + 14), '%dx%d' % im.size, fill=(196, 189, 176, 255), font=font(10))
    save_prev(sheet, 'd-objects.png')


def preview_pets(man):
    names = pets.ORDER
    bw = 64 + 6
    sheet = flat('#e4dfd2', len(names) * bw * 2 + 6, 48 + 22)
    floors_ = ['floors/parquet_a.png', 'floors/corridor_a.png', 'floors/sand_a.png', 'floors/starfloor_a.png']
    for i, n in enumerate(names):
        sh = load(man[n])
        x0 = 6 + i * bw * 2
        sheet.alpha_composite(flat('#f0eadc', 64, 48), (x0, 12))
        sheet.alpha_composite(sh, (x0, 12))
        bg = tiled([floors_[i]], 64, 48)
        bg.alpha_composite(sh, (0, 0))
        sheet.alpha_composite(bg, (x0 + bw, 12))
    sheet = up(sheet)
    d = ImageDraw.Draw(sheet)
    for i, n in enumerate(names):
        d.text(((6 + i * bw * 2) * K, 3 * K), n + '   (kolumner: sta, steg 1, steg 2, sitter/glad - rader: fram, bak, hoger)',
               fill=INK, font=font(11))
    # gang i verklig storlek x2 langst ner
    save_prev(sheet, 'd-pets.png')


def preview_icons(man):
    names = icons.ORDER
    cw, ch = 24, 28
    cols = len(names)
    bgs = ['#e4dfd2', '#fbf7ef', '#3b6fc2', '#2f4a3a', '#ffd95c']
    big = flat('#e4dfd2', cols * cw + 4, ch + 4)
    for i, n in enumerate(names):
        im = load(man[n])
        if im.width == 12:
            big.alpha_composite(flat('#fbf7ef', 12, 12), (4 + i * cw + 2, 4 + 2))
            big.alpha_composite(im, (4 + i * cw + 2, 4 + 2))
        else:
            big.alpha_composite(im, (4 + i * cw, 4))
    big = up(big, 8)
    d = ImageDraw.Draw(big)
    for i, n in enumerate(names):
        d.text(((4 + i * cw) * 8, 22 * 8), n, fill=INK, font=font(11))
    small = Image.new('RGBA', (cols * cw + 4, 20 * len(bgs)))
    for b, col in enumerate(bgs):
        small.alpha_composite(flat(col, cols * cw + 4, 20), (0, b * 20))
        for i, n in enumerate(names):
            im = load(man[n])
            small.alpha_composite(im, (4 + i * cw, b * 20 + 2))
    small = up(small, 2)
    sheet = flat('#e4dfd2', big.width, big.height + small.height + 8)
    sheet.alpha_composite(big, (0, 0))
    sheet.alpha_composite(small, (0, big.height + 4))
    save_prev(sheet, 'd-icons.png')


def preview_event():
    k = load('event/kort.png'); s = load('event/sida.png')
    sheet = flat(DARK, (480 + 270 + 12) * 2, (480 + 8) * 2)
    sheet.alpha_composite(up(k, 2), (8, 8))
    sheet.alpha_composite(up(s, 2), ((480 + 8) * 2, 8))
    save_prev(sheet, 'd-event.png')


def preview_gc(files):
    ims = [Image.open(os.path.join(APP, 'gc', f)).convert('RGBA').resize((128, 128), Image.NEAREST) for f in files]
    cols = 6
    rows = (len(ims) + cols - 1) // cols
    sheet = flat(DARK, cols * 136 + 8, rows * 150 + 8)
    d = ImageDraw.Draw(sheet)
    for i, (f, im) in enumerate(zip(files, ims)):
        x, y = 8 + (i % cols) * 136, 8 + (i // cols) * 150
        sheet.alpha_composite(im, (x, y))
        d.text((x, y + 130), f, fill=(251, 247, 239, 255), font=font(11))
    save_prev(sheet, 'd-gc.png')
    one = Image.open(os.path.join(APP, 'gc', files[1])).convert('RGBA')
    two = Image.open(os.path.join(APP, 'gc', files[0])).convert('RGBA')
    big = flat(DARK, 1024 + 24, 512 + 16)
    big.alpha_composite(two, (8, 8)); big.alpha_composite(one, (528, 8))
    save_prev(big, 'd-gc-stor.png')


# ---------------------------------------------------------------- bygget
def main():
    man = {'tile': 16}
    man['floors'] = floors.build()
    man['walls'] = walls.build()
    man['objects'], osz = objects.build()
    man['chars'] = pets.build()
    man['icons'] = icons.build()
    man['event'] = event.build()
    man['gc'] = medals.build()
    man['meta_d'] = {
        'petFrame': {'w': 16, 'h': 16, 'cols': ['stand', 'walk1', 'walk2', 'happy'], 'rows': ['south', 'north', 'east'],
                     'walkCycle': [1, 0, 2, 0]},
        'conditionIconSize': 12, 'uiIconSize': 16,
        'notes': [
            'Skoldjuren: ark 64x48, ruta 16x16, fotterna pa nedersta raden. Kaninen hoppar: steg 1 ar hoppet uppe, steg 2 landningen.',
            'event: assets/event/kort.png 480x270 och sida.png 270x480 (ritade i 240x135 resp. 135x240 och forstorade x2); '
            'app/store/event/kunskapson/kort.jpg 1920x1080 och sida.jpg 1080x1920.',
            'gc: app/gc/<grupp>_b.png (brons) och <grupp>_g.png (guld), 512x512 RGB.',
        ],
    }
    # kontroller
    n = 0
    for name, rel in list(man['floors'].items()) + list(man['walls'].items()):
        check(rel, (16, 16)); n += 1
    for rel, size in osz.items():
        check(rel, size); n += 1
    for name, rel in man['chars'].items():
        check(rel, (64, 48)); n += 1
    for name, rel in man['icons'].items():
        check(rel, (12, 12) if name.startswith('c_') else (16, 16)); n += 1
    check('event/kort.png', (480, 270)); check('event/sida.png', (270, 480)); n += 2
    for f, size in (('kort.jpg', (1920, 1080)), ('sida.jpg', (1080, 1920))):
        im = Image.open(os.path.join(APP, 'store', 'event', 'kunskapson', f))
        assert im.size == size and im.mode == 'RGB', f
        n += 1
    assert len(man['gc']) == 24
    for f in man['gc']:
        im = Image.open(os.path.join(APP, 'gc', f))
        assert im.size == (512, 512) and im.mode == 'RGB', f
        n += 1
    with open(os.path.join(ASSETS, 'manifest-d.json'), 'w', encoding='utf-8') as f:
        json.dump(man, f, indent=1, ensure_ascii=False)
        f.write('\n')
    preview_floors(man['floors'])
    preview_walls(man['walls'])
    preview_objects(man['objects'])
    preview_rooms(man)
    preview_pets(man['chars'])
    preview_icons(man['icons'])
    preview_event()
    preview_gc(man['gc'])
    print('klart: %d golv, %d vaggar, %d foremal, %d skoldjur, %d ikoner, %d handelsebilder, %d medaljer (%d filer kontrollerade)'
          % (len(man['floors']), len(man['walls']), len(man['objects']), len(man['chars']), len(man['icons']),
             len(man['event']), len(man['gc']), n))


if __name__ == '__main__':
    main()
