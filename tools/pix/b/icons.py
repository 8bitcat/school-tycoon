# -*- coding: utf-8 -*-
"""Ikoner - School Tycoon (grafiker B). Krampor 12x12, granssnitt 16x16.

Ikonerna ar ritade pixel for pixel som teckenrutnat (se LEG i common.py). Konturen laggs pa
automatiskt runt fyllnaden, utom runt tecknen 'o', 'O', '~' och '^'.
"""
from common import *

# ---------------------------------------------------------------- krampor 12 x 12
C = {}
C['c_sniffles'] = [
    "............",
    "...ssssss...",
    "..ssssssss..",
    ".sssssssssS.",
    ".ssosssossS.",
    ".ssssrrsssS.",
    ".sssrrrrssS.",
    ".ssssrcsssS.",
    ".sssssbssSS.",
    "..sssscsSS..",
    "...SSSSSS...",
    "............",
]
C['c_scrape'] = [
    "............",
    "........aa..",
    ".......aaaa.",
    "......aSaaa.",
    ".....awwaa..",
    "....awwwa...",
    "...aawwa....",
    "..aaaSa.....",
    ".aaaaa..!.!.",
    "..aaa..!.!..",
    "......!.!...",
    "............",
]
C['c_sugar'] = [
    "............",
    "...y....y...",
    "..yyy..yyy..",
    "...y....y...",
    "............",
    ".p..rrrr..p.",
    ".pprrwwrrpp.",
    ".pprwrrrrpp.",
    ".pprrrrrRpp.",
    ".p..rRRR..p.",
    "............",
    "............",
]
C['c_yawn'] = [
    "............",
    "........BBB.",
    ".........B..",
    "........BBB.",
    "..ssssss....",
    ".ssssssss...",
    ".sKKssKKs...",
    ".sssRRsss...",
    ".ssRRRRsS...",
    ".ssRppRsS...",
    "..ssRRSS....",
    "............",
]
C['c_prank'] = [
    "............",
    "............",
    "..ee....ee..",
    ".ewoeeeeowe.",
    ".eeeeeeeeee.",
    ".eFeeeeeeFe.",
    ".eeFFFFFFee.",
    ".Eellllllee.",
    "..Elllllle..",
    ".eeE....eee.",
    "............",
    "............",
]
C['c_doodle'] = [
    "............",
    "........rr..",
    "........rrr.",
    ".......rwrr.",
    "......rwrr..",
    ".....rrrr...",
    "....Rrrr....",
    "....RRr.....",
    "....R.......",
    ".%..%%..%%..",
    "%.%%..%%..%.",
    "............",
]
C['c_late'] = [
    "............",
    "....rrrr....",
    "...rwwwwr...",
    "..rwwowwwr..",
    "..rwwowwwr..",
    "..rwwooowr..",
    "..rwwwwwwr..",
    "...rwwwwr...",
    "....rrrr....",
    "...o....o...",
    ".oo......oo.",
    "............",
]
C['c_giggle'] = [
    "............",
    "...ssssss...",
    "..ssssssss..",
    ".ssossssoss.",
    ".sosossosos.",
    ".ssssssssss.",
    ".ssRwwwwRsS.",
    ".ssRRppRRsS.",
    ".sssRRRRsSS.",
    "..sssssSSS..",
    "...SSSSSS...",
    "............",
]
C['c_testjitters'] = [
    "............",
    "...wwwwww...",
    "...wGGGGw...",
    "o..wwwwww..o",
    "o..wGGGww..o",
    "...wwwwww...",
    "...wGGGGw...",
    "o..wwwwww..o",
    "o..wGGwrw..o",
    "...wwwrrw...",
    "...wwwwww...",
    "............",
]
C['c_mathpanic'] = [          # ritas utan kontur: 2+2 = (virvel)
    "BBB.....BBB.",
    "..B..o....B.",
    "BBB.ooo.BBB.",
    "B....o..B...",
    "BBB.....BBB.",
    "............",
    ".....vvvvv..",
    "....v.....v.",
    "ooo.v.vvv.v.",
    "....v.v.v.v.",
    "ooo.v...v.v.",
    ".....vvvv...",
]
C['c_daydream'] = [
    "............",
    "...ppp.pp...",
    "..ppppppppp.",
    ".pppppypppp.",
    ".ppppyyyppp.",
    ".pPpppyppPp.",
    "..PPPPPPPPP.",
    "............",
    "............",
    "..pp........",
    "..pP........",
    "............",
]
C['c_screen'] = [
    "............",
    "...ssssss...",
    "..ssssssss..",
    ".ssssssssss.",
    ".sooossooos.",
    ".socossocos.",
    ".sooossooos.",
    ".sssssssssS.",
    ".ssssKKssSS.",
    "..sssssSSS..",
    "...SSSSSS...",
    "............",
]
C['c_feud'] = [
    "......yy....",
    ".....yy.....",
    "....yyyy....",
    ".....yy.....",
    ".....y......",
    "............",
    "..mm....MM..",
    ".mmmm..MMMM.",
    ".ssos..kokk.",
    ".ssss..kkkk.",
    "..ss....kk..",
    "............",
]
C['c_lonely'] = [
    "............",
    "............",
    "....ggg.....",
    "..ggggggg...",
    ".ggggggggg..",
    ".gggggggggG.",
    "..GGGGGGGG..",
    "............",
    ".....b......",
    "....bbb.....",
    ".....b......",
    "............",
]
C['c_homesick'] = [
    "............",
    ".....BB.....",
    "....BBBB....",
    "...BBBBBB...",
    "..BBBBBBBB..",
    ".BBBBBBBBBB.",
    "..wwwwwwww..",
    "..wwrrwrrw..",
    "..wwrrrrrw..",
    "..wwwrrrww..",
    "..wwwwrwww..",
    "............",
]
C['c_forget'] = [
    "............",
    "....rrrr....",
    ".......r....",
    ".....rr.....",
    "............",
    ".....r......",
    "............",
    ".wwwwBBwwww.",
    ".wGGwBBwGGw.",
    ".wwwwBBwwww.",
    ".BBBBBBBBBB.",
    "............",
]
NO_OUTLINE = {'c_mathpanic'}

# ---------------------------------------------------------------- granssnitt 16 x 16
U = {}
U['coin'] = [
    "................",
    ".....yyyyyy.....",
    "...yywwwwyyyy...",
    "..ywwyyyyyyyyy..",
    "..ywyyyAAyyyyY..",
    ".ywyyyyAAyyyyyY.",
    ".ywyAAAAAAAAyyY.",
    ".yyyyAAAAAAyyyY.",
    ".yyyyyAAAAyyyyY.",
    ".yyyyAAAAAAyyyY.",
    ".yyyyAAyyAAyyYY.",
    "..yyyyyyyyyyyY..",
    "..yyyyyyyyyyYY..",
    "...yyyyyyYYYY...",
    ".....YYYYYY.....",
    "................",
]
U['star'] = [
    "................",
    ".......yy.......",
    ".......yy.......",
    "......ywyy......",
    "......ywyy......",
    ".yyyyyywyyyyyyy.",
    "..ywwwyyyyyyyY..",
    "...yyyyyyyyyY...",
    "....yyyyyyyY....",
    "....yyyyyyYY....",
    "...yyyyyyyyYY...",
    "...yyyy..yYYY...",
    "..yyy......YYY..",
    "..yy........YY..",
    "................",
    "................",
]
U['heart'] = [
    "................",
    "................",
    "..rrrr....rrrr..",
    ".rrwwrr..rrrrrr.",
    ".rwwrrrrrrrrrrr.",
    ".rwrrrrrrrrrrrr.",
    ".rrrrrrrrrrrrrR.",
    ".rrrrrrrrrrrrRR.",
    "..rrrrrrrrrrRR..",
    "...rrrrrrrrRR...",
    "....rrrrrrRR....",
    ".....rrrrRR.....",
    "......rrRR......",
    ".......RR.......",
    "................",
    "................",
]
U['smile'] = [
    "................",
    ".....yyyyyy.....",
    "...yyyyyyyyyy...",
    "..yywyyyyyyyyy..",
    "..ywyyyyyyyyyy..",
    ".yyyyooyyooyyyy.",
    ".yyyyooyyooyyyY.",
    ".yyyyyyyyyyyyyY.",
    ".yyyyyyyyyyyyyY.",
    ".yyyoyyyyyyoyyY.",
    ".yyyyooooooyyYY.",
    "..yyyyyyyyyyyY..",
    "..yyyyyyyyyyYY..",
    "...yyyyyyYYYY...",
    ".....YYYYYY.....",
    "................",
]
U['frown'] = [
    "................",
    ".....cccccc.....",
    "...cccccccccc...",
    "..ccwccccccccc..",
    "..cwcccccccccc..",
    ".ccccooccooccccc"[:16],
    ".ccccooccoocccb.",
    ".cccccccccccccb.",
    ".cccccccccccccb.",
    ".ccccoooooocccb.",
    ".cccoccccccoccb.",
    "..cccccccccccb..",
    "..ccccccccccbb..",
    "...ccccccbbbb...",
    ".....bbbbbb.....",
    "................",
]
U['frown'][5] = ".ccccooccoocccc."
U['book'] = [
    "................",
    "................",
    "..NBBBBBBBBBB...",
    "..NBbBBBBBBBBw..",
    "..NBbBBBBBBBBW..",
    "..NBbByyyyyBBw..",
    "..NBbByyyyyBBW..",
    "..NBbBBBBBBBBw..",
    "..NBbBBBBBBBBW..",
    "..NBbBBBBBBBBw..",
    "..NBbBBBBBBBBW..",
    "..NBBBBBBBBBBw..",
    "..NNNNNNNNNNNW..",
    "...wWwWwWwWwww..",
    "................",
    "................",
]
U['flask'] = [
    "................",
    ".....wwwwww.....",
    "......cwcc......",
    "......cwcc......",
    "......cwcc......",
    ".....ccwccc.....",
    ".....cwcccc.....",
    "....ccwccccc....",
    "....eeeeeeee....",
    "...eelleeeeee...",
    "...eleeeeweeE...",
    "..eeeeeeeeeeEE..",
    "..eeeweeeeeEEE..",
    "..eeeeeeeeEEEE..",
    "................",
    "................",
]
U['teacher'] = [
    "................",
    "......mmmm......",
    "......mmmm......",
    "....mmmmmmmm....",
    "...mmmmmmmmmm...",
    "...mmssssssmm...",
    "...mNNNssNNNm...",
    "...scocNNcocs...",
    "...ssssssssss...",
    "...spssRRssps...",
    "....ssssssss....",
    "...eeewwwweee...",
    "..eeeewwwweeee..",
    ".eeeeeewweeeeee.",
    ".eeeeeewweeeeee.",
    "................",
]
U['student'] = [
    "................",
    "................",
    ".....rrrrrr.....",
    "....rrrrrrrr....",
    "...rrrrwwrrrr...",
    "...rrrrrrrrrr...",
    "..RRRRRRRRRRRR..",
    "...mssssssssm...",
    "...ssossssoss...",
    "...ssossssoss...",
    "...spssKKssps...",
    "....ssssssss....",
    "...ybbbbbbbby...",
    "..bybbbbbbbbyb..",
    "..bybbbbbbbbyb..",
    "................",
]
U['hammer'] = [
    "................",
    "...ggggggggg....",
    "..GgwwgggggGgg..",
    "..GgggggggggGgg.",
    "..GgggggggGG.Gg.",
    "...GGGaAGG....g.",
    "......aA........",
    "......aA........",
    "......aA........",
    "......aA........",
    "......aA........",
    "......aA........",
    "......aA........",
    "......AA........",
    "................",
    "................",
]
U['bulldoze'] = [
    "................",
    "................",
    "....yyyyyy......",
    "....ycccwy......",
    "....yccccy......",
    "....yccccy...G..",
    "..yyyyyyyyy..gG.",
    "..ywyyyyyyyyygG.",
    "..yYYYYYYYYy.gG.",
    "..yyyyyyyyyy.gG.",
    ".ddddddddddd.gG.",
    ".dGdGdGdGdGdgGG.",
    ".ddddddddddd....",
    "................",
    "................",
    "................",
]
U['gear'] = [
    "................",
    "......GggG......",
    "..Gg..GggG..gG..",
    "..gggGggggGggg..",
    "...gggggggggg...",
    "...gggGGGGggg...",
    ".GGggG....GggGG.",
    ".gggG......Gggg.",
    ".gggG......Gggg.",
    ".GGggG....GggGG.",
    "...gggGGGGggg...",
    "...gggggggggG...",
    "..gggGggggGgGG..",
    "..Gg..GggG..GG..",
    "......GGGG......",
    "................",
]
U['pause'] = [
    "................",
    "................",
    "...wwww..wwww...",
    "...wwww..wwww...",
    "...wwww..wwww...",
    "...wwww..wwww...",
    "...wwww..wwww...",
    "...wwww..wwww...",
    "...wwww..wwww...",
    "...wwww..wwww...",
    "...wwww..wwww...",
    "...wwww..wwww...",
    "...WWWW..WWWW...",
    "...WWWW..WWWW...",
    "................",
    "................",
]
U['play'] = [
    "................",
    "................",
    "...ww...........",
    "...wwww.........",
    "...wwwwww.......",
    "...wwwwwwww.....",
    "...wwwwwwwwww...",
    "...wwwwwwwwwww..",
    "...wwwwwwwwwWW..",
    "...wwwwwwwWWW...",
    "...wwwwwWWW.....",
    "...wwwWWW.......",
    "...wWWW.........",
    "...WW...........",
    "................",
    "................",
]
U['fast'] = [
    "................",
    "................",
    "................",
    ".ww.....ww......",
    ".wwww...wwww....",
    ".wwwwww.wwwwww..",
    ".wwwwwwwwwwwwww.",
    ".wwwwwwwwwwwwWW.",
    ".wwwwWW.wwwwWW..",
    ".wwWW...wwWW....",
    ".WW.....WW......",
    "................",
    "................",
    "................",
    "................",
    "................",
]
U['calendar'] = [
    "................",
    "....G......G....",
    "..rrGrrrrrrGrr..",
    "..rrrrrrrrrrrr..",
    "..RRRRRRRRRRRR..",
    "..wwwwwwwwwwww..",
    "..wggwwggwwggw..",
    "..wggwwggwwggw..",
    "..wwwwwwwwwwww..",
    "..wggwwrrwwggw..",
    "..wggwwrrwwggw..",
    "..wwwwwwwwwwww..",
    "..WWWWWWWWWWWW..",
    "................",
    "................",
    "................",
]
U['trophy'] = [
    "................",
    "...yyyyyyyyyy...",
    ".yyywyyyyyyyYyy.",
    ".y.ywyyyyyyyY.y.",
    ".y.ywyyyyyyyY.y.",
    "..yywyyyyyyyYy..",
    "....yyyyyyYY....",
    ".....yyyyYY.....",
    "......yyYY......",
    ".......yY.......",
    ".......yY.......",
    ".....yyyyYY.....",
    "....AAAAAAAA....",
    "....hhhhhhhh....",
    "................",
    "................",
]
U['lock'] = [
    "................",
    ".....GGGGGG.....",
    "....Gg....GG....",
    "....Gg....GG....",
    "....Gg....GG....",
    "....Gg....GG....",
    "..yyyyyyyyyyyy..",
    "..ywyyyyyyyyyY..",
    "..yyyyyooyyyyY..",
    "..yyyyyooyyyyY..",
    "..yyyyyooyyyyY..",
    "..yyyyyooyyyyY..",
    "..yyyyyyyyyyYY..",
    "..YYYYYYYYYYYY..",
    "................",
    "................",
]
U['gift'] = [
    "................",
    "....rr....rr....",
    "...rrrr..rrrr...",
    "...rRrrrrrrRr...",
    "....rrrRRrrr....",
    ".bbbbbbrrbbbbbb.",
    ".bcbbbbrrbbbbbB.",
    ".BBBBBBRRBBBBBB.",
    "..bbbbbrrbbbbb..",
    "..bcbbbrrbbbbB..",
    "..bbbbbrrbbbbB..",
    "..bbbbbrrbbbbB..",
    "..bbbbbrrbbbbB..",
    "..BBBBBRRBBBBB..",
    "................",
    "................",
]
U['bag'] = [
    "................",
    ".....hhhhhh.....",
    "....hh....hh....",
    "....h......h....",
    "..nnhnnnnnnhnn..",
    "..nnnnnnnnnnnn..",
    "..nnnnnyynnnnn..",
    "..nnnnnyynnnnn..",
    "..nnyyyyyyyynn..",
    "..nnnyyyyyynnn..",
    "..nnnnyyyynnnn..",
    "..nnnyynnyynnn..",
    "..nnnnnnnnnnnR..",
    "..RRRRRRRRRRRR..",
    "................",
    "................",
]
U['friends'] = [
    "................",
    "................",
    "................",
    "..mmmm....YYYY..",
    ".mmmmmm..YYYYYY.",
    ".mssssm..YkkkkY.",
    ".sossos..kokkok.",
    ".ssssss..kkkkkk.",
    "..ssss....kkkk..",
    ".rrrrrr..bbbbbb.",
    ".rrrrrr..bbbbbb.",
    ".rrrrrR..bbbbbB.",
    "................",
    "................",
    "................",
    "................",
]
U['games'] = [
    "................",
    "................",
    "................",
    "...vvvvvvvvvv...",
    "..vPPvvvvvvvvv..",
    ".vvvovvvvvvyvvv.",
    ".vvooovvvvbvrvv.",
    ".vvvovvvvvvevvv.",
    ".vvvvvNNNNvvvvv.",
    ".vvvv......vvvv.",
    "..vv........vv..",
    "................",
    "................",
    "................",
    "................",
    "................",
]
U['sound_on'] = [
    "................",
    "................",
    "................",
    "......ww........",
    ".....www....w...",
    "....wwww.....w..",
    ".wwwwwww..w..w..",
    ".wwwwwww..w..w..",
    ".wwwwwwW..w..w..",
    ".WWWwwwW..w..w..",
    "....wwWW.....w..",
    ".....wWW....w...",
    "......WW........",
    "................",
    "................",
    "................",
]
U['sound_off'] = [
    "................",
    "................",
    "................",
    "......ww........",
    ".....www........",
    "....wwww..r...r.",
    ".wwwwwww...r.r..",
    ".wwwwwww....r...",
    ".wwwwwwW...r.r..",
    ".WWWwwwW..r...r.",
    "....wwWW........",
    ".....wWW........",
    "......WW........",
    "................",
    "................",
    "................",
]
U['music'] = [
    "................",
    "................",
    "......wwwwwwww..",
    "......wwwwwwww..",
    "......ww....ww..",
    "......ww....ww..",
    "......ww....ww..",
    "......ww....ww..",
    "......ww....ww..",
    "....wwww..wwww..",
    "...wwwww.wwwww..",
    "...wwwWW.wwwWW..",
    "....WWW...WWW...",
    "................",
    "................",
    "................",
]
U['bell'] = [
    "................",
    "......hAAh......",
    ".......AA.......",
    ".......AA.......",
    ".....yyyyyy.....",
    "....ywyyyyyY....",
    "....ywyyyyyY....",
    "...ywyyyyyyyY...",
    "...ywyyyyyyyY...",
    "..yywyyyyyyyyY..",
    ".yyyyyyyyyyyyYY.",
    ".YYYYYYYYYYYYYY.",
    ".......GG.......",
    "................",
    "................",
    "................",
]
U['arrow_up'] = [
    "................",
    ".......ee.......",
    "......leee......",
    ".....leeeee.....",
    "....leeeeeee....",
    "...leeeeeeeeE...",
    "..leeeeeeeeeeE..",
    ".....leeeeE.....",
    ".....leeeeE.....",
    ".....leeeeE.....",
    ".....leeeeE.....",
    ".....leeeeE.....",
    ".....leeeeE.....",
    ".....EEEEEE.....",
    "................",
    "................",
]
U['close'] = [
    "................",
    "................",
    "..rr........rr..",
    "..rrr......rrr..",
    "...rrr....rrr...",
    "....rrr..rrr....",
    ".....rrrrrr.....",
    "......rrrr......",
    "......rrrr......",
    ".....rrrrRR.....",
    "....rrr..rRR....",
    "...rrr....rRR...",
    "..rrr......RRR..",
    "..rr........RR..",
    "................",
    "................",
]
U['check'] = [
    "................",
    "................",
    "................",
    ".............ee.",
    "............eee.",
    "...........eee..",
    "..........eee...",
    ".........eee....",
    "..ee....eee.....",
    "..eee..eeE......",
    "...eeeeeE.......",
    "....eeeE........",
    ".....EE.........",
    "................",
    "................",
    "................",
]
U['fire'] = [
    "................",
    ".......r........",
    ".......rr.......",
    "......rnn.......",
    "......nnnn..r...",
    ".....rnnnn.rn...",
    "....rnnnnnnnn...",
    "...rnnynnnnnnr..",
    "...nnyynnnnnnn..",
    "..rnnyyynnynnn..",
    "..nnyyyyyyynnn..",
    "..nnyyywwyyynn..",
    "...nyywwwwyyn...",
    "....nyywwyyn....",
    "......nnnn......",
    "................",
]
U['apple'] = [
    "................",
    "........h.......",
    ".......h.ee.....",
    ".......heel.....",
    "...rrrrhhrrrr...",
    "..rrwrrrrrrrrr..",
    "..rwwrrrrrrrrr..",
    "..rwrrrrrrrrrR..",
    "..rrrrrrrrrrrR..",
    "..rrrrrrrrrrRR..",
    "..rrrrrrrrrrRR..",
    "...rrrrrrrrRR...",
    "...rrrrrrrRRR...",
    "....rrrRRRRR....",
    "................",
    "................",
]
U['room_class'] = [
    "................",
    "................",
    ".AAAAAAAAAAAAAA.",
    ".AxxxxxxxxxxxxA.",
    ".AxwwxxxxwxwxxA.",
    ".AxwxwxxxwwwxxA.",
    ".AxwwwxxxxwxxxA.",
    ".AxwxwxxxxxxxxA.",
    ".AxxxxxwwwwwxxA.",
    ".AxxxxxxxxxxxxA.",
    ".AAAAAAAAAAAAAA.",
    "..hhhhhhhhhwwh..",
    "................",
    "................",
    "................",
    "................",
]
U['room_nurse'] = [
    "................",
    "...tttttttttt...",
    "..tttttttttttt..",
    ".ttttttwwtttttt.",
    ".ttttttwwtttttt.",
    ".ttttttwwtttttt.",
    ".tttwwwwwwwwttt.",
    ".tttwwwwwwwwttT.",
    ".ttttttwwtttttT.",
    ".ttttttwwtttttT.",
    ".ttttttwwttttTT.",
    "..ttttttttttTT..",
    "...TTTTTTTTTT...",
    "................",
    "................",
    "................",
]
U['room_principal'] = [
    "................",
    ".NNNwwwwwwwwNNN.",
    ".NNNNwwrrwwNNNN.",
    ".NNNNNwrrwNNNNN.",
    ".NNBNNNrrNNNBNN.",
    ".NNBNNrrrrNNBNN.",
    ".NNNBNrrrrNBNNN.",
    ".NNNBNrrrrNBNNN.",
    ".NNNNBrrrrBNNNN.",
    ".NNNNBNrrNBNNNN.",
    ".NNNNNBNNBNNNNN.",
    ".NNNNNNBBNNNNNN.",
    ".NNNNNNyyNNNNNN.",
    ".NNNNNNNNNNNNNN.",
    "................",
    "................",
]
U['room_psych'] = [
    "................",
    "................",
    "....pppp.ppp....",
    "...ppwppPppppp..",
    "..ppPppPppPppp..",
    "..pppPpPpPpppp..",
    "..pPppppPpppPp..",
    "..ppPPppPppPpp..",
    "..pppppPPppppP..",
    "...ppPppPpPpP...",
    "....ppp.pPPP....",
    ".......PP.......",
    "................",
    "................",
    "................",
    "................",
]
U['room_counsel'] = [
    "................",
    "..wwwwwwwwwwww..",
    ".wwwwwwwwwwwwww.",
    ".wwwrrwwwrrwwww.",
    ".wwrrrrwrrrrwww.",
    ".wwrrrrrrrrrwww.",
    ".wwwrrrrrrrwwww.",
    ".wwwwrrrrrwwwww.",
    ".wwwwwrrrwwwwww.",
    ".wwwwwwrwwwwwwW.",
    "..wwwwwwwwwwWW..",
    "....wwW.........",
    "...wwW..........",
    "..wW............",
    "................",
    "................",
]
U['room_lab'] = [
    "................",
    "..www..www..www.",
    "..cwc..cwc..cwc.",
    "..cwc..cwc..cwc.",
    "..cwc..crc..cwc.",
    "..cec..crc..cwc.",
    "..cec..crc..cbc.",
    "..cec..crc..cbc.",
    ".AAAAAAAAAAAAAA.",
    "..cec..crc..cbc.",
    "..cec..crc..cbc.",
    ".A.e....r....bA.",
    ".A............A.",
    ".hhhhhhhhhhhhhh.",
    "................",
    "................",
]
U['room_staff'] = [
    "................",
    ".....~...~......",
    "......~...~.....",
    ".....~...~......",
    "................",
    "..wwwwwwwwww....",
    "..wHHHHHHHHwww..",
    "..wwwwwwwwww.ww.",
    "..rrrrrrrrrr..w.",
    "..rrrrrrrrrr.ww.",
    "...wwwwwwwwwww..",
    "...wwwwwwwwW....",
    "....wwwwwwW.....",
    "..WWWWWWWWWWWW..",
    "................",
    "................",
]
U['room_toilet'] = [
    "................",
    "....wwwwwwww....",
    "....wwwwwwgw....",
    "....wwwwwwww....",
    "....WWWWWWWW....",
    "...wwwwwwwwww...",
    "..wwccccccccww..",
    "..wwcbbbbbbcww..",
    "..wwwccccccwww..",
    "...wwwwwwwwww...",
    "....WwwwwwwW....",
    ".....WwwwwW.....",
    "....WWWWWWWW....",
    "................",
    "................",
    "................",
]
U['room_cafe'] = [
    "................",
    "..g.g.g....ww...",
    "..g.g.g...gww...",
    "..g.g.g...gww...",
    "..g.g.g...gww...",
    "..g.g.g...gww...",
    "..ggggg...gww...",
    "...gGg....gww...",
    "....g.....gGG...",
    "....g......hh...",
    "....g......hh...",
    "....g......hh...",
    "....g......hh...",
    "....G......HH...",
    "................",
    "................",
]
U['room_library'] = [
    "................",
    "................",
    ".....bbbb.......",
    "..rrrbbbb..eee..",
    "..rrrbbbbyyeee..",
    "..rwrbwwbyyewe..",
    "..rwrbwwbyyewe..",
    "..rrRbbbByYeeE..",
    "..rrRbbbByYeeE..",
    "..rrRbbbByYeeE..",
    "..rrRbbbByYeeE..",
    "..rrRbyybyYeeE..",
    "..rrRbbbByYeeE..",
    ".AAAAAAAAAAAAAA.",
    "................",
    "................",
]
U['room_reception'] = [
    "................",
    "................",
    "................",
    ".......rr.......",
    ".......GG.......",
    ".....gggggg.....",
    "....gwwggggg....",
    "...gwwggggggG...",
    "..ggwggggggGGG..",
    "..gggggggggggG..",
    ".ggggggggggggGG.",
    ".hhhhhhhhhhhhhh.",
    ".HHHHHHHHHHHHHH.",
    "................",
    "................",
    "................",
]

# ---------------------------------------------------------------- betygsbrickor
LETTERS = {
    'A': [".####.", "##..##", "##..##", "######", "##..##", "##..##", "##..##"],
    'B': ["#####.", "##..##", "##..##", "#####.", "##..##", "##..##", "#####."],
    'C': [".#####", "##....", "##....", "##....", "##....", "##....", ".#####"],
    'D': ["#####.", "##..##", "##..##", "##..##", "##..##", "##..##", "#####."],
    'E': ["######", "##....", "##....", "#####.", "##....", "##....", "######"],
    'F': ["######", "##....", "##....", "#####.", "##....", "##....", "##...."],
}
GRADE_COL = {    # (bas, ljus, mork)
    'A': (h('f2b33d'), h('ffd95c'), h('b87a45')),
    'B': (h('6cc05a'), h('b8e07a'), h('3e8f4a')),
    'C': (h('5fa8e0'), h('a6d8f0'), h('3b6fc2')),
    'D': (h('8d5ba8'), h('c77ab8'), h('5e3d78')),
    'E': (h('ee7b3a'), h('f2b33d'), h('a8323a')),
    'F': (h('d9493d'), h('f29bb5'), h('7a2430')),
}


def grade(letter):
    base, light, dark = GRADE_COL[letter]
    c = Canvas(16, 16)
    c.rect(2, 1, 13, 14, base)
    c.rect(1, 2, 14, 13, base)
    c.hline(1, 2, 13, light)
    c.px(1, 2, light); c.px(2, 2, light)
    c.vline(1, 2, 12, light)
    c.hline(14, 2, 13, dark)
    c.vline(14, 2, 13, dark)
    c.hline(13, 2, 13, dark)
    g = LETTERS[letter]
    for j, row in enumerate(g):
        for i, ch in enumerate(row):
            if ch == '#':
                c.px(6 + i, 5 + j, dark)
    for j, row in enumerate(g):
        for i, ch in enumerate(row):
            if ch == '#':
                c.px(5 + i, 4 + j, h('fbf7ef'))
    c.outline(OUT)
    return c


def all_icons():
    out = {}
    for name, rows in C.items():
        out[name] = from_grid(rows, 12, 12, outline=name not in NO_OUTLINE)
    for name, rows in U.items():
        out[name] = from_grid(rows, 16, 16, outline=True)
    tr = str.maketrans({'y': 'W', 'Y': 'g', 'w': 'w'})
    out['star_empty'] = from_grid([r.translate(tr) for r in U['star']], 16, 16, outline=True)
    for L in 'ABCDEF':
        out['grade_' + L] = grade(L)
    return out


ORDER_UI = ['coin', 'star', 'star_empty', 'heart', 'smile', 'frown', 'book', 'flask', 'teacher', 'student', 'hammer',
            'bulldoze', 'gear', 'pause', 'play', 'fast', 'calendar', 'trophy', 'lock', 'gift', 'bag', 'friends',
            'games', 'sound_on', 'sound_off', 'music', 'bell', 'arrow_up', 'close', 'check', 'fire', 'apple',
            'grade_A', 'grade_B', 'grade_C', 'grade_D', 'grade_E', 'grade_F',
            'room_class', 'room_nurse', 'room_principal', 'room_psych', 'room_counsel', 'room_lab', 'room_staff',
            'room_toilet', 'room_cafe', 'room_library', 'room_reception']


def build():
    out = {}
    for name, cv in all_icons().items():
        save(cv, 'icons/%s.png' % name)
        out[name] = 'icons/%s.png' % name
    return out


def preview():
    os.makedirs(PREV, exist_ok=True)
    ic = all_icons()
    f = font(10)
    cnames = list(C)
    K = 8
    cellw = 16 * K + 14
    cols = 9
    rows_c = (len(cnames) + cols - 1) // cols
    rows_u = (len(ORDER_UI) + cols - 1) // cols
    H = rows_c * (12 * K + 22) + rows_u * (16 * K + 22) + 150
    im = Image.new('RGBA', (cols * cellw + 14, H), h('e6e0d4'))
    d = ImageDraw.Draw(im)
    y = 8
    for i, nme in enumerate(cnames):
        x = 10 + (i % cols) * cellw
        yy = y + (i // cols) * (12 * K + 22)
        d.rectangle([x, yy, x + 12 * K - 1, yy + 12 * K - 1], fill=h('fbf7ef'))
        im.alpha_composite(up(ic[nme], K), (x, yy))
        d.text((x, yy + 12 * K + 2), nme, fill=(40, 30, 45, 255), font=f)
    y += rows_c * (12 * K + 22) + 6
    bgs = [h('e6e0d4'), h('3b6fc2'), h('2f4a3a'), h('ffd95c')]
    for i, nme in enumerate(ORDER_UI):
        x = 10 + (i % cols) * cellw
        yy = y + (i // cols) * (16 * K + 22)
        d.rectangle([x, yy, x + 16 * K - 1, yy + 16 * K - 1], fill=bgs[(i // cols) % 2 * 2 if False else 0])
        im.alpha_composite(up(ic[nme], K), (x, yy))
        d.text((x, yy + 16 * K + 2), nme, fill=(40, 30, 45, 255), font=f)
    y += rows_u * (16 * K + 22) + 6
    # verklig storlek x1, x2, x3 pa olika bakgrunder
    x = 10
    for bg in bgs:
        d.rectangle([x - 4, y, x + 330, y + 120], fill=bg)
        xx = x
        for nme in cnames:
            im.alpha_composite(ic[nme].image(), (xx, y + 4))
            im.alpha_composite(up(ic[nme], 2), (xx * 1, y + 20)) if False else None
            xx += 14
        xx = x
        for nme in ORDER_UI[:19]:
            im.alpha_composite(ic[nme].image(), (xx, y + 20))
            xx += 17
        xx = x
        for nme in ORDER_UI[19:38]:
            im.alpha_composite(ic[nme].image(), (xx, y + 38))
            xx += 17
        xx = x
        for nme in ORDER_UI[38:]:
            im.alpha_composite(up(ic[nme], 2), (xx, y + 58))
            xx += 34
        xx = x
        for nme in cnames[:12]:
            im.alpha_composite(up(ic[nme], 2), (xx, y + 94))
            xx += 27
        x += 345
    im.save(os.path.join(PREV, 'b-icons.png'))


if __name__ == '__main__':
    build()
    preview()
    print('ikoner klara:', len(all_icons()))
