"""The banner and the link preview. python art/brand/hero.py PLANET.png JUNK.png OUTDIR
Writes two HTML pages. A browser turns them into pictures, see art/brand/README.md."""
import sys,pathlib,random
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from kit import C,text,seal,sea,mix
planet,junk,out=(pathlib.Path(p).resolve() for p in sys.argv[1:4])
def sun(cx,cy,r):
    import math
    s=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sun)"/>'
    for k,(q,w,o) in enumerate(((1.07,2.2,.9),(1.13,1,.5),(1.24,1,.34),(1.38,1,.22),(1.55,1,.14),(1.75,1,.09))): s+=f'<circle cx="{cx}" cy="{cy}" r="{r*q:.1f}" fill="none" stroke="{C["warm"]}" stroke-width="{w}" opacity="{o}"/>'
    # Fifteen gilt beads for the courts and two hundred marks for the winters.
    for i in range(200):
        a=math.pi*2*i/200; k=1.155 if i%10 else 1.18
        s+=f'<line x1="{cx+r*1.13*math.sin(a):.1f}" y1="{cy-r*1.13*math.cos(a):.1f}" x2="{cx+r*k*math.sin(a):.1f}" y2="{cy-r*k*math.cos(a):.1f}" stroke="{C["warm"]}" opacity=".55" stroke-width="1.2"/>'
    for i in range(15):
        a=math.pi*2*i/15; x,y=cx+r*1.24*math.sin(a),cy-r*1.24*math.cos(a)
        s+=f'<path d="M{x:.1f} {y-7:.1f}l7 7l-7 7l-7 -7z" fill="{C["light"]}" opacity=".85"/>'
    return s
def stars(w,h,n,seed):
    r=random.Random(seed); s=''
    for _ in range(n):
        x,y=r.uniform(0,w),r.uniform(0,h)*.85
        if x<w*.45 and h*.24<y<h*.74: continue
        s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.choice((.8,1,1.3,1.8))}" fill="{r.choice((C["bone"],C["haze"],C["warm"]))}" opacity="{r.uniform(.15,.7):.2f}"/>'
    return s
def front(t): return mix('#7a231b','#c9452f',t),mix('#93301f','#e4633f',t),mix('#c07a4c','#ffe3a6',t)
def page(w,h,cx,cy,d,line,boats,title):
    f=d/1030*1500
    defs=f'''<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#061118"/><stop offset=".55" stop-color="#0d2a34"/><stop offset="1" stop-color="#1f3b3f"/></linearGradient>
    <radialGradient id="sun" cx=".5" cy=".42" r=".62"><stop offset="0" stop-color="#f6a05a"/><stop offset=".55" stop-color="#d2492f"/><stop offset="1" stop-color="#8f2b20"/></radialGradient>
    <radialGradient id="glow"><stop offset="0" stop-color="#e0603a" stop-opacity=".55"/><stop offset="1" stop-color="#e0603a" stop-opacity="0"/></radialGradient>
    <linearGradient id="deep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a0f10" stop-opacity="0"/><stop offset="1" stop-color="#3a0f10" stop-opacity=".3"/></linearGradient>
    <linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb46b" stop-opacity="0"/><stop offset="1" stop-color="#ff9a5c" stop-opacity=".34"/></linearGradient></defs>'''
    s=f'<rect width="{w}" height="{h}" fill="url(#sky)"/>'+stars(w,h,190,7)+f'<circle cx="{cx}" cy="{cy}" r="{d*.98:.0f}" fill="url(#glow)"/>'+sun(cx,cy-d*.03,d*.575)
    s+=f'<image href="{planet.as_uri()}" x="{cx-f/2:.1f}" y="{cy-f/2:.1f}" width="{f:.1f}" height="{f:.1f}"/>'
    s+=f'<rect x="0" y="{line-120}" width="{w}" height="122" fill="url(#mist)"/>'
    rows=[sea(0,w,line+i*22,line+i*22+1,26+i*6,lambda t,i=i:front(min(1,i/6)),None,1.2+i*.12) for i in range(0,12) if line+i*22<h+10]
    s+=f'<rect x="0" y="{line+9}" width="{w}" height="{h-line}" fill="{front(0)[0]}"/>'
    for i,r in enumerate(rows):
        s+=r
        for b in boats:
            if b[0]==i: s+=f'<image href="{junk.as_uri()}" x="{b[1]}" y="{b[2]}" width="{b[3]}" height="{b[3]}"'+(f' transform="translate({2*b[1]+b[3]} 0) scale(-1 1)"' if b[4] else '')+'/>'
    s+=f'<rect x="0" y="{line}" width="{w}" height="{h-line}" fill="url(#deep)"/>'
    s+=title+f'<rect x="12" y="12" width="{w-24}" height="{h-24}" fill="none" stroke="{C["warm"]}" stroke-width="1.5" opacity=".65"/>'
    for x in(12,w-12):
        for y in(12,h-12): s+=f'<path d="M{x} {y-8}l8 8l-8 8l-8 -8z" fill="{C["light"]}"/>'
    return f'<!doctype html><body style="margin:0;background:#061118"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">{defs}{s}</svg>'
def words(x,y,k,lines):
    s=seal(x+62*k,y+62*k,62*k); y+=205*k
    s+=f'<path d="{text("The",44*k,x,y,track=3*k)[0]}" fill="{C["warm"]}"/>'
    s+=f'<path d="{text("Cinnabar",126*k,x-5*k,y+112*k,track=2*k)[0]}" fill="{C["bone"]}"/><path d="{text("Sea",126*k,x-5*k,y+226*k,track=2*k)[0]}" fill="{C["bone"]}"/>'
    s+=f'<rect x="{x}" y="{y+262*k}" width="{470*k}" height="1.5" fill="{C["copper"]}"/><path d="M{x+235*k} {y+255.5*k}l7 7l-7 7l-7 -7z" fill="{C["light"]}"/>'
    for i,(t,c) in enumerate(lines): s+=f'<path d="{text(t,23*k,x,y+(304+i*36)*k,track=4.2*k,weight=500)[0]}" fill="{c}"/>'
    return s
L=[('FIFTEEN COURTS  ·  TWO HUNDRED WINTERS',C['light']),('TWO WARRANTS FOR ONE HARVEST',C['haze'])]
out.mkdir(parents=True,exist_ok=True)
(out/'hero.html').write_text(page(1760,860,1262,468,660,672,[(1,742,594,124,0),(4,1520,590,212,1)],words(96,66,1.0,L)),encoding='utf8')
(out/'social.html').write_text(page(1280,640,925,347,484,502,[(1,560,440,96,0),(4,1120,440,158,1)],words(62,34,.76,L)),encoding='utf8')
