# Tornsidan med före och efter: python tools/omritsida.py (scenerna från tools/omritning.mjs, gammal grafik ur git GAMMAL)
from PIL import Image
import os,html,subprocess,io,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';O=R+'tools/out/omritning/';GAMMAL='86e7bdc'
UT='D:/GamesProjects/kontrolltorn/app/rapporter/school-tycoon-omritning/';os.makedirs(UT+'b',exist_ok=True)
def gammal(p):
    r=subprocess.run(['git','show',f'{GAMMAL}:{p}'],cwd=R,capture_output=True)
    return Image.open(io.BytesIO(r.stdout)).convert('RGBA') if r.returncode==0 else None
def ny(p): return Image.open(R+p).convert('RGBA')
def ark(filer,z=3,bredd=900,bg=(233,225,208)):
    ut=[]
    for las in (gammal,ny):
        o=Image.new('RGB',(bredd,3000),bg);x=y=12;rad=0
        for f in filer:
            i=las(f)
            if i is None: continue
            i=i.resize((i.width*z,i.height*z),Image.NEAREST)
            if x+i.width>bredd-12:x=12;y+=rad+12;rad=0
            o.paste(i,(x,y),i);x+=i.width+12;rad=max(rad,i.height)
        ut.append(o.crop((0,0,bredd,y+rad+12)))
    return ut
def A(m,*a,**k): return ark([f[len(R):].replace('\\','/') for f in sorted(glob.glob(R+m))],*a,**k)
def E(p,b=600):
    ut=[]
    for las in (gammal,ny):
        i=las(p).convert('RGB');ut.append(i.resize((b,round(i.height*b/i.width)),Image.LANCZOS))
    return ut
S=lambda n:[Image.open(O+f'{n}-{v}.png').convert('RGB').resize((1266,585),Image.LANCZOS) for v in ('fore','efter')]
def G(n):
    fs=[f'app/gc/{x}.png' for x in n];ut=[]
    for las in (gammal,ny):
        o=Image.new('RGB',(900,600),(233,225,208))
        for k,f in enumerate(fs):i=las(f).resize((280,280),Image.LANCZOS);o.paste(i,(15+k%3*295,12+k//3*295),i)
        ut.append(o)
    return ut
D=[('skolan','Skolan','Nya golv, väggar, möbler och skuggor. Ljuset kommer från samma håll överallt.',[('Högstadiet',S('skolan')),('Klassrummet',S('klassrum')),('Skolsköterskan, kuratorn och rektorn',S('elevhalsan')),('Labbet',S('labbet')),('Psykologen och personalrummet',S('personalrum')),('Bygga ett rum',S('byggruta'))]),
('varldar','Gymnasiet, universitetet och öarna','Alla nio skolor har fått nya rum.',[('Gymnasiet',S('gymnasiet')),('Universitetet',S('universitetet')),('Färgklicks konstskola',S('fargklick')),('Rymdakademin',S('observatoriet')),('Idrottsön',S('idrott'))]),
('ute','Gården, gatan och vintern','Gräs, stengångar, cyklar, snö och julgran.',[('Skolgården',S('skolgarden')),('Gatan',S('gatan')),('Julen',S('jul')),('Vintersportveckan',S('vintersport'))]),
('avslutning','Avslutning och betyg','Scenen är omritad med riktiga träd, flagga och publik.',[('Terminsavslutningen',S('ceremoni')),('Betygen',S('betyg'))]),
('menyer','Start, karta och menyer','Papper, svarta tavlor och pennor i stället för platta rutor. Knappikonerna ligger inte längre över texten.',[('Startsidan',S('start')),('Kartan',S('karta')),('Kartan med öarna',S('karta-on')),('Bygg',S('bygg')),('Personal',S('anstall')),('Elever',S('elever')),('Inred',S('inred')),('Forska',S('forska')),('Mål',S('mal')),('Butiken',S('butik')),('Dagens gåva',S('gava'))]),
('delar','Figurer och saker','Alla elever, all personal, alla möbler och alla ikoner är ritade på nytt.',[('Elever och personal',A('assets/chars/*.png',2)),('Möbler och saker',A('assets/objects/*.png',2)),('Skolgården och gatan',ark([f[len(R):].replace('\\','/') for f in sorted(glob.glob(R+'assets/yard/*.png'))+sorted(glob.glob(R+'assets/street/*.png'))],2,bg=(120,180,84))),('Ikoner',A('assets/icons/*.png',3))]),
('ikon','Appikonen, medaljerna och händelsebilden','Appikonen byts på hemskärmen med version 1.3. Medaljerna i Game Center byts när 1.3 är godkänd.',[('Appikonen',E('assets/ui/appicon.png')),('Medaljerna',G(['betyg_g','elever_g','husdjur_g','idrott_guld','stjarnor_g','toppskola_g'])),('Händelsebilden',E('assets/event/kort.png',900))])]
n=0;H=''
for id,t,om,L in D:
    H+=f'<section id="{id}"><h2>{t}</h2><p class="om">{om}</p><div class="gal">'
    for namn,par in L:
        n+=1;H+=f'<div class="ruta"><h3>{html.escape(namn)}</h3><div class="par bred">'
        for v,i in zip(('fore','efter'),par):
            fil=f'b/{id}-{n}-{v}.jpg';i.save(UT+fil,quality=88,subsampling=0);l='Före' if v=='fore' else 'Efter'
            H+=f'<figure><img loading="lazy" width="{i.width}" height="{i.height}" src="{fil}" alt="{html.escape(namn)}, {l.lower()}"><figcaption class="{v}">{l}</figcaption></figure>'
        H+='</div></div>'
    H+='</div></section>'
css=open('D:/GamesProjects/kontrolltorn/app/rapporter/museum-tycoon-dino-bones-omritning/index.html',encoding='utf8').read().split('<style>')[1].split('</style>')[0]
for a,b in [('#1c2240','#1d3b30'),('#2a3568','#2b5646'),('#e8a83a','#f2b43c'),('#263060','#264c3e'),('#3a4680','#3f7a62'),('#d3d8ee','#e2f3e4'),('#bcc4e4','#bddcc6'),('#ffc860','#ffd866')]:css=css.replace(a,b)
css+='.gal{grid-template-columns:1fr!important}.ruta{min-width:0}figure{min-width:0}img{max-width:100%;height:auto}@media(max-width:760px){.par,.par.bred{display:block!important}.par figure{margin-bottom:10px}}'
nav=' '.join(f'<a href="#{d[0]}">{d[1]}</a>' for d in D)
open(UT+'index.html','w',encoding='utf8').write(f'<!doctype html><html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>School Tycoon – omritningen</title><style>{css}</style></head><body><header><h1>School Tycoon, omritat</h1><p>All grafik är ritad på nytt. Här ser du före och efter, vy för vy.</p><nav>{nav}</nav></header><main>{H}</main></body></html>')
print(n,'vyer')
