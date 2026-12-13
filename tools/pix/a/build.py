# -*- coding: utf-8 -*-
"""Bygger allt for grafiker A: golv, vaggar, foremal, manifest-a.json och forhandsvisningar.
Kor:  python build.py"""
import os, sys, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import floors, walls, objects
from pal import ASSETS
from preview import load, sheet, PV, _cache


def check(rel):
    im = Image.open(os.path.join(ASSETS, rel)).convert('RGBA')
    lo, hi = im.getchannel('A').getextrema()
    hist = im.getchannel('A').histogram()
    assert sum(hist[1:255]) == 0, 'halvgenomskinligt: ' + rel
    return im.size


def previews(man):
    os.makedirs(PV, exist_ok=True)
    # --- golv: 3x3 av varje + blandade varianter ---
    cells = []
    for n in man['floors']:
        t = load(man['floors'][n]); im = Image.new('RGBA', (48, 48))
        for y in range(3):
            for x in range(3):
                im.alpha_composite(t, (x * 16, y * 16))
        cells.append((n, im))
    r = random.Random(1)
    bases = sorted(set(n.rsplit('_', 1)[0] for n in man['floors'] if n != 'plot_a'))
    for b in bases:
        im = Image.new('RGBA', (48, 48))
        vs = [n for n in man['floors'] if n.rsplit('_', 1)[0] == b]
        for y in range(3):
            for x in range(3):
                im.alpha_composite(load(man['floors'][r.choice(vs)]), (x * 16, y * 16))
        cells.append((b + ' (mix)', im))
    sheet(cells, 8, 48, 48, os.path.join(PV, 'a-floors.png'))
    # --- vaggar ---
    fl = {'wall_corridor': 'corridor_a', 'wall_class': 'wood_a', 'wall_nurse': 'tile_white_a', 'wall_office': 'carpet_blue_a',
          'wall_psych': 'carpet_green_a', 'wall_counsel': 'carpet_red_a', 'wall_lab': 'lab_a', 'wall_staff': 'staff_a',
          'wall_cafe': 'checker_a', 'wall_toilet': 'tile_blue_a', 'wall_library': 'carpet_blue_a', 'wall_outer': 'grass_a'}
    cells = []
    for n in walls.WALLS:
        im = Image.new('RGBA', (112, 32))
        for x in range(7):
            im.alpha_composite(load('walls/%s.png' % n), (x * 16, 0)); im.alpha_composite(load('floors/%s.png' % fl[n]), (x * 16, 16))
        im.alpha_composite(load('walls/wall_window.png'), (48, 0))
        im.alpha_composite(load('walls/wall_door_closed.png'), (64, 0))
        im.alpha_composite(load('walls/wall_door_open.png'), (96, 0))
        cells.append((n, im))
    im = Image.new('RGBA', (112, 32))
    for x in range(7):
        for y in range(2):
            im.alpha_composite(load('floors/corridor_a.png'), (x * 16, y * 16))
    for i, n in enumerate(walls.OVER):
        im.alpha_composite(load('walls/%s.png' % n), (8 + i * 24, 8))
    cells.append(('overlagg: window, door_open, door_closed, door_side', im))
    sheet(cells, 3, 112, 32, os.path.join(PV, 'a-walls.png'))
    # --- foremal ---
    names = list(man['objects'])
    cells = [(n, load(man['objects'][n]['file'])) for n in names]
    i = names.index('lab_bench') + 1
    cells.insert(i, ('lab_bench_2', load('objects/lab_bench_2.png')))
    sheet(cells, 10, 34, 42, os.path.join(PV, 'a-objects.png'))
    k = (len(cells) + 2) // 3
    for j in range(3):
        sheet(cells[j * k:(j + 1) * k], 7, 34, 42, os.path.join(PV, 'a-objects-%d.png' % (j + 1)))
    import scenes
    scenes.build()


def main():
    man = {'tile': 16, 'floors': floors.build(), 'walls': walls.build(), 'objects': objects.build()}
    n = 0
    for sec in ('floors', 'walls'):
        for k, rel in man[sec].items():
            assert check(rel) == (16, 16), rel; n += 1
    for k, e in man['objects'].items():
        for rel in e.get('frames', [e['file']]):
            assert check(rel) == (e['w'], e['h']), rel; n += 1
        assert e['w'] == max(1, e['fw']) * 16, k
    with open(os.path.join(ASSETS, 'manifest-a.json'), 'w', encoding='utf-8') as f:
        json.dump(man, f, indent=1)
    print('OK: %d filer, manifest-a.json skrivet' % n)
    _cache.clear()
    previews(man)


if __name__ == '__main__':
    main()
