# -*- coding: utf-8 -*-
"""App Store-handelsens bilder (grafiker D): Kunskapson i kvallsljus, utan text.
Scenen ritas i halv storlek (240x135 resp. 135x240) och forstoras x2 till assets/event/kort.png (480x270)
och sida.png (270x480). JPEG-kopiorna (x4 till, 1920x1080 / 1080x1920) laggs i app/store/event/kunskapson/."""
import os, math, random
from PIL import Image
from pal import *
import objects, pets

SKY = [(0.26, NB3), (0.22, NB2), (0.20, NB1), (0.14, B4), (0.09, PU3), (0.06, PU2), (0.03, PK)]
CONF = [R1, Y1, TQ1, PK, G1, W1, O1, B1]


def sky(c, H, rnd):
    y = 0
    for i, (frac, col) in enumerate(SKY):
        y1 = H if i == len(SKY) - 1 else y + int(round(frac * H))
        c.rect(0, y, c.w - 1, y1, col)
        y = y1
    for _ in range(c.w * H // 90):                         # stjarnor
        x, yy = rnd.randrange(c.w), rnd.randrange(int(H * 0.62))
        c.px(x, yy, rnd.choice([W1, W1, B1, Y1]))
    for _ in range(c.w // 28):
        x, yy = rnd.randrange(3, c.w - 3), rnd.randrange(3, int(H * 0.45))
        c.pts([(x - 1, yy), (x + 1, yy), (x, yy - 1), (x, yy + 1)], B1); c.px(x, yy, W1)


def moon(c, x, y):
    c.ell(x, y, x + 10, y + 10, W1)
    c.ell(x + 3, y - 1, x + 12, y + 8, NB3)
    c.pts([(x + 1, y + 6), (x + 2, y + 8)], W2)


def sea(c, H, rnd):
    c.rect(0, H, c.w - 1, c.h - 1, B3)
    c.rect(0, H, c.w - 1, H + 2, B2); c.hl(0, c.w - 1, H, PK)
    c.rect(0, H + (c.h - H) * 2 // 3, c.w - 1, c.h - 1, B4)
    for _ in range(c.w * (c.h - H) // 55):                 # vagstreck
        x, y = rnd.randrange(c.w), rnd.randrange(H + 3, c.h)
        n = rnd.choice([2, 3, 4, 5])
        deep = y > H + (c.h - H) * 2 // 3
        c.hl(x, x + n, y, B3 if deep else B2)
        if rnd.random() < 0.25 and not deep:
            c.hl(x + 1, x + n - 1, y - 1, B1)
    for _ in range(c.w // 8):                              # kvallsljuset speglas narmast horisonten
        x, y = rnd.randrange(c.w), rnd.randrange(H + 1, H + 7)
        c.hl(x, x + rnd.choice([2, 3]), y, PK if rnd.random() < 0.5 else B1)


def island(c, cx, cy, rx, ry, rnd):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            dx, dy = (x - cx) / float(rx), (y - cy) / float(ry)
            if dx * dx + dy * dy <= 1.0:
                c.px(x, y, SAND2)
                if dx * dx + ((y - 2 - cy) / float(ry)) ** 2 > 1.0:
                    c.px(x, y, SAND3)                       # mork kant nertill
                elif dx * dx + ((y + 3 - cy) / float(ry)) ** 2 > 1.0 and dy < 0:
                    c.px(x, y, SAND1)                       # ljus ovankant
    for _ in range(rx * ry // 5):
        x, y = rnd.randrange(cx - rx, cx + rx), rnd.randrange(cy - ry, cy + ry)
        if c.get(x, y) == SAND2:
            c.px(x, y, rnd.choice([SAND1, SAND1, SAND3]))
    for x in range(cx - rx - 2, cx + rx + 3):               # skum vid vattenlinjen
        dx = (x - cx) / float(rx + 2)
        if abs(dx) < 1:
            y = cy + int(round((ry + 1) * math.sqrt(1 - dx * dx)))
            if (x // 3) % 3 != 0:
                c.px(x, y, W1)
            if (x // 4) % 2 == 0:
                c.px(x, y + 2, B1)
    # grasplatan
    gx, gy, grx, gry = cx - rx // 12, cy - ry * 2 // 3, rx * 3 // 4, max(4, ry * 2 // 3)
    for y in range(gy - gry, gy + gry + 1):
        for x in range(gx - grx, gx + grx + 1):
            dx, dy = (x - gx) / float(grx), (y - gy) / float(gry)
            if dx * dx + dy * dy <= 1.0:
                c.px(x, y, G2 if dx * dx + ((y - 1 - gy) / float(gry)) ** 2 <= 1.0 else G3)
    for _ in range(grx * gry // 6):
        x, y = rnd.randrange(gx - grx, gx + grx), rnd.randrange(gy - gry, gy + gry)
        if c.get(x, y) == G2:
            c.px(x, y, rnd.choice([G1, G3]))


def school(w):
    """Tegelskola med klocktorn och flagga. Returnerar duk; marken ar dukens nedersta rad - 2."""
    H = 84
    c = C(w + 8, H)
    x0, gy = 4, H - 4
    x1 = x0 + w - 1
    cx = x0 + w // 2
    # kroppen i tegel
    c.rect(x0, gy - 34, x1, gy, R1)
    for y in range(gy - 34, gy, 4):
        c.hl(x0, x1, y + 3, R2)
        for x in range(x0 + (4 if ((y - gy) // 4) % 2 else 0), x1, 8):
            c.vl(x, y, y + 2, R2)
    c.vl(x0, gy - 34, gy, '#ea8089'); c.vl(x1, gy - 34, gy, R3); c.vl(x1 - 1, gy - 34, gy, R2)
    c.rect(x0, gy - 2, x1, gy, W4); c.hl(x0, x1, gy - 2, W3)
    # taket
    c.rect(x0 - 2, gy - 40, x1 + 2, gy - 35, B4); c.hl(x0 - 2, x1 + 2, gy - 40, '#33549a')
    c.hl(x0 - 2, x1 + 2, gy - 35, NB1); c.hl(x0 - 1, x1 + 1, gy - 34, W2)
    for x in range(x0, x1, 6):
        c.vl(x, gy - 39, gy - 36, NB1)
    # tornet
    tx0, tx1 = cx - 10, cx + 9
    c.rect(tx0, gy - 56, tx1, gy - 35, R1)
    for y in range(gy - 56, gy - 35, 4):
        c.hl(tx0, tx1, y + 3, R2)
    c.vl(tx0, gy - 56, gy - 35, '#ea8089'); c.vl(tx1, gy - 56, gy - 35, R3)
    c.ell(cx - 5, gy - 53, cx + 4, gy - 44, W1); c.ell(cx - 4, gy - 52, cx + 3, gy - 45, CREAM)
    c.vl(cx - 1, gy - 51, gy - 48, OUT); c.hl(cx - 1, cx + 2, gy - 48, OUT)
    c.hl(tx0 - 1, tx1 + 1, gy - 57, W2)
    for i in range(9):                                      # torntak
        c.hl(tx0 - 1 + i, tx1 + 1 - i, gy - 58 - i, B4)
        c.px(tx0 - 1 + i, gy - 58 - i, '#33549a'); c.px(tx1 + 1 - i, gy - 58 - i, NB1)
    # flaggstang och flagga
    c.vl(cx, gy - 78, gy - 67, W2); c.px(cx, gy - 79, Y1)
    c.rect(cx + 1, gy - 78, cx + 11, gy - 72, B3); c.hl(cx + 1, cx + 11, gy - 78, B2); c.hl(cx + 1, cx + 11, gy - 72, B4)
    c.pts([(cx + 11, gy - 75), (cx + 10, gy - 75)], None)
    c.rect(cx + 4, gy - 76, cx + 6, gy - 74, Y1); c.px(cx + 5, gy - 73, Y2)
    # fonster (tanda)
    def win(x, y, h):
        c.rect(x - 1, y - 1, x + 6, y + h, W1)
        c.rect(x, y, x + 5, y + h - 1, Y1); c.rect(x, y, x + 2, y + 1, YH)
        c.vl(x + 3, y, y + h - 1, T3); c.hl(x, x + 5, y + h // 2, T3)
        c.hl(x - 1, x + 6, y + h, W3)
    n = max(2, (w // 2 - 12) // 11)
    for i in range(n):
        for xx in (x0 + 4 + i * 11, x1 - 9 - i * 11):
            win(xx, gy - 30, 7); win(xx, gy - 16, 8)
    # port
    c.rect(cx - 7, gy - 19, cx + 6, gy - 3, W2); c.rect(cx - 5, gy - 17, cx + 4, gy - 3, T2)
    c.vl(cx - 1, gy - 17, gy - 3, T4); c.hl(cx - 5, cx + 4, gy - 17, T3); c.pts([(cx - 2, gy - 9), (cx + 1, gy - 9)], Y1)
    c.rect(cx - 4, gy - 15, cx - 3, gy - 12, Y1); c.rect(cx + 1, gy - 15, cx + 2, gy - 12, Y1)
    c.pts([(cx - 7, gy - 19), (cx + 6, gy - 19)], None)
    c.rect(cx - 9, gy - 2, cx + 8, gy, W3); c.hl(cx - 9, cx + 8, gy - 2, W2); c.hl(cx - 10, cx + 9, gy, W4)
    c.outline()
    return c


def dome(w=28):
    """Observatoriet: rund byggnad med vit kupol, glipa och teleskop."""
    c = C(w + 10, 44)
    x0, gy = 2, 41
    x1 = x0 + w - 1
    c.rect(x0, gy - 15, x1, gy, W2); c.rect(x0 + w * 2 // 3, gy - 15, x1, gy, W3); c.vl(x0, gy - 15, gy, W1)
    c.vl(x1, gy - 15, gy, W4)
    c.hl(x0, x1, gy - 10, TQ2); c.hl(x0, x1, gy - 9, TQ3)
    c.rect(x0 + 5, gy - 7, x0 + 9, gy, NB1); c.rect(x0 + 6, gy - 6, x0 + 8, gy - 4, Y1)       # dorr med ljus ruta
    c.rect(x0 + 15, gy - 7, x0 + 18, gy - 4, Y1); c.px(x0 + 15, gy - 7, YH)                   # fonster
    c.hl(x0, x1, gy, W4)
    # kupolen
    for y in range(gy - 29, gy - 15):
        for x in range(x0 - 1, x1 + 2):
            dx = (x + 0.5 - (x0 + w / 2.0)) / (w / 2.0 + 1)
            dy = (y + 0.5 - (gy - 15)) / 14.0
            if dx * dx + dy * dy <= 1.0:
                col = W1 if dx < 0.15 else (W2 if dx < 0.6 else W3)
                if dx * dx + dy * dy < 0.5 and dx < -0.1 and dy < -0.5:
                    col = '#ffffff'
                c.px(x, y, col)
    c.hl(x0 - 1, x1 + 1, gy - 16, W4); c.hl(x0 - 1, x1 + 1, gy - 15, W5)
    sx = x0 + w // 2 + 3
    c.rect(sx, gy - 28, sx + 3, gy - 17, NB2)                                                 # glipan
    c.outline()
    t = C(w + 10, 44)                                                                         # teleskopet
    t.line(sx + 1, gy - 22, sx + 9, gy - 32, Y2, 2); t.line(sx + 1, gy - 22, sx + 9, gy - 32, Y1, 1)
    t.px(sx + 10, gy - 33, B1)
    t.outline()
    for y in range(gy - 21, 44):                                                              # dolj delen inne i kupolen
        for x in range(t.w):
            t.p[y][x] = None
    c.blit(t)
    return c


def jetty_h(c, x0, x1, y):
    for x in range(x0 + 3, x1, 9):                           # palar
        c.rect(x, y + 5, x + 1, y + 11, T4); c.px(x, y + 12, B1); c.px(x + 2, y + 12, B1)
    c.rect(x0, y, x1, y + 3, T1); c.hl(x0, x1, y, FL1); c.hl(x0, x1, y + 4, T3); c.hl(x0, x1, y + 5, OUT)
    for x in range(x0 + 4, x1, 5):
        c.vl(x, y + 1, y + 3, T2)
    c.hl(x0, x1, y - 1, OUT)
    c.vl(x1 + 1, y, y + 4, OUT)


def jetty_v(c, x0, x1, y0, y1):
    for y in range(y0 + 8, y1, 14):
        for x in (x0 - 1, x1):
            c.rect(x, y, x + 1, y + 6, T4); c.hl(x - 1, x + 2, y + 7, B1)
    c.rect(x0, y0, x1, y1, T1)
    for y in range(y0 + 3, y1, 4):
        c.hl(x0, x1, y, T2)
    c.vl(x0, y0, y1, FL1); c.vl(x1, y0, y1, T3)
    c.rect(x0, y1 + 1, x1, y1 + 3, T3); c.hl(x0, x1, y1 + 4, OUT)
    c.vl(x0 - 1, y0, y1 + 3, OUT); c.vl(x1 + 1, y0, y1 + 3, OUT)
    for x in (x0 - 1, x1):                                   # pollare langst ut
        c.rect(x, y1 - 4, x + 1, y1 + 1, T4); c.px(x, y1 - 4, T2)


def kid(name, flip=False):
    """En elev framifran (B:s figurark, samma pixlar) som vinkar med ena armen."""
    sh = from_png('chars/%s.png' % name)
    f = C(16, 24)
    for y in range(24):
        for x in range(16):
            f.p[y][x] = sh.p[y][x]
    skin, sleeve = f.p[11][7], f.p[16][4]
    a = C(16, 24)
    a.pts([(12, 15), (12, 14), (13, 14)], sleeve)
    a.pts([(13, 13), (14, 12), (14, 11), (13, 12), (14, 10), (14, 9), (13, 9)], skin)
    a.outline()
    out = C(16, 24)
    out.blit(a); out.blit(f)
    return out.flip() if flip else out


def burst(c, cx, cy, r, col, col2, rnd, rays=12):
    for i in range(rays):
        a = 2 * math.pi * i / rays + 0.26
        for k, cc in ((1.0, col), (0.82, col), (0.62, col2), (0.42, col2)):
            x = int(round(cx + math.cos(a) * r * k)); y = int(round(cy + math.sin(a) * r * k * 0.95 + (1 - k) * 0))
            c.px(x, y, cc)
        x = int(round(cx + math.cos(a) * r * 1.0)); y = int(round(cy + math.sin(a) * r * 0.95))
        if i % 2 == 0:
            c.px(x, y + 2, col2)                              # fallande gnistor
            c.px(x, y + 4, col2 if rnd.random() < 0.5 else col)
    for i in range(rays):                                    # inre krans
        a = 2 * math.pi * (i + 0.5) / rays + 0.26
        x = int(round(cx + math.cos(a) * r * 0.55)); y = int(round(cy + math.sin(a) * r * 0.55))
        c.px(x, y, W1)
    c.pts([(cx, cy), (cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)], W1)


def trail(c, x, y0, y1, col):
    for y in range(y0, y1, 3):
        c.px(x + ((y // 3) % 2), y, col)


def confetti(c, rnd, n, x0, y0, x1, y1):
    for _ in range(n):
        x, y = rnd.randrange(x0, x1), rnd.randrange(y0, y1)
        col = rnd.choice(CONF)
        if rnd.random() < 0.5:
            c.hl(x, x + 1, y, col)
        else:
            c.vl(x, y, y + 1, col)


def put(c, o, x, gy, ground):
    """Lagger en delbild sa att dess markrad (ground, raknat fran delbildens topp) hamnar pa y = gy."""
    c.blit(o, x, gy - ground)


def scene(wide):
    rnd = random.Random(1101 if wide else 2202)
    if wide:
        c = C(240, 135); H = 82
        sky(c, H, rnd); moon(c, 208, 10); sea(c, H, rnd)
        trail(c, 44, 44, H - 6, Y2); trail(c, 196, 46, H - 20, PK); trail(c, 118, 30, 40, TQ1)
        burst(c, 44, 28, 17, Y1, O1, rnd); burst(c, 196, 32, 14, PK, PU1, rnd)
        burst(c, 118, 16, 11, TQ1, B1, rnd, 10); burst(c, 84, 40, 7, G1, G2, rnd, 8); burst(c, 158, 18, 6, W1, Y1, rnd, 8)
        island(c, 112, 94, 100, 15, rnd)
        put(c, dome(28), 150, 90, 41)
        put(c, school(92), 54, 92, 80)
        pl = objects.palm()
        put(c, pl, 14, 97, 38); put(c, pl.flip(), 176, 99, 38)
        put(c, objects.rock(), 60, 104, 15); put(c, objects.shell_bed(), 136, 105, 15)
        jetty_h(c, 198, 239, 100)
        for i, (n, x, fl) in enumerate((('student_06', 224, False), ('student_09', 210, False), ('student_03', 196, True))):
            put(c, kid(n, fl), x, 101, 23)
        put(c, pets.cat(0, 3), 158, 105, 15)
        confetti(c, rnd, 70, 40, 30, 200, 78)
        for x, col in ((44, Y1), (196, PK), (118, TQ1), (150, Y1), (90, PK)):     # speglingar i vattnet
            for k in range(3):
                c.hl(x - 3 + rnd.randrange(6), x + rnd.randrange(4), 114 + k * 5 + rnd.randrange(2), col)
    else:
        c = C(135, 240); H = 138
        sky(c, H, rnd); moon(c, 108, 14); sea(c, H, rnd)
        trail(c, 34, 62, H - 30, Y2); trail(c, 100, 56, H - 34, PK); trail(c, 66, 30, 44, TQ1)
        burst(c, 34, 44, 20, Y1, O1, rnd); burst(c, 100, 40, 17, PK, PU1, rnd)
        burst(c, 66, 16, 12, TQ1, B1, rnd, 10); burst(c, 14, 84, 7, G1, G2, rnd, 8); burst(c, 122, 78, 8, W1, Y1, rnd, 8)
        burst(c, 70, 66, 6, O1, Y1, rnd, 8)
        island(c, 67, 152, 66, 16, rnd)
        put(c, dome(26), 97, 147, 41)
        put(c, school(72), 24, 150, 80)
        pl = objects.palm()
        put(c, pl, -3, 156, 38)
        put(c, objects.rock(), 108, 160, 15); put(c, objects.shell_bed(), 28, 164, 15)
        jetty_v(c, 55, 80, 160, 204)
        for n, x, y, fl in (('student_03', 52, 176, True), ('student_09', 68, 182, False), ('student_06', 58, 196, True)):
            put(c, kid(n, fl), x, y, 23)
        put(c, pets.cat(0, 3), 70, 200, 15)
        confetti(c, rnd, 70, 8, 60, 127, 132)
        for x, col in ((34, Y1), (100, PK), (20, TQ1), (112, Y1)):
            for k in range(3):
                c.hl(x - 3 + rnd.randrange(6), x + rnd.randrange(4), 186 + k * 6 + rnd.randrange(2), col)
    return c


def build():
    d = os.path.join(APP, 'store', 'event', 'kunskapson')
    os.makedirs(d, exist_ok=True)
    out = []
    for name, wide in (('kort', True), ('sida', False)):
        c = scene(wide)
        assert all(p is not None for row in c.p for p in row), name
        im = scale(c, 2).img()
        path = os.path.join(ASSETS, 'event', name + '.png')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        im.save(path)
        big = im.convert('RGB').resize((im.width * 4, im.height * 4), Image.NEAREST)
        big.save(os.path.join(d, name + '.jpg'), 'JPEG', quality=92)
        out.append('event/%s.png' % name)
    return out
