# -*- coding: utf-8 -*-
"""Golv (16x16, somlosa) och vaggar (16x16 framsida). Lugna ytor: monstret ska synas, men figurerna ska synas mest."""
from kit import Pix, P, C, mix, spara, karta, h, INK

G = {}
V = {}


def g(namn):
    def d(f):
        G[namn] = f
        return f
    return d


def yta(c):
    return Pix(16, 16).rect(0, 0, 16, 16, c)


def prick(p, lista, c):
    for x, y in lista:
        p.px(x % 16, y % 16, c)
    return p


# ---------------------------------------------------------------- korridoren: stora linoleumplattor med svag fas
def korridor(v):
    a = h('ece2d2')
    p = yta(a)
    p.hl(0, 15, 16, h('d9ccba')); p.vl(15, 0, 16, h('d9ccba'))
    p.hl(0, 0, 15, h('f6eee0')); p.vl(0, 0, 15, h('f6eee0'))
    prick(p, [(4, 5), (11, 9), (7, 12)] if v == 'a' else [(3, 10), (9, 4), (12, 12), (6, 7)], h('ddd0be'))
    if v == 'b':
        prick(p, [(5, 3), (6, 3), (10, 11)], h('f8f2e6')); prick(p, [(11, 6)], h('9fd4c6'))
    else:
        prick(p, [(9, 3)], h('e8b8b0'))
    return p


def tra(v, r, mork=False):
    """brador i forband, 4 rader a 4 bildpunkter"""
    r = P[r] if isinstance(r, str) else r
    p = yta(r[1])
    skarv = {'a': (5, 13, 2, 10), 'b': (11, 3, 14, 7)}[v]
    for j in range(4):
        y = j * 4
        p.hl(0, y, 16, r[0]); p.rect(0, y + 1, 16, 2, r[1]); p.hl(0, y + 3, 16, r[2])
        p.px(skarv[j], y, r[2]); p.px(skarv[j], y + 1, r[2]); p.px(skarv[j], y + 2, r[2])
        k = (skarv[j] + 5) % 16
        for q in range(3):
            p.px((k + q) % 16, y + (1 if j % 2 else 2), mix(r[1], r[2], .45))
    return p


TRA = [h('f7d9a6'), h('eec68c'), h('d9a86c'), h('b98450')]


def matta(v, r):
    """heltackningsmatta: tat, lugn vav med lite ljusare och morkare oglor"""
    r = [C(x) for x in r]
    p = yta(r[1])
    for y in range(16):
        for x in range(16):
            if (x + y * 2) % 4 == 0:
                p.px(x, y, mix(r[1], r[2], .30))
            elif (x * 3 + y * 5 + (4 if v == 'b' else 0)) % 23 == 0:
                p.px(x, y, mix(r[1], r[0], .45))
    if v == 'b':
        prick(p, [(4, 6), (11, 11)], r[0])
    return p


def kakel(v, s, r, fog):
    p = yta(fog)
    r = [C(x) for x in r]
    for y in range(0, 16, s):
        for x in range(0, 16, s):
            t = r[1]
            i = (x // s) * 5 + (y // s) * 3
            if s == 4 and i % 7 == (2 if v == 'a' else 4):
                t = r[2]
            if s == 4 and i % 9 == (5 if v == 'a' else 1):
                t = mix(r[1], r[0], .5)
            p.rect(x, y, s - 1, s - 1, t)
            p.hl(x, y, s - 1, mix(t, r[0], .6))
            if s > 4:
                p.vl(x, y, s - 1, mix(t, r[0], .6)); p.hl(x + 1, y + s - 2, s - 2, mix(t, r[2], .5))
                p.px(x + 2, y + 2, r[0])
    return p


def rutigt(v):
    p = Pix(16, 16)
    a, b = [h('fdf6e8'), h('f2e6d2'), h('dccbb4')], [h('62c8b4'), h('46b09e'), h('34907f')]
    for y in range(0, 16, 8):
        for x in range(0, 16, 8):
            q = a if (x + y) % 16 == 0 else b
            p.rect(x, y, 8, 8, q[1]); p.hl(x, y, 8, q[0]); p.vl(x, y, 8, q[0]); p.hl(x, y + 7, 8, q[2]); p.vl(x + 7, y, 8, q[2])
            if v == 'b':
                p.px(x + 2, y + 2, q[0]); p.px(x + 3, y + 2, q[0])
    return p


def labb(v):
    a = h('ccc6c4')
    p = yta(a)
    p.hl(0, 15, 16, h('b4adb0')); p.vl(15, 0, 16, h('b4adb0')); p.hl(0, 0, 15, h('dcd8d4')); p.vl(0, 0, 15, h('dcd8d4'))
    prick(p, [(4, 4), (10, 7), (6, 11), (12, 12)] if v == 'a' else [(3, 9), (9, 4), (12, 9)], h('bdb6b8'))
    if v == 'b':
        prick(p, [(6, 6), (7, 6), (6, 7)], h('9fd8c8')); prick(p, [(11, 12)], h('b6d88c'))
    return p


def personal(v):
    p = yta(h('f2b070'))
    p.hl(0, 15, 16, h('dd945a')); p.vl(15, 0, 16, h('dd945a')); p.hl(0, 0, 15, h('fac58a')); p.vl(0, 0, 15, h('fac58a'))
    p.vl(7, 1, 14, h('e8a264')) if v == 'a' else p.hl(1, 7, 14, h('e8a264'))
    prick(p, [(4, 5), (11, 10)], h('fbd29c'))
    return p


def gras(v):
    a, lj, mo, dj = h('74bd50'), h('94d264'), h('57a24a'), h('428a46')
    p = yta(a)
    tuvor = {'a': [(3, 4), (11, 11)], 'b': [(8, 3), (2, 11), (13, 13)], 'c': [(4, 12)]}[v]
    for x, y in tuvor:                         # tuva: tre stran med mork fot
        p.px(x, y, mo); p.px(x + 1, y + 1, mo); p.px(x, y + 1, dj); p.px(x + 2, y, lj); p.px(x + 2, y + 1, mo); p.px(x + 1, y - 1, lj)
    prick(p, [(7, 8), (14, 3), (1, 15)] if v == 'a' else [(5, 7), (12, 6)], lj)
    prick(p, [(8, 9), (13, 1), (5, 14)], mix(a, mo, .5))
    if v == 'c':
        for x, y, c1 in ((9, 4, 'fff8ec'), (12, 10, 'ffb0c4'), (3, 5, 'ffe070')):
            c1 = h(c1)
            p.px(x, y - 1, c1); p.px(x - 1, y, c1); p.px(x + 1, y, c1); p.px(x, y + 1, mix(c1, INK, .2)); p.px(x, y, h('f2a83c')); p.px(x, y + 2, dj)
    return p


def platta(v):
    f = h('a3978f')
    p = yta(f)
    ljus, bas, sk = h('ddd3c8'), h('cbbfb4'), h('b6a99f')
    for y, xs in ((0, ((0, 9), (9, 7))), (8, ((-4, 9), (5, 9), (14, 6)))):
        for x, w in xs:
            for i in range(w - 1):
                for j in range(7):
                    if 0 <= x + i < 16 or True:
                        q = (x + i) % 16 if y == 8 else x + i
                        if not 0 <= x + i < 16:
                            if x + i < 0:
                                q = x + i + 16
                            else:
                                continue
                        p.px(q, y + j, ljus if j == 0 or i == 0 else sk if j == 6 or i == w - 2 else bas)
    prick(p, [(4, 3), (11, 4)] if v == 'a' else [(3, 4), (12, 2), (9, 12)], sk)
    prick(p, [(2, 12), (8, 11)] if v == 'a' else [(6, 11)], ljus)
    return p


def tomt():
    p = yta(h('b8aca6'))
    prick(p, [(3, 4), (10, 9), (6, 13)], h('aba09c'))
    for i in range(0, 16, 4):
        p.hl(i, 0, 2, h('a1958f')); p.vl(0, i, 2, h('a1958f'))
    return p


def fiskben(v):
    r = [h('e2a468'), h('cc8a50'), h('b2703e'), h('8a5030')]
    p = Pix(16, 16)
    for y in range(16):
        for x in range(16):
            s = (x // 8) % 2
            k = (x + y) % 8 if s == 0 else (y - x) % 8
            b = ((x + y) // 8 if s == 0 else (y - x) // 8) % 2
            t = r[1] if b == 0 else mix(r[1], r[2], .5)
            if k % 4 == 0:
                t = r[3] if k == 0 else r[2]
            elif k % 4 == 1:
                t = mix(t, r[0], .6)
            p.px(x, y, t)
    return p


def farggolv(v):
    p = yta(h('ddd5cc'))
    p.hl(0, 15, 16, h('cbc1b8')); p.vl(15, 0, 16, h('cbc1b8')); p.hl(0, 0, 15, h('ebe5dc'))
    if v == 'a':
        prick(p, [(4, 5), (11, 11)], h('cfc6bc')); prick(p, [(12, 4)], P['blue'][1])
    else:
        prick(p, [(9, 4), (10, 4), (10, 5), (9, 5), (8, 5)], P['red'][1]); prick(p, [(12, 7)], P['red'][1])
        prick(p, [(3, 10), (4, 11), (3, 11)], P['yellow'][1]); prick(p, [(12, 13)], P['green'][1])
    return p


def stjarngolv(v):
    p = yta(h('313c78'))
    for y in range(16):
        for x in range(16):
            if (x + y) % 16 in (0,) or (x - y) % 16 == 0:
                p.px(x, y, h('3d4a8c'))
    prick(p, [(3, 9), (13, 5)], h('283064'))
    if v == 'a':
        prick(p, [(7, 3), (9, 3), (8, 2), (8, 4)], h('d8963a')); p.px(8, 3, h('ffe792'))
    else:
        prick(p, [(8, 1), (8, 5), (6, 3), (10, 3)], h('d8963a')); prick(p, [(8, 2), (8, 4), (7, 3), (9, 3)], h('f6c65a')); p.px(8, 3, h('fffbd0'))
        prick(p, [(3, 12), (12, 13)], h('8ea0dc'))
    return p


def sand(v):
    p = yta(h('f0d498'))
    prick(p, [(3, 3), (10, 6), (6, 12), (14, 13)], h('dfba7a')); prick(p, [(4, 3), (11, 6), (13, 10), (1, 9)], h('fae7b6'))
    if v != 'a':
        for x in range(5):
            p.px(5 + x, 8 + (1 if x in (1, 2, 3) else 0), h('dfba7a')); p.px(6 + x, 7 + (1 if x in (1, 2) else 0), h('fae7b6'))
    if v == 'c':
        q = P['pink']
        p.art(9, 2, ['.a.', 'aba', 'bcb', '.d.'], {'a': q[0], 'b': q[1], 'c': q[2], 'd': q[3]})
        q = P['orange']
        p.art(2, 11, ['..a..', '.aba.', 'abbbc', '.b.c.'], {'a': q[1], 'b': q[2], 'c': q[3]})
    return p


def simkakel(v):
    return kakel(v, 4, ('eefafc', 'd3eef6', '9fd6ec'), h('b8dcea')) if False else _simk(v)


def _simk(v):
    p = yta(h('b4d6e2'))
    for y in range(0, 16, 4):
        for x in range(0, 16, 4):
            i = (x // 4) * 3 + (y // 4) * 5
            t = h('d6eef5')
            if i % 8 == (3 if v == 'a' else 6):
                t = h('a4d8ec')
            p.rect(x, y, 3, 3, t); p.hl(x, y, 3, mix(t, h('ffffff'), .55))
    return p


BLA = ('#6b94dc', '#5078c6', '#3c5ca6')
GRON = ('#b2e0a4', '#94cc92', '#74b080')
ROD = ('#f2a094', '#dc7a78', '#b85a66')
for v in 'ab':
    G['corridor_' + v] = korridor(v)
    G['wood_' + v] = tra(v, TRA)
    G['carpet_blue_' + v] = matta(v, BLA)
    G['carpet_green_' + v] = matta(v, GRON)
    G['carpet_red_' + v] = matta(v, ROD)
    G['tile_white_' + v] = kakel(v, 8, (h('fffdf6'), h('f6eee2'), h('e0d4c6')), h('d2c4b8'))
    G['tile_blue_' + v] = kakel(v, 4, (h('a8daf6'), h('72b4e6'), h('5498d4')), h('4a84c0'))
    G['checker_' + v] = rutigt(v)
    G['lab_' + v] = labb(v)
    G['staff_' + v] = personal(v)
    G['paving_' + v] = platta(v)
    G['parquet_' + v] = fiskben(v)
    G['paint_' + v] = farggolv(v)
    G['starfloor_' + v] = stjarngolv(v)
    G['pooltile_' + v] = _simk(v)
    G['gymfloor_' + v] = tra(v, [h('fbe0ac'), h('f2cd90'), h('e0b070'), h('c08a50')])
for v in 'abc':
    G['grass_' + v] = gras(v)
    G['sand_' + v] = sand(v)
G['plot_a'] = tomt()


# ================================================================ vaggar: 3 px ovankant, yta, 2 px golvlist
def vagg(yta_, lj, list_='white', golvlist='oak'):
    p = yta(C(yta_))
    r = P[list_]
    p.hl(0, 0, 16, r[0]); p.hl(0, 1, 16, r[1]); p.hl(0, 2, 16, r[4])
    p.hl(0, 3, 16, mix(C(yta_), INK, .22))        # listens skugga pa vaggen
    p.hl(0, 4, 16, C(lj))
    q = P[golvlist]
    p.hl(0, 14, 16, q[1]); p.hl(0, 15, 16, q[4])
    return p


def panel(p, y, r, steg=4):
    """panel: liggande overlist och staende brador"""
    r = P[r]
    p.rect(0, y, 16, 14 - y, r[2])
    p.hl(0, y, 16, r[0]); p.hl(0, y + 1, 16, r[3])
    for x in range(0, 16, steg):
        p.vl(x, y + 2, 12 - y, r[1]); p.vl(x + steg - 1, y + 2, 12 - y, r[3])
    return p


def b_korridor():
    p = vagg('#f6ecd6', '#fdf6e6')
    p.rect(0, 9, 16, 5, P['green'][2]); p.hl(0, 9, 16, P['green'][0]); p.hl(0, 10, 16, P['green'][1]); p.hl(0, 13, 16, P['green'][3])
    return p


def b_klass():
    return panel(vagg('#fbe4a4', '#fff0c0'), 9, 'wood')


def b_skot():
    p = vagg('#f8f4ea', '#fffdf6', golvlist='teal')
    for y in range(4, 14, 4):
        p.hl(0, y + 3, 16, '#dcd4ca')
        for x in range((0 if (y // 4) % 2 else 4), 16, 8):
            p.vl(x + 3, y, 3, '#dcd4ca')
    p.hl(0, 7, 16, P['teal'][2]); p.hl(0, 8, 16, P['teal'][1]); p.hl(0, 9, 16, P['teal'][3])
    return p


def b_rektor():
    p = vagg('#7a4c30', '#9a6640', 'wood', 'dark')
    r = P['oak']
    for x in (0, 8):
        p.rect(x + 1, 5, 6, 8, r[3]); p.hl(x + 1, 5, 6, r[4]); p.vl(x + 1, 5, 8, r[4]); p.hl(x + 1, 12, 6, r[1]); p.vl(x + 6, 6, 7, r[2])
        p.vl(x + 7, 4, 10, r[2]); p.vl(x, 4, 10, r[1])
    return p


def b_psyk():
    p = vagg('#d9c8f0', '#ebdffa')
    for x, y in ((3, 6), (11, 6), (7, 10), (15, 10)):
        p.px(x, y, '#fbf4ff'); p.px(x - 1, y + 1, '#f2e6fc'); p.px(x + 1 if x < 15 else 0, y + 1, '#c4aee2'); p.px(x, y + 2, '#c4aee2')
    return p


def b_kurator():
    p = vagg('#a6e2d2', '#c2f0e2')
    p.hl(0, 9, 16, P['teal'][0]); p.hl(0, 10, 16, P['teal'][3]); p.rect(0, 11, 16, 3, P['teal'][2])
    for x in range(1, 16, 4):
        p.px(x, 6, '#e8fff6'); p.px(x + 2, 7, '#86ccba'); p.px(x + 1, 12, P['teal'][1])
    return p


def b_labb():
    p = vagg('#c4c4ca', '#d8d8dc', 'steel', 'iron')
    p.rect(0, 9, 16, 3, P['steel'][2]); p.hl(0, 9, 16, P['steel'][0]); p.hl(0, 11, 16, P['steel'][4])
    p.vl(5, 8, 5, P['steel'][1]); p.vl(6, 8, 5, P['steel'][3]); p.hl(0, 6, 16, P['teal'][2]); p.hl(0, 7, 16, P['teal'][4])
    return p


def b_personal():
    p = vagg('#fbeed4', '#fff8e6')
    p.rect(0, 4, 16, 4, P['orange'][2]); p.hl(0, 4, 16, P['orange'][1]); p.hl(0, 7, 16, P['orange'][4]); p.hl(0, 9, 16, P['orange'][1])
    return p


def b_mat():
    p = vagg('#fbf3e4', '#fffdf6')
    for x in range(0, 16, 8):
        p.rect(x, 4, 4, 6, P['red'][2]); p.hl(x, 4, 4, P['red'][1]); p.vl(x + 3, 4, 6, P['red'][3])
        p.hl(x, 10, 4, P['red'][3]); p.hl(x + 1, 11, 2, P['red'][3]); p.hl(x + 5, 10, 2, '#e4d6c4')
    return p


def b_toa():
    p = vagg('#7cbcec', '#a4d8f8', golvlist='royal')
    for y in range(4, 14, 3):
        p.hl(0, y + 2, 16, P['blue'][3])
        for x in range(0, 16, 4):
            p.px(x + 3, y, P['blue'][3]); p.px(x + 3, y + 1, P['blue'][3]); p.px(x, y, P['blue'][0])
    p.rect(0, 7, 16, 2, P['white'][1]); p.hl(0, 9, 16, P['blue'][4])
    return p


def b_bibl():
    p = panel(vagg('#5f9a6c', '#7cb482'), 10, 'oak')
    for x, y in ((2, 6), (10, 6), (6, 8), (14, 8)):
        p.px(x, y, P['gold'][1]); p.px(x, y + 1, '#3f7656'); p.px((x + 1) % 16, y, '#8cc48e')
    return p


def b_ute():
    r = P['red']
    p = Pix(16, 16).rect(0, 0, 16, 16, '#8e3440')
    for j, y in enumerate((4, 7, 10, 13)):
        for x in range(-4 if j % 2 else 0, 16, 8):
            for i in range(7):
                if 0 <= x + i < 16:
                    t = '#c85248' if (x + j * 3) % 5 else '#b84440'
                    p.px(x + i, y, '#de7262'); p.px(x + i, y + 1, t)
    w = P['white']
    p.hl(0, 0, 16, w[0]); p.hl(0, 1, 16, w[2]); p.hl(0, 2, 16, w[4]); p.hl(0, 3, 16, '#5c2434')
    p.hl(0, 15, 16, '#5c2434')
    return p


def b_musik():
    p = vagg('#8c3e5c', '#aa5470', 'wood', 'dark')
    for x in range(0, 16, 8):
        p.rect(x + 1, 5, 6, 8, '#7a3250'); p.hl(x + 1, 5, 6, '#a24e6c'); p.vl(x + 1, 5, 8, '#a24e6c'); p.hl(x + 1, 12, 6, '#5a2440'); p.vl(x + 6, 5, 8, '#5a2440')
        p.px(x + 3, 8, P['gold'][2]); p.px(x + 4, 9, P['gold'][3])
    return p


def b_bild():
    p = vagg('#f6efe4', '#fffcf4')
    p.rect(2, 5, 5, 6, '#fffdf6'); p.hl(2, 10, 5, '#d8ccbc'); p.vl(6, 5, 6, '#d8ccbc'); p.px(3, 7, P['red'][2]); p.px(4, 6, P['yellow'][2]); p.px(4, 8, P['green'][2]); p.px(5, 7, P['blue'][2]); p.px(4, 4, P['yellow'][1])
    p.px(11, 6, P['blue'][2]); p.px(12, 6, P['blue'][1]); p.px(11, 7, P['blue'][2]); p.px(11, 8, P['blue'][3]); p.px(13, 11, P['orange'][1]); p.px(14, 11, P['orange'][2]); p.px(14, 12, P['orange'][2])
    return p


def b_obs():
    p = vagg('#28306a', '#364088', 'steel', 'navy')
    p.ell(7.5, 8.5, 4.2, 4.2, P['steel'][1]); p.ell(7.5, 8.5, 3, 3, '#16183c'); p.px(4, 7, P['steel'][0]); p.px(10, 11, P['steel'][3]); p.px(11, 10, P['steel'][3])
    p.px(7, 7, P['gold'][0]); p.px(9, 9, '#8ea0dc'); p.px(1, 6, P['gold'][1]); p.px(14, 11, P['gold'][1]); p.px(13, 5, '#8ea0dc'); p.px(2, 11, '#8ea0dc')
    return p


def b_gym():
    p = panel(vagg('#f2ead8', '#fffaee', 'steel'), 8, 'wood')
    p.rect(0, 5, 16, 2, P['red'][2]); p.hl(0, 5, 16, P['red'][1]); p.hl(0, 7, 16, P['red'][4])
    return p


def b_sim():
    p = vagg('#eaf6f8', '#ffffff', golvlist='royal')
    for y in range(4, 14, 3):
        p.hl(0, y + 2, 16, '#c0dce6')
        for x in range(0, 16, 4):
            p.vl(x + 3, y, 2, '#c0dce6')
    for x in range(16):
        y = 9 + (1 if x % 8 in (2, 3, 4) else 0)
        p.px(x, y, P['blue'][1]); p.px(x, y + 1, P['blue'][2]); p.px(x, y + 2, P['blue'][3])
    return p


def fonster():
    p = Pix(16, 16)
    w = P['white']
    p.rect(1, 3, 14, 10, w[1]); p.hl(1, 3, 14, w[0]); p.vl(14, 3, 10, w[3]); p.hl(1, 12, 14, w[2])
    for x in (3, 9):
        p.rect(x, 5, 4, 6, P['sky'][2]); p.rect(x, 8, 4, 3, P['sky'][1]); p.hl(x, 5, 4, P['blue'][2])
        p.px(x + 2, 6, '#ffffff'); p.px(x + 1, 7, '#ffffff'); p.px(x + 3, 9, '#ffffff'); p.px(x + 2, 10, '#ffffff')
    p.kontur()
    p.hl(1, 13, 14, w[0]); p.hl(1, 14, 14, w[4])
    p.px(0, 13, w[4]); p.px(15, 13, w[4])
    return p


def dorr(oppen):
    p = Pix(16, 16)
    r = P['oak']
    p.rect(1, 1, 14, 15, r[2]); p.hl(1, 1, 14, r[0]); p.vl(1, 1, 15, r[1]); p.vl(14, 2, 14, r[4]); p.hl(2, 2, 12, r[4])
    if oppen:
        p.rect(3, 3, 10, 13, '#3a2830'); p.rect(3, 10, 10, 6, '#574248'); p.rect(3, 13, 10, 3, '#8a7468')
        q = P['wood']
        p.rect(3, 3, 4, 13, q[2]); p.vl(3, 3, 13, q[1]); p.vl(6, 3, 13, q[4]); p.px(5, 9, P['gold'][0]); p.rect(4, 5, 2, 3, P['sky'][2]); p.px(4, 5, P['sky'][0])
    else:
        q = P['wood']
        p.box(3, 3, 10, 13, 'wood'); p.rect(5, 5, 6, 4, P['sky'][2]); p.hl(5, 5, 6, P['blue'][3]); p.px(6, 7, '#ffffff'); p.px(7, 6, '#ffffff')
        p.rect(5, 11, 6, 3, q[3]); p.hl(5, 13, 6, q[1]); p.px(11, 10, P['gold'][0]); p.px(11, 11, P['gold'][3])
    for y in range(16):
        p.px(0, y, r[5]); p.px(15, y, r[5])
    p.hl(1, 0, 14, r[5])
    return p


def sidodorr():
    p = Pix(16, 16)
    r = P['wood']
    p.box(5, 1, 5, 14, 'oak'); p.box(8, 2, 6, 3, r); p.px(12, 3, P['gold'][0])
    return p.kontur()


V = {'wall_corridor': b_korridor, 'wall_class': b_klass, 'wall_nurse': b_skot, 'wall_office': b_rektor, 'wall_psych': b_psyk, 'wall_counsel': b_kurator, 'wall_lab': b_labb,
     'wall_staff': b_personal, 'wall_cafe': b_mat, 'wall_toilet': b_toa, 'wall_library': b_bibl, 'wall_outer': b_ute, 'wall_music': b_musik, 'wall_art': b_bild,
     'wall_observatory': b_obs, 'wall_gym': b_gym, 'wall_pool': b_sim, 'wall_window': fonster, 'wall_door_open': lambda: dorr(True), 'wall_door_closed': lambda: dorr(False), 'door_side': sidodorr}


def vag():
    p = yta(h('5a5464'))
    prick(p, [(3, 4), (9, 2), (13, 8), (6, 11), (1, 13)], h('665f70')); prick(p, [(5, 6), (11, 13), (14, 1), (8, 8)], h('4e4858'))
    return p


def vag_linje():
    p = vag()
    p.rect(3, 7, 10, 2, h('fbf1e0')); p.hl(3, 8, 10, h('d8c8b8')); p.hl(3, 9, 10, h('4a4454'))
    return p


def overgang():
    p = vag()
    for y in (1, 9):
        p.rect(1, y, 14, 4, h('f6ecdc')); p.hl(1, y, 14, h('fffdf6')); p.hl(1, y + 3, 14, h('d8c8b8')); p.hl(1, y + 4, 14, h('4a4454'))
        prick(p, [(5, y + 2), (11, y + 1)], h('e4d6c4'))
    return p


def kantsten():
    p = vag()
    g_ = platta('a')
    for (x, y), c in g_.p.items():
        if y < 7:
            p.px(x, y, c)
    w = P['white']
    p.hl(0, 7, 16, w[0]); p.hl(0, 8, 16, w[1]); p.hl(0, 9, 16, w[3]); p.hl(0, 10, 16, h('3e3848')); p.vl(15, 7, 3, w[3])
    return p


def bygg():
    for k, p in G.items():
        spara(p, 'floors/%s.png' % k)
    for k, f in V.items():
        spara(f(), 'walls/%s.png' % k)
    for k, f in (('road', vag), ('road_line', vag_linje), ('crosswalk', overgang), ('curb', kantsten)):
        spara(f(), 'street/%s.png' % k)
    return len(G) + len(V) + 4


if __name__ == '__main__':
    import sys
    if '--prov' not in sys.argv:
        print(bygg(), 'golv, vaggar och gata')
    rutor = []
    for k in sorted({q.rsplit('_', 1)[0] for q in G}):
        t = Pix(80, 48)
        vs = [G[k + s] for s in ('_a', '_b', '_c') if k + s in G]
        for y in range(3):
            for x in range(5):
                r = ((x * 73856093) ^ (y * 19349663)) % 10
                t.blit(vs[0] if r < 7 or len(vs) == 1 else vs[1] if r < 9 or len(vs) == 2 else vs[2], x * 16, y * 16)
        rutor.append((k, t))
    for k, f in V.items():
        t = Pix(48, 16)
        for x in range(3):
            t.blit(f(), x * 16, 0)
        rutor.append((k, t))
    for f in (vag, vag_linje, overgang, kantsten):
        t = Pix(48, 16)
        for x in range(3):
            t.blit(f(), x * 16, 0)
        rutor.append(('v', t))
    karta(rutor, 'ny-mark.png', 3, 1280)
