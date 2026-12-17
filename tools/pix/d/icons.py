# -*- coding: utf-8 -*-
"""Ikoner for Kunskapson (grafiker D). Krampor 12x12, granssnitt 16x16.
Ritade pixel for pixel som teckenrutnat (KEY i pal.py). Konturen laggs pa automatiskt runt fyllnaden;
tecknet '!' ar ett streck i konturfargen som ritas efterat (skakstreck)."""
from pal import *

I = {}
# ---------------------------------------------------------------- krampor 12 x 12
I['c_stagefright'] = [      # Scenskrack: skakande mikrofon
    "............",
    "....gggg....",
    "...gwgGgG...",
    "...ggGgGG...",
    "...gGgGGG...",
    "....GGGG....",
    ".....dd.....",
    ".!...bb...!.",
    "!....bb....!",
    ".!...bB...!.",
    ".....BB.....",
    "............",
]
I['c_spacey'] = [           # Rymdyra: en planet med ring snurrar ovanfor huvudet
    "............",
    ".....PP...y.",
    "....PPPPyy..",
    "..yyyyyyvV..",
    ".y..PvvV....",
    "...ssssss...",
    "..swosswos..",
    "..ssssssSS..",
    "..sssoosSS..",
    "...ssssSS...",
    "............",
    "............",
]
I['c_inky'] = [             # Blackfingrar: hand med farg pa fingrarna
    "............",
    "..B.B.B.....",
    "..B.B.B.B...",
    "..s.s.s.B...",
    "..s.s.s.s...",
    "..sssssss.B.",
    "..ssBBsss.s.",
    "..sBBBBssss.",
    "..ssBBssss..",
    "...ssssSS...",
    "....SSSS....",
    "............",
]
# ---------------------------------------------------------------- granssnitt 16 x 16
I['room_music'] = [
    "................",
    "......bbbbbbbbb.",
    "......bccccccbB.",
    "......bbbbbbbBB.",
    "......bB....bB..",
    "......bB....bB..",
    "......bB....bB..",
    "......bB....bB..",
    "......bB....bB..",
    "...bbbbB.bbbbB..",
    "..bccbbBbccbbB..",
    "..bcbbbBbcbbbB..",
    "..bbbbBBbbbbBB..",
    "...BBBB..BBBB...",
    "................",
    "................",
]
I['room_art'] = [
    "................",
    "............rr..",
    "...........rrR..",
    "....aaaaa.gGd...",
    "..aaaaaaaYyg....",
    ".aarraaaYyaaa...",
    ".arrraaYyaabaA..",
    ".aaraaaYaabbaA..",
    ".aaaaaaaaaabaA..",
    ".aayyaa..aaaaA..",
    ".ayyyaa..aaaA...",
    ".aayaaaeeaaAA...",
    "..aaaaeeeaAA....",
    "...AAAAAAAA.....",
    "................",
    "................",
]
I['room_observatory'] = [
    "................",
    "..y.......jyy...",
    ".yyy.....jyyYc..",
    "..y.....jyyYYc..",
    ".......jyyYY....",
    "......jyyYY.....",
    ".....jyyYY......",
    "....GyyYY.......",
    "...dG.hh........",
    "......hH........",
    ".....hhHh.......",
    ".....h.H.h......",
    "....hh.H.hh.....",
    "....h..H..h.....",
    "...hh..H..hh....",
    "................",
]
I['paw'] = [
    "................",
    "....faA..faA....",
    "....aaA..aaA....",
    "....aaA..aaA....",
    ".fa..A....A..fa.",
    ".aaA........aaA.",
    ".aaA..faaa..aaA.",
    "..A..faaaaA..A..",
    "....faaaaaaA....",
    "...faaaaaaaaA...",
    "...aaaaaaaaaA...",
    "...aaaaaaaAAA...",
    "....aaAAAAAA....",
    ".....AAAAAA.....",
    "................",
    "................",
]
I['medal'] = [
    "................",
    "...bbBwwWbbB....",
    "...bbBwwWbbB....",
    "...bbBwwWbbB....",
    "....bBwwWbB.....",
    ".....BwwWB......",
    "....jyyyyyY.....",
    "...jyyyyyyyY....",
    "..jyyyyDyyyyY...",
    "..yyyyDDDyyyY...",
    "..yyDDDDDDDyY...",
    "..yyyyDDDyyYY...",
    "..yyyDDyDDyYY...",
    "...yyyyyyyYY....",
    "....YYYYYYY.....",
    "................",
]
I['album'] = [
    "................",
    "..vvvvvvvvvvv...",
    ".PvvvvvvvvvvVw..",
    ".PvwwwwwwwvvVw..",
    ".PvwGGGGGwvvVw..",
    ".PvwwwwwwwvvVw..",
    ".PvvvvvvvvvvVw..",
    ".gvvvvyvvvvvVw..",
    ".PvvvyyyvvvvVw..",
    ".PvyyyyyyyvvVw..",
    ".gvvyyyyyvvvVw..",
    ".PvvyyvyyvvvVw..",
    ".PvvvvvvvvvvVw..",
    ".PVVVVVVVVVVVW..",
    "..WWWWWWWWWWWW..",
    "................",
]
I['island'] = [
    "................",
    "....eee.eeE.....",
    "...eelEeeeEE....",
    "..eE..hE...eE...",
    "..E...hH....E...",
    "......hH........",
    ".....hH.........",
    ".....hH.........",
    "....zhHzzz......",
    "..zzzzzzzzxx....",
    ".zzzzzzzzzzxxX..",
    ".bxxxxxxxxxXXbb.",
    ".bbcbbbbbbbcbbb.",
    "..bbbbcbbbBBB...",
    "................",
    "................",
]
I['rocket'] = [
    "................",
    ".......rr.......",
    "......nrrR......",
    "......nrrR......",
    ".....wwwwwg.....",
    ".....wNNNwg.....",
    ".....wNcNwg.....",
    ".....wNNNwg.....",
    ".....wwwwwg.....",
    "....rwwwwwgR....",
    "...nrwwwwwgrR...",
    "...nrrGGGGrrR...",
    "...nR.yyyY.RR...",
    "......nyyn......",
    ".......nn.......",
    "................",
]

# ---------------------------------------------------------------- Idrottson (s9)
I['c_sprain'] = [           # Stukad fot: fot med vitt bandage
    "............",
    "....ss......",
    "....ss......",
    "....ww......",
    "....wW......",
    "....wwW.....",
    "....wWww....",
    "...!wwwwss!.",
    "....sssssss.",
    "....SSSSSSS.",
    "............",
    "............",
]
I['c_cramp'] = [            # Kramp: ben med blixt
    "............",
    "...ss...y...",
    "...ss..yy...",
    "...sS.yyy...",
    "...sS..yy...",
    "...ss..y....",
    "...sS.......",
    "..!ss!......",
    "...sS.......",
    "...ssss.....",
    "...SSSS.....",
    "............",
]
I['c_chlorine'] = [         # Klorogon: rodogd med simglasogon i pannan
    "............",
    "..bbbbbbbb..",
    "..bcbBBcbB..",
    "..ssssssss..",
    "..srrssrrs..",
    "..srossros..",
    "..ssssssss..",
    "..sssoosss..",
    "...ssssss...",
    "....SSSS....",
    "............",
    "............",
]
I['c_nerves'] = [           # Tavlingsnerver: nummerlapp och svettdroppe
    "............",
    "...ssssss.c.",
    "..sossoss.c.",
    "..ssssssss..",
    "..sssoosss..",
    "...ssssss...",
    "..wwwwwwww..",
    "..wwrrwrrw..",
    "..wwrwwwrw..",
    "..wwrrwrrw..",
    "..WWWWWWWW..",
    "............",
]
I['room_gym'] = [           # gympasalen: basketboll
    "................",
    "................",
    ".....nnnnnn.....",
    "....nnynnnnn....",
    "...nyyHnnnnnn...",
    "...nnnHnnnnnn...",
    "..HHHHHHHHHHHH..",
    "..nnnnnHnnnnnn..",
    "..nnnnnHnnnnnn..",
    "..nnnnnHnnnnnn..",
    "...nnnnHnnnnn...",
    "...nnnnHnnnnn...",
    "....nnnHnnnn....",
    ".....nnnnnn.....",
    "................",
    "................",
]
I['room_pool'] = [          # simhallen: stege och vagor
    "................",
    "...g....g.......",
    "...gggggg.......",
    "...g....g.......",
    "...gggggg.......",
    "...g....g.......",
    "...gggggg.......",
    "...g....g.......",
    "..cc..cc..cc..c.",
    ".cbbccbbccbbccb.",
    ".bbbbbbbbbbbbbb.",
    ".bBBbbBBbbBBbbB.",
    ".BBBBBBBBBBBBBB.",
    "................",
    "................",
    "................",
]
I['ball'] = [               # Idrottson pa kartan: fotboll
    "................",
    ".....wwwwww.....",
    "....wwwooww.....",
    "...wwwooooww....",
    "..wwwwooowwww...",
    "..wowwwwwwwow...",
    "..oowwwwwwwoo...",
    "..oowwwwwwwoo...",
    "..wowwoowwwow...",
    "..wwwooooowww...",
    "...wwwooowww....",
    "....wwwwwww.....",
    ".....gggggg.....",
    "................",
    "................",
    "................",
]

ORDER = ['c_stagefright', 'c_spacey', 'c_inky', 'room_music', 'room_art', 'room_observatory', 'paw', 'medal',
         'album', 'island', 'rocket', 'c_sprain', 'c_cramp', 'c_chlorine', 'c_nerves', 'room_gym', 'room_pool', 'ball']
PAWKEY = dict(KEY, a=T2, A=T3, f=T1)


def icon(name):
    rows = I[name]
    n = 12 if name.startswith('c_') else 16
    c = grid(rows, n, n, PAWKEY if name == 'paw' else KEY)
    c.outline()
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == '!':
                c.px(x, y, OUT)
    return c


def build():
    out = {}
    for name in ORDER:
        icon(name).save('icons/%s.png' % name)
        out[name] = 'icons/%s.png' % name
    return out
