"""The fifteen court cards and the eight pack cards, as HTML for a browser to draw.
python art/brand/cards.py GUARDS CITIES PLANET.png OUTDIR"""
import sys,pathlib,re
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from kit import C,ROOT,text,seal,sea,mix
guards,cities,planet,out=(pathlib.Path(p).resolve() for p in sys.argv[1:5])
LAND=(ROOT/'source/land.txt').read_text(encoding='utf8')
HUE=['#'+h for h in re.findall(r'0x([0-9a-f]{6})',LAND[LAND.index('fn crownink'):][:900])][:15]
BOOK=(ROOT/'docs/Courts.md').read_text(encoding='utf8')
COURTS=re.findall(r'^## (\w+)\n\n!\[[^\n]*\n\n\*\*(.+?)\*\* · (\w+) · (\w+) at (.+?) ·',BOOK,re.M)
assert len(COURTS)==15 and len(HUE)==15
def wrap(body,w,h): return f'<!doctype html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{body}</svg>'
def frame(w,h,c): 
    return f'<rect x="7" y="7" width="{w-14}" height="{h-14}" rx="6" fill="none" stroke="{c}" stroke-width="1.6" opacity=".85"/>'
def fit(s,size,x,y,room,**k):
    d,w=text(s,size,x,y,**k)
    return text(s,size*min(1,room/w),x,y,**{**k,'track':k.get('track',0)*min(1,room/w)})[0]
def court(i):
    n,title,rank,ruler,seat=COURTS[i]; w,h=340,452; c=HUE[i]; k=f'k{i}'
    s=f'<defs><clipPath id="{k}"><rect width="{w}" height="{h}" rx="10"/></clipPath><radialGradient id="g{k}" cx=".5" cy=".4" r=".75"><stop offset="0" stop-color="{mix(c,"#fff3d6",.30)}"/><stop offset=".6" stop-color="{mix(c,"#102329",.25)}"/><stop offset="1" stop-color="{mix(c,"#0a171e",.68)}"/></radialGradient><linearGradient id="f{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a171e" stop-opacity="0"/><stop offset=".45" stop-color="#0a171e" stop-opacity=".94"/><stop offset="1" stop-color="#0a171e"/></linearGradient></defs>'
    s+=f'<g clip-path="url(#{k})"><rect width="{w}" height="{h}" fill="url(#g{k})"/>'
    for q in(104,118,136): s+=f'<circle cx="170" cy="170" r="{q}" fill="none" stroke="{C["light"]}" opacity="{.5 if q==104 else .22}"/>'
    s+=f'<image href="{(cities/f"C{i:02d}.png").as_uri()}" x="96" y="-2" width="262" height="262" opacity=".92"/>'
    s+=f'<image href="{(guards/f"P{i:02d}.png").as_uri()}" x="-46" y="0" width="356" height="356"/>'
    s+=f'<rect y="262" width="{w}" height="190" fill="url(#f{k})"/>'
    s+=f'<path d="{text(n,58,170,374,track=3,anchor="middle")[0]}" fill="{C["bone"]}"/>'
    s+=f'<path d="{fit(title,21,170,404,300,track=.4,anchor="middle",weight=500)}" fill="{C["light"]}"/>'
    s+=f'<path d="{fit(f"{rank}  ·  {seat}",17,170,430,300,track=.3,anchor="middle",weight=500)}" fill="{C["haze"]}"/></g>'
    return wrap(s+frame(w,h,C['warm']),w,h)
A=ROOT/'art'; D=ROOT/'docs/plates'
PACKS=[('House Books','A tradition, a rite and three roads each','M',None),
 ('The Mountains Are Counting','Five dragons, six mountains','D',A/'dragons/jiao.png'),
 ('The Ninth Mouth','A whale with a city on its back','N',A/'ninth/ninth.png'),
 ('The Empire Below','The night post and its routes','U',D/'BelowStation.png'),
 ('The Common Table','Households, back rooms, fifteen items','U · P',D/'CommonTable.png'),
 ('Courts of Smoke','Fifteen courts, 684 to 883','Enter',planet),
 ('The Water Sits Down','The throne was empty, so he asked','F',A/'fall/fall4.png'),
 ('The Ash Interregnum','Nobody is emperor, and the debt is due','X',D.parent/'ash/The-Last-Census.png')]
def pack(i):
    n,line,key,art=PACKS[i]; w,h=560,400; k=f'p{i}'
    s=f'<defs><clipPath id="{k}"><rect width="{w}" height="{h}" rx="12"/></clipPath><linearGradient id="v{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a171e" stop-opacity="0"/><stop offset=".5" stop-color="#0a171e" stop-opacity=".93"/><stop offset="1" stop-color="#0a171e"/></linearGradient><radialGradient id="r{k}" cx=".5" cy=".35" r=".8"><stop offset="0" stop-color="#d2583a"/><stop offset="1" stop-color="#4a1713"/></radialGradient></defs><g clip-path="url(#{k})"><rect width="{w}" height="{h}" fill="#0d2a34"/>'
    if i==0:
        s+=f'<rect width="{w}" height="{h}" fill="url(#r{k})"/>'
        for q in(150,164,190,225): s+=f'<circle cx="280" cy="160" r="{q}" fill="none" stroke="{C["light"]}" opacity="{.6 if q==150 else .25}"/>'
        for j,x,z in((8,-52,250),(13,352,250),(3,34,290),(7,236,290),(0,105,350)): s+=f'<image href="{(guards/f"P{j:02d}.png").as_uri()}" x="{x}" y="{318-z}" width="{z}" height="{z}"/>'
    elif i==5: s+=f'<rect width="{w}" height="{h}" fill="#0b2029"/><circle cx="280" cy="206" r="178" fill="#c9452f"/><circle cx="280" cy="206" r="190" fill="none" stroke="{C["warm"]}"/><image href="{art.as_uri()}" x="36" y="-26" width="488" height="488"/>'
    else: s+=f'<image href="{art.as_uri()}" x="0" y="{-24 if 3<=i<5 else 0}" width="{w}" height="{374 if 3<=i<5 else 335}" preserveAspectRatio="xMidYMid slice"/>'
    b=40 if len(key)<2 else 78 if len(key)<5 else 94
    s+=f'<rect y="230" width="{w}" height="170" fill="url(#v{k})"/><path d="{fit(n,39,30,347,w-76-b,track=.6)}" fill="{C["bone"]}"/><path d="{fit(line,20,31,375,w-76-b,track=.2,weight=500)}" fill="{C["light"]}"/>'
    s+=f'<rect x="{w-28-b}" y="332" width="{b}" height="40" rx="7" fill="{C["rust"]}" stroke="{C["light"]}" stroke-width="1.5"/><path d="{fit(key,23,w-28-b/2,360,b-18,anchor="middle",weight=600)}" fill="{C["bone"]}"/></g>'
    return wrap(s+frame(w,h,C['warm']),w,h)
out.mkdir(parents=True,exist_ok=True)
for i in range(15): (out/f'court-{COURTS[i][0]}.html').write_text(court(i),encoding='utf8')
for i in range(8): (out/f'pack-{PACKS[i][0].replace("The ","").replace(" ","")}.html').write_text(pack(i),encoding='utf8')
print(*(c[0] for c in COURTS))
