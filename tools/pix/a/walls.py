# -*- coding: utf-8 -*-
"""Vaggframsidor 16x16 (somlosa i sidled) + overlagg (fonster, dorrar)."""
from pal import *


def base(wall, skirt_hi, skirt_lo, top=(W1, W2, W4)):
    c = C(16, 16, wall)
    c.hl(0, 15, 0, top[0]); c.hl(0, 15, 1, top[1]); c.hl(0, 15, 2, top[2])
    c.hl(0, 15, 14, skirt_hi); c.hl(0, 15, 15, skirt_lo)
    return c


def wall_corridor():
    c = base(CREAM, W4, W5)
    c.hl(0, 15, 3, '#e6d7b0')
    c.rect(0, 9, 15, 13, G2); c.hl(0, 15, 9, G3); c.hl(0, 15, 10, G1)
    for x in (7, 15):
        c.vl(x, 11, 13, G3)
    return c


def wall_class():
    c = base(LY, T3, T4)
    c.hl(0, 15, 3, '#f0d98e')
    c.rect(0, 9, 15, 13, T1); c.hl(0, 15, 8, T3); c.hl(0, 15, 9, FL1)
    for x in (3, 7, 11, 15):
        c.vl(x, 10, 13, T2)
    return c


def wall_nurse():
    c = base(W1, W3, W4)
    for x in (3, 7, 11, 15):
        c.vl(x, 3, 13, W2)
    for y in (3, 6, 10, 13):
        c.hl(0, 15, y, W2)
    c.rect(0, 7, 15, 9, TQ1)
    for x in (3, 7, 11, 15):
        c.vl(x, 7, 9, TQ2)
    c.hl(0, 15, 6, W3)
    return c


def wall_office():
    c = base(T3, T4, OUT2)
    c.hl(0, 15, 3, T4)
    for x0 in (0, 8):
        c.frame(x0 + 1, 5, x0 + 6, 12, T4)
        c.hl(x0 + 2, x0 + 5, 6, T2); c.vl(x0 + 2, 6, 11, T2)
    c.hl(0, 15, 13, T2)
    return c


def wall_psych():
    c = base(LAV1, W2, W4)
    c.hl(0, 15, 3, LAV2)
    for x0 in (0, 8):
        c.pts([(x0 + 2, 6), (x0 + 1, 7), (x0 + 3, 7), (x0 + 2, 8)], LAV2)
        c.pts([(x0 + 6, 10), (x0 + 5, 11), (x0 + 7, 11), (x0 + 6, 12)], LAV2)
        c.px(x0 + 2, 7, W1); c.px(x0 + 6, 11, W1)
    return c


def wall_counsel():
    c = base(TQ1, W2, W4)
    c.hl(0, 15, 3, '#62c4b3')
    for x0 in (0, 8):
        c.pts([(x0 + 1, 6), (x0 + 2, 5), (x0 + 3, 6), (x0 + 4, 7), (x0 + 5, 6), (x0 + 6, 5), (x0 + 7, 6), (x0, 7)], '#a9e6da')
    c.rect(0, 10, 15, 13, '#a9e6da'); c.hl(0, 15, 10, TQ2)
    for x in (3, 11):
        c.pts([(x, 12)], W1)
    return c


def wall_lab():
    c = base(W3, W4, W5)
    c.hl(0, 15, 3, W4)
    c.vl(15, 4, 13, '#b7b0a3')
    # ror
    c.hl(0, 15, 5, W1); c.hl(0, 15, 6, W2); c.hl(0, 15, 7, W5)
    c.rect(4, 4, 5, 8, W4); c.vl(4, 4, 8, W5); c.px(5, 4, W2)
    c.hl(0, 15, 10, TQ1); c.hl(0, 15, 11, TQ2); c.hl(0, 15, 12, W4)
    c.rect(11, 9, 12, 12, TQ3); c.px(11, 9, TQ2)
    c.pts([(1, 13), (9, 13)], W4)
    return c


def wall_staff():
    c = base(O1, T3, T4)
    c.hl(0, 15, 3, '#d9662c')
    c.rect(0, 10, 15, 13, CREAM); c.hl(0, 15, 9, W1); c.hl(0, 15, 10, '#e6d7b0')
    for x in (5, 13):
        c.pts([(x, 6)], Y1)
    return c


def wall_cafe():
    c = base(W1, W3, W4)
    for x in range(16):
        if (x // 4) % 2 == 0:
            c.vl(x, 3, 9, R1)
    c.hl(0, 15, 3, R2)
    for x in range(16):
        if (x // 4) % 2 == 1:
            c.px(x, 3, W3)
    c.hl(0, 15, 10, R2)
    c.rect(0, 11, 15, 13, W1)
    for x in (3, 7, 11, 15):
        c.vl(x, 11, 13, W2)
    return c


def wall_toilet():
    c = base(B2, B3, B4)
    for ty, y0 in enumerate((3, 7, 11)):
        for tx in range(4):
            if (ty == 1):
                c.rect(tx * 4, y0, tx * 4 + 2, y0 + 2, B1 if tx % 2 == 0 else W1)
    for x in (3, 7, 11, 15):
        c.vl(x, 3, 13, B3)
    for y in (6, 10):
        c.hl(0, 15, y, B3)
    c.hl(0, 15, 3, '#4f95d6')
    return c


def wall_library():
    c = base(G3, T3, T4)
    c.hl(0, 15, 3, G4)
    for x0 in (0, 8):
        c.pts([(x0 + 3, 5), (x0 + 2, 6), (x0 + 4, 6), (x0 + 3, 7)], G2)
        c.px(x0 + 3, 6, Y1)
        c.pts([(x0 + 7, 7), (x0 + 6, 8), (x0 + 7, 9)], G2); c.px((x0 + 8) % 16, 8, G2)
    c.hl(0, 15, 10, T4)
    c.rect(0, 11, 15, 13, T2); c.hl(0, 15, 11, T1)
    for x in (1, 5, 9, 13):
        c.vl(x, 12, 13, T3)
    return c


def wall_outer():
    c = base(R2, W4, W5, top=(W2, W3, W5))
    for r, y0 in enumerate((3, 7, 11)):
        off = 7 if r % 2 == 0 else 3
        c.hl(0, 15, y0, R1)
        c.hl(0, 15, y0 + 3, '#d2b09c')
        for x in (off, (off + 8) % 16):
            c.vl(x, y0, y0 + 2, '#d2b09c')
    c.pts([(2, 8), (3, 8), (12, 4), (10, 12), (11, 12)], '#c23f3c')
    c.hl(0, 15, 14, '#d2b09c')
    c.hl(0, 15, 14, W4)
    return c


# ---------- overlagg ----------
def wall_window():
    c = C(16, 16)
    c.rect(1, 3, 14, 12, W1)
    c.rect(2, 4, 13, 10, B1)
    c.rect(2, 9, 13, 10, B2)
    c.pts([(3, 6), (4, 6), (5, 6), (4, 5), (5, 5), (10, 7), (11, 7), (12, 7), (11, 6)], W1)
    c.pts([(10, 4), (11, 4), (11, 5)], '#c6e8f8')
    c.vl(7, 4, 10, W1); c.vl(8, 4, 10, W2)
    c.hl(1, 14, 12, W3); c.hl(1, 14, 11, W1)
    c.vl(14, 3, 10, W2)
    c.outline(OUT2)
    return c


def _doorframe(c):
    c.rect(1, 1, 14, 15, T3)
    c.hl(1, 14, 1, T2); c.vl(1, 1, 15, T2)
    c.vl(14, 2, 15, T4)


def wall_door_open():
    c = C(16, 16)
    _doorframe(c)
    c.rect(3, 3, 12, 15, OUT2)
    c.rect(3, 6, 12, 9, W5)
    c.rect(3, 10, 12, 12, W4)
    c.rect(3, 13, 12, 15, W3)
    c.pts([(7, 14), (10, 13), (11, 15)], W2)
    # dorrbladet, oppet inat till vanster
    c.rect(3, 3, 5, 15, T2); c.vl(3, 3, 15, T1); c.vl(6, 3, 15, OUT2)
    c.px(5, 9, Y1); c.px(5, 10, Y2)
    c.outline(OUT2)
    return c


def wall_door_closed():
    c = C(16, 16)
    _doorframe(c)
    c.rect(3, 3, 12, 15, T2)
    c.vl(3, 3, 15, T1); c.vl(12, 3, 15, T3); c.hl(3, 12, 3, T1)
    c.rect(5, 4, 10, 7, T4); c.rect(6, 5, 9, 6, B1); c.px(6, 5, W1); c.px(9, 6, B2)
    c.rect(6, 9, 9, 10, W1); c.hl(7, 8, 10, W4); c.px(6, 9, R1)
    c.px(11, 11, Y1); c.px(11, 12, Y2)
    c.rect(4, 14, 11, 15, T3)
    c.outline(OUT2)
    return c


def door_side():
    """Dorr i ost/vastvagg, sedd uppifran: troskel i mitten, dorrblad uppslaget at hoger."""
    c = C(16, 16)
    c.rect(5, 2, 10, 13, T1)
    for y in (4, 7, 10):
        c.hl(5, 10, y, T2)
    c.vl(5, 2, 13, FL1)
    c.rect(4, 0, 11, 1, T3); c.hl(4, 11, 0, T2)
    c.rect(4, 14, 11, 15, T3); c.hl(4, 11, 14, T2)
    c.rect(10, 2, 14, 3, T2); c.hl(10, 14, 2, FL1); c.px(13, 3, Y1)
    c.outline(OUT2)
    return c


WALLS = ['wall_corridor', 'wall_class', 'wall_nurse', 'wall_office', 'wall_psych', 'wall_counsel', 'wall_lab',
         'wall_staff', 'wall_cafe', 'wall_toilet', 'wall_library', 'wall_outer']
OVER = ['wall_window', 'wall_door_open', 'wall_door_closed', 'door_side']


def build():
    out = {}
    for n in WALLS + OVER:
        globals()[n]().save('walls/%s.png' % n); out[n] = 'walls/%s.png' % n
    return out


if __name__ == '__main__':
    print(len(build()), 'vaggar')
