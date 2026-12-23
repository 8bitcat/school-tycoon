# -*- coding: utf-8 -*-
import os, glob
from kit import ROOT, spara, Pix, P
import saker2
from saker1 import O
A = os.path.join(ROOT, 'assets')
n = set()


def tomt_stall():
    p = Pix(40, 22); s = P['steel']
    p.hl(1, 5, 38, s[1]); p.hl(1, 6, 38, s[3]); p.vl(1, 6, 14, s[1]); p.vl(2, 6, 14, s[3]); p.vl(37, 6, 14, s[1]); p.vl(38, 6, 14, s[3]); p.hl(1, 18, 38, s[1]); p.hl(1, 19, 38, s[3])
    for x in range(6, 36, 5):
        p.vl(x, 7, 11, s[1]); p.vl(x + 1, 7, 11, s[3])
    p.kontur()
    return p


for d in ('objects', 'objects_rot', 'lecture', 'yard', 'street'):
    for f in glob.glob(os.path.join(A, d, '**', '*.png'), recursive=True):
        k = os.path.basename(f)[:-4]
        if k == 'bike_rack' and d == 'street':
            spara(tomt_stall(), 'street/bike_rack.png')
        elif k in O:
            spara(O[k], os.path.relpath(f, A).replace(os.sep, '/')); n.add(k)
print('skrev', len(n), 'kvar', set(O) - n)
