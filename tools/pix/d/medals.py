# -*- coding: utf-8 -*-
"""Game Center-medaljer (grafiker D): ritas i 64x64 och forstoras x8 till 512x512, RGB utan alfa.
Brons (_b) och guld (_g). I mitten gruppens ikon, forstorad x2 fran 16x16-ikonen (samma pixlar)."""
import os, math, random
from PIL import Image
from pal import *

GROUPS = [           # (grupp, ikonfil, forstoring)
    ('betyg', 'icons/grade_A.png', 2),
    ('elever', 'icons/student.png', 2),
    ('botade', 'icons/heart.png', 2),
    ('forskning', 'icons/flask.png', 2),
    ('stjarnor', 'icons/star.png', 2),
    ('kassa', 'icons/coin.png', 2),
    ('lek', 'emotes/e_sparkle_0.png', 4),      # 7x7-emoten, x4 for att fylla brickan
    ('samlingar', 'icons/album.png', 2),
    ('husdjur', 'icons/paw.png', 2),
    ('dagar', 'icons/calendar.png', 2),
    ('on', 'icons/island.png', 2),
    ('toppskola', 'icons/trophy.png', 2),
]
METAL = {
    'b': (SK1, SK2, SK3, SK4, SK5),
    'g': (GD1, GD2, GD3, GD4, '#8f6420'),
}
CX, CY = 31.5, 36.5


def medal(group, iconrel, k, tier):
    hi, lt, mid, dk, dk2 = METAL[tier]
    c = C(64, 64, CH1)
    rnd = random.Random(sum(ord(ch) for ch in group) * 7 + (1 if tier == 'g' else 0))
    for _ in range(34):                                   # kritprickar
        x, y = rnd.randrange(64), rnd.randrange(64)
        c.px(x, y, rnd.choice(['#3a5a47', '#3a5a47', CH2, CH2, '#7fa08a']))
    for x, y in ((5, 6), (57, 12), (8, 52), (55, 55)):    # sma kritkryss
        c.pts([(x, y), (x + 1, y + 1), (x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1)], '#cfe3d4')
    # bandet i skolans farger (blatt och gult)
    r = C(64, 64)
    stripes = [B4, B3, B3, B3, Y2, Y1, Y1, Y2, B3, B3, B2, B4]
    for y in range(0, 20):
        d = (y * 2) // 3
        for i, col in enumerate(stripes):
            r.px(12 + d + i, y, col)
        for i, col in enumerate(stripes):
            r.px(51 - d - i, y, col if col != B2 else B3)
    r.outline()
    c.blit(r)
    # ogla
    o = C(64, 64)
    o.rect(28, 8, 35, 12, mid); o.hl(28, 35, 8, lt); o.rect(30, 10, 33, 11, dk2); o.vl(35, 9, 12, dk)
    o.outline(); c.blit(o)
    # medaljen
    m = C(64, 64)
    for y in range(64):
        for x in range(64):
            dx, dy = x - CX, y - CY
            rr = math.hypot(dx, dy)
            a = math.atan2(dy, dx)
            tooth = 1.0 if math.cos(a * 30) > 0 else 0.0
            if rr > 24.9 + tooth:
                continue
            lightdir = (-dx - dy) / (rr + 0.001) / 1.4142       # 1 = uppe till vanster
            if rr > 21.2:                                        # rafflad kant
                col = lt if lightdir > 0.35 else (dk if lightdir < -0.45 else mid)
                if tooth == 0.0 and rr > 23.9:
                    col = dk if lightdir > -0.45 else dk2
            elif rr > 19.6:                                      # inre ring
                col = dk if lightdir > -0.2 else dk2
            elif rr > 18.2:                                      # emaljens kant
                col = B2 if lightdir > 0.55 else (NB1 if lightdir < -0.5 else B4)
            else:
                col = B3
            m.px(x, y, col)
    # glans pa kanten
    for a in (math.radians(215), math.radians(232)):
        m.px(int(round(CX + math.cos(a) * 22.6)), int(round(CY + math.sin(a) * 22.6)), hi)
        m.px(int(round(CX + math.cos(a) * 22.6)) + 1, int(round(CY + math.sin(a) * 22.6)), hi)
    m.outline()
    c.blit(m)
    ic = scale(from_png(iconrel), k)
    c.blit(ic, 32 - ic.w // 2, 37 - ic.h // 2)
    if tier == 'g':                                              # guldet glittrar
        for x, y in ((9, 26), (54, 30), (50, 60)):
            c.pts([(x, y - 2), (x, y - 1), (x, y + 1), (x, y + 2), (x - 2, y), (x - 1, y), (x + 1, y), (x + 2, y)], GD1)
            c.px(x, y, '#ffffff')
    return c


def build():
    out = []
    d = os.path.join(APP, 'gc')
    os.makedirs(d, exist_ok=True)
    for group, iconrel, k in GROUPS:
        for tier in ('b', 'g'):
            c = medal(group, iconrel, k, tier)
            assert all(p is not None for row in c.p for p in row), group
            im = c.img().convert('RGB').resize((512, 512), Image.NEAREST)
            name = '%s_%s.png' % (group, tier)
            im.save(os.path.join(d, name))
            out.append(name)
    return out
