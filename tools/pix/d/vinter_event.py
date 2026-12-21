# -*- coding: utf-8 -*-
"""App Store-handelsens bilder for Vintersportveckan (s102, 7-13 januari): skolan i sno en klar vinterdag, en
skridskobana framfor med elever i vintermossor, snogubbe, granar och snobollar. Ingen text i bilden.
Samma upplagg som event.py: halv storlek (240x135 / 135x240), x2 till assets/event/vinter_*.png och x4 till
app/store/event/vinter/kort.jpg (1920x1080) och sida.jpg (1080x1920).
Kor: python tools/pix/d/vinter_event.py"""
import os, math, random
from PIL import Image
from pal import *
import event

SNO1, SNO2, SNO3 = W1, '#dde7f0', '#b9c8d6'        # sno: ljus, skugga, djup skugga (samma som spelets snoRuta)
IS1, IS2, IS3 = '#dff0f6', '#bfe0ee', '#9cc8dc'   # isen (samma som js/vinter.js)
SKY = [(0.30, B2), (0.25, '#7fbce8'), (0.25, B1), (0.20, '#cfe9f6')]


def sky(c, H, rnd):
    y = 0
    for i, (frac, col) in enumerate(SKY):
        y1 = H if i == len(SKY) - 1 else y + int(round(frac * H))
        c.rect(0, y, c.w - 1, y1, col)
        y = y1


def sun(c, x, y, r):
    c.ell(x - r - 2, y - r - 2, x + r + 2, y + r + 2, '#cfe9f6')
    c.ell(x - r, y - r, x + r, y + r, YH)
    c.ell(x - r + 2, y - r + 2, x + r - 3, y + r - 3, '#fff6c8')


def hills(c, H, rnd):
    """Snotackta kullar langst bak, ljusare an marken framfor."""
    for x in range(c.w):
        h1 = int(7 + 4 * math.sin(x / 23.0) + 3 * math.sin(x / 9.0 + 1.3))
        c.vl(x, H - h1, H, SNO2)
        c.px(x, H - h1, W1)
        h2 = int(3 + 2 * math.sin(x / 15.0 + 2.0))
        c.vl(x, H - h2, H, '#e8eff5')


def pine(c, x, gy, h):
    """Gran med sno pa grenarna. x = stammens mitt, gy = marken."""
    c.rect(x - 1, gy - 3, x + 1, gy, T4)
    lv = 3
    for k in range(lv):
        top = gy - 3 - (k + 1) * h // lv - 2
        bot = gy - 3 - k * h // lv
        for y in range(top, bot + 1):
            half = max(0, (y - top) * (h // 2 - k * 2) // max(1, bot - top) // 2 + 1)
            c.hl(x - half, x + half, y, G3)
            c.px(x + half, y, G4); c.px(x - half, y, G3)
            if half > 1:
                c.px(x - half + 1, y, G2)
        c.hl(x - (bot - top) // 2, x - 1, bot, W1)            # sno pa grenen (ljuset fran vanster)
    c.px(x, gy - 3 - h - 2, W1)


def ground(c, H, rnd):
    c.rect(0, H, c.w - 1, c.h - 1, W1)
    for _ in range(c.w * (c.h - H) // 40):
        x, y = rnd.randrange(c.w), rnd.randrange(H + 2, c.h)
        c.hl(x, x + rnd.choice([2, 3, 4]), y, SNO2)
    for _ in range(c.w * (c.h - H) // 160):
        c.px(rnd.randrange(c.w), rnd.randrange(H + 2, c.h), '#ffffff')


def rink(c, x0, y0, x1, y1, rnd):
    """Skridskobanan: snovall runt om, blank is med ljus uppe till vanster, skarspar."""
    c.rect(x0 - 3, y0 - 3, x1 + 3, y1 + 3, W1)
    c.hl(x0 - 3, x1 + 3, y1 + 3, SNO2); c.hl(x0 - 2, x1 + 2, y1 + 4, SNO3)
    c.vl(x1 + 3, y0 - 2, y1 + 3, SNO2)
    c.rect(x0, y0, x1, y1, IS2)
    c.hl(x0, x1, y0, SNO3); c.vl(x0, y0, y1, SNO3)            # vallens skugga pa isen
    c.rect(x0 + 1, y1 - 2, x1, y1, IS3); c.rect(x1 - 2, y0 + 1, x1, y1, IS3)
    c.hl(x0 + 2, x1 - 6, y0 + 2, IS1); c.vl(x0 + 2, y0 + 2, y1 - 5, IS1)
    for i in range((x1 - x0) // 18):
        sx = x0 + 10 + i * 18
        c.hl(sx, sx + 4, y0 + 5, IS1); c.hl(sx + 2, sx + 7, y0 + 6, IS1)
    cx, cy, rx, ry = (x0 + x1) / 2.0, (y0 + y1) / 2.0, (x1 - x0) / 2.0 - 6, (y1 - y0) / 2.0 - 4
    for k in range(3):                                        # skarspar i ovaler
        for i in range(0, 360, 4):
            a = math.radians(i + k * 40)
            x = int(round(cx + math.cos(a) * rx * (0.55 + 0.2 * k))); y = int(round(cy + math.sin(a) * ry * (0.5 + 0.22 * k)))
            if rnd.random() < 0.7:
                c.px(x, y, '#eef8fb')


def head_top(sh):
    for y in range(24):
        if any(sh.p[y][x] is not None for x in range(16)):
            return y
    return 4


def beanie(f, col):
    """Vintermossa over haret, lika bred som huvudet, med tofs."""
    t = head_top(f)
    xs = [x for y in range(t, t + 7) for x in range(16) if f.p[y][x] is not None]
    l, r = min(xs), max(xs) + 1
    m = (l + r) // 2
    a, b, cc = col
    g = C(16, 24)
    for y in range(24):
        for x in range(16):
            g.p[y][x] = f.p[y][x]
    g.rect(m - 2, max(0, t - 4), m + 1, t - 1, OUT); g.rect(m - 1, max(0, t - 3), m, t - 2, W1)
    g.hl(l + 2, r - 3, t - 1, OUT); g.rect(l, t, r - 1, t + 4, OUT)
    g.rect(l + 1, t, r - 2, t + 2, a); g.hl(l + 2, l + 3, t, b); g.px(l + 1, t + 1, b)
    g.rect(r - 3, t + 1, r - 2, t + 2, cc)
    for xx in range(l + 3, r - 2, 3):
        g.vl(xx, t + 1, t + 2, cc)
    g.hl(l + 1, r - 2, t + 3, W1); g.hl(r - 3, r - 2, t + 3, W2)
    return g


def skater(name, col, flip=False, wave=True):
    f = event.kid(name) if wave else event.C(16, 24)
    if not wave:
        sh = from_png('chars/%s.png' % name)
        for y in range(24):
            for x in range(16):
                f.p[y][x] = sh.p[y][x]
    g = beanie(f, col)
    g.hl(4, 7, 23, OUT); g.hl(9, 12, 23, OUT)                 # skridskorna
    return g.flip() if flip else g


def snowman(c, x, gy):
    c.ell(x - 9, gy - 15, x + 9, gy, OUT); c.ell(x - 8, gy - 14, x + 8, gy - 1, W1)
    c.ell(x - 6, gy - 25, x + 6, gy - 12, OUT); c.ell(x - 5, gy - 24, x + 5, gy - 13, W1)
    c.ell(x - 4, gy - 32, x + 4, gy - 23, OUT); c.ell(x - 3, gy - 31, x + 3, gy - 24, W1)
    c.hl(x - 6, x + 6, gy - 2, SNO2); c.vl(x + 7, gy - 11, gy - 3, SNO2)
    c.vl(x + 5, gy - 21, gy - 14, SNO2); c.vl(x + 3, gy - 29, gy - 25, SNO2)
    c.pts([(x - 2, gy - 29), (x + 1, gy - 29)], OUT)          # ogon
    c.hl(x, x + 4, gy - 27, O1); c.px(x + 4, gy - 27, OD)       # moroten
    c.rect(x - 5, gy - 34, x + 4, gy - 33, OUT); c.rect(x - 3, gy - 39, x + 2, gy - 34, OUT); c.hl(x - 2, x + 1, gy - 35, R1)  # hatt
    c.rect(x - 6, gy - 23, x + 6, gy - 22, R1); c.vl(x + 4, gy - 22, gy - 18, R1); c.vl(x + 5, gy - 22, gy - 18, R2)  # halsduk
    for k in range(3):
        c.px(x, gy - 19 + k * 4, OUT)
    c.line(x - 6, gy - 18, x - 13, gy - 23, T4); c.line(x + 6, gy - 18, x + 13, gy - 22, T4)


def snowfall(c, rnd, n):
    for _ in range(n):
        x, y = rnd.randrange(c.w), rnd.randrange(c.h)
        if rnd.random() < 0.2:
            c.pts([(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)], '#ffffff')
        else:
            c.px(x, y, '#ffffff')


def snowball(c, x0, y0, x1, y1, t):
    """En snoboll i luften med ett streck efter sig."""
    for k in range(6):
        tt = t - k * 0.05
        if tt < 0:
            break
        x = x0 + (x1 - x0) * tt; y = y0 + (y1 - y0) * tt - math.sin(tt * math.pi) * 10
        if k:
            c.px(int(round(x)), int(round(y)), '#eef8fb')
        else:
            c.rect(int(round(x)) - 1, int(round(y)) - 1, int(round(x)) + 1, int(round(y)) + 1, OUT)
            c.px(int(round(x)), int(round(y)), W1)


def snow_roof(c, x0, x1, y):
    c.rect(x0, y - 2, x1, y, W1); c.hl(x0, x1, y + 1, SNO2)
    for x in range(x0, x1, 5):
        c.vl(x + 2, y + 1, y + 2, W1)


BLA = (B3, B2, B4)
ROD = (R1, '#f07a6a', R2)
GRO = (G3, G2, G4)


def scene(wide):
    rnd = random.Random(1303 if wide else 2404)
    if wide:
        c = C(240, 135); H = 80
        sky(c, H, rnd); sun(c, 206, 18, 8); hills(c, H, rnd); ground(c, H, rnd)
        for x, h in ((14, 26), (30, 20), (222, 24), (206, 18), (190, 14)):
            pine(c, x, H + 6, h)
        event.put(c, event.school(92), 74, 88, 80)
        snow_roof(c, 76, 171, 48); snow_roof(c, 108, 131, 30)
        snowman(c, 40, 112)
        rink(c, 70, 96, 226, 126, rnd)
        for n, x, y, col, fl, w in (('student_06', 84, 121, BLA, False, True), ('student_09', 112, 116, ROD, True, False),
                                    ('student_03', 140, 122, GRO, False, True), ('student_11', 168, 115, BLA, True, False),
                                    ('student_02', 196, 121, ROD, True, True)):
            event.put(c, skater(n, col, fl, w), x, y, 23)
        event.put(c, skater('student_05', BLA, False, False), 10, 128, 23)
        snowball(c, 22, 112, 60, 100, 0.55); snowball(c, 150, 102, 118, 96, 0.6)
        snowfall(c, rnd, 260)
    else:
        c = C(135, 240); H = 120
        sky(c, H, rnd); sun(c, 104, 26, 9); hills(c, H, rnd); ground(c, H, rnd)
        for x, h in ((10, 24), (124, 22), (112, 16)):
            pine(c, x, H + 6, h)
        event.put(c, event.school(84), 22, 128, 80)
        snow_roof(c, 24, 111, 88); snow_roof(c, 52, 71, 70)
        snowman(c, 22, 172)
        rink(c, 34, 150, 128, 222, rnd)
        for n, x, y, col, fl, w in (('student_06', 44, 176, BLA, False, True), ('student_09', 84, 170, ROD, True, False),
                                    ('student_03', 60, 200, GRO, False, True), ('student_11', 100, 196, BLA, True, True),
                                    ('student_02', 78, 218, ROD, False, False)):
            event.put(c, skater(n, col, fl, w), x, y, 23)
        snowball(c, 18, 196, 50, 180, 0.6)
        snowfall(c, rnd, 300)
    return c


def build():
    d = os.path.join(APP, 'store', 'event', 'vinter')
    os.makedirs(d, exist_ok=True)
    out = []
    for name, wide in (('kort', True), ('sida', False)):
        c = scene(wide)
        assert all(p is not None for row in c.p for p in row), name
        im = scale(c, 2).img()
        path = os.path.join(ASSETS, 'event', 'vinter_' + name + '.png')
        im.save(path)
        big = im.convert('RGB').resize((im.width * 4, im.height * 4), Image.NEAREST)
        big.save(os.path.join(d, name + '.jpg'), 'JPEG', quality=92)
        out.append(path)
    return out


if __name__ == '__main__':
    print(build())
