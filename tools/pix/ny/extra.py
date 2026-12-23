# -*- coding: utf-8 -*-
"""Nya bilder som spelet forr ritade med fyrkanter i koden: snon, julgranen och snoklapparna. Skriver manifest-e.json."""
import sys, os, json, glob
from kit import Pix, P, mix, h, INK, spara, karta, ROOT
W = P['white']; S = P['steel']; G = P['forest']; Q = P['gold']; R = P['red']; B = P['blue']; D = P['oak']
SN = tuple(h(c) for c in ('ffffff', 'f7fbfe', 'e8f1f8', 'd3e2ef', 'b7cce0', '94adc8'))


def sno(v):
    p = Pix(16, 16); p.rect(0, 0, 16, 16, SN[1])
    if v == 0:
        p.hl(3, 5, 4, SN[2]); p.hl(11, 12, 3, SN[2])
    elif v == 1:
        p.hl(2, 10, 6, SN[2]); p.hl(4, 11, 5, SN[3]); p.hl(3, 9, 4, SN[0]); p.px(12, 4, SN[0]); p.px(11, 4, SN[3])
    else:
        for x, y in ((4, 4), (7, 6), (5, 9), (8, 11)):     # fotspar
            p.rect(x, y, 2, 1, SN[3]); p.px(x, y + 1, SN[4]); p.hl(x, y + 2, 2, SN[0])
    return p


def snogang(v):
    p = Pix(16, 16); p.rect(0, 0, 16, 16, SN[2])
    for y in (0, 8):
        o = 0 if (y == 0) else 8
        p.hl(0, y + 7, 16, SN[3]); p.hl(0, y, 16, SN[1])
        for x in (o, ):
            p.vl((x + 7) % 16, y, 8, SN[3]); p.vl((x + 15) % 16, y, 8, SN[3])
    if v:
        p.rect(3, 3, 3, 2, SN[1]); p.hl(3, 5, 3, SN[3]); p.hl(10, 12, 3, SN[1])
    return p


def gran():
    p = Pix(28, 46)
    p.rect(12, 38, 5, 7, D[3]); p.vl(12, 38, 7, D[2]); p.vl(16, 38, 7, D[4]); p.hl(12, 38, 5, D[5])
    for y0, y1, w0, w1 in ((25, 39, 9, 26), (15, 28, 7, 20), (6, 18, 2, 14)):
        n = y1 - y0
        for i in range(n):
            w = w0 + (w1 - w0) * i / (n - 1)
            if i % 4 == 3:
                w += 1.5
            x0 = round(14 - w / 2); x1 = round(14 + w / 2)
            for x in range(x0, x1):
                k = (x - x0) / max(1, x1 - x0)
                t = 1 if k < .22 else 2 if k < .62 else 3 if k < .88 else 4
                if (x * 3 + (y0 + i) * 5) % 7 == 0:
                    t = min(4, t + 1)
                p.px(x, y0 + i, G[t])
        # taggig underkant med sno pa grenspetsarna
        w = w1
        for x in range(round(14 - w / 2), round(14 + w / 2)):
            if x % 3 != 0:
                p.px(x, y1, G[3 if x < 14 else 4])
            if x % 6 in (0, 1, 2) and x < 20:
                p.px(x, y1 - 2, SN[0]); p.px(x, y1 - 1, SN[3])
        p.hl(12 - (1 if w0 > 3 else 0), y0, 4 if w0 > 3 else 2, G[4]) if w0 > 3 else None
    for x, y, r in ((8, 35, R), (18, 33, Q), (13, 30, B), (20, 37, R), (10, 24, Q), (17, 23, R), (13, 14, R), (16, 17, B), (5, 37, B)):
        p.rect(x, y, 2, 2, r[2]); p.px(x, y, r[0]); p.px(x + 1, y + 1, r[3])
    p.art(10, 0, ['....a....', '...aab...', 'aaaabbbbb'.replace('aaaabbbbb', '.aaabbbb.'), '..aabbb..', '..ab.bc..', '..b...c..'], {'a': Q[0], 'b': Q[1], 'c': Q[3]})
    p.kontur(); return p


BILD = {'floors/snow_a': sno(0), 'floors/snow_b': sno(1), 'floors/snow_c': sno(2), 'floors/snowpath_a': snogang(0), 'floors/snowpath_b': snogang(1), 'objects/xmas_tree': gran()}
if __name__ == '__main__':
    if '--prov' in sys.argv:
        karta(list(BILD.items()), 'ny-extra.png', 6, 1000)
    else:
        for k, v in BILD.items():
            spara(v, k + '.png')
        m = {'chars': {os.path.basename(f)[:-4]: 'chars/' + os.path.basename(f) for f in sorted(glob.glob(os.path.join(ROOT, 'assets', 'chars', 'uniform_*.png')))}, 'floors': {}, 'objects': {}}
        for k in BILD:
            g, n = k.split('/'); m[g][n] = k + '.png'
        json.dump(m, open(os.path.join(ROOT, 'assets', 'manifest-e.json'), 'w', encoding='utf-8', newline='\n'), indent=1)
        print('extra', len(BILD), 'uniformer', len(m['chars']))
