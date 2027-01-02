"""The emblem, the banner, the link picture, the pack card, the finds by region and the tide line.

From the root of an assembled copy, after banner.py: python art/fall/brand.py HERO.png OUTDIR
Needs fontTools. Writes two SVG files and four HTML pages. A browser turns the pages into pictures at the
size in their names. Colors, lettering and the sea pattern come from ../brand/kit.py."""
import sys,pathlib
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'brand'))
from kit import C,text,seal,sea,mix,svg
DEEP='#0f3a42'
def tide(t): return mix('#0d3038','#1d5f60',t),mix('#113c44','#2b7a74',t),mix('#3f8078','#a9dcc4',t)
def emblem(cx,cy,r,key='e'):
    """The chair with the river up to its seat. Made to sit beside the seal of the game, never instead of it."""
    u=r/100; P=lambda d:f'<path d="{d}"/>'
    def at(x,y): return f'{cx+x*u:.2f} {cy+y*u:.2f}'
    def box(x,y,w,h): return f'<rect x="{cx+x*u:.2f}" y="{cy+y*u:.2f}" width="{w*u:.2f}" height="{h*u:.2f}"/>'
    def dot(x,y,q,f=None): return f'<circle cx="{cx+x*u:.2f}" cy="{cy+y*u:.2f}" r="{q*u:.2f}"'+(f' fill="{f}"' if f else '')+'/>'
    s=f'<defs><clipPath id="{key}"><circle cx="{cx}" cy="{cy}" r="{88*u:.2f}"/></clipPath></defs><circle cx="{cx}" cy="{cy}" r="{r}" fill="{DEEP}"/>'
    s+=f'<g fill="{C["light"]}">'+P(f'M{at(-34,22)}L{at(-36,-30)}Q{at(-30,-44)} {at(-14,-47)}L{at(0,-60)}L{at(14,-47)}Q{at(30,-44)} {at(36,-30)}L{at(34,22)}Z')
    s+=dot(0,-67,6.5)+dot(-41,-44,5)+dot(41,-44,5)+P(f'M{at(-34,-26)}L{at(-42,-42)}L{at(-38,-44)}L{at(-27,-34)}Z')+P(f'M{at(34,-26)}L{at(42,-42)}L{at(38,-44)}L{at(27,-34)}Z')+box(-56,-2,10,32)+box(46,-2,10,32)+dot(-51,-5,7)+dot(51,-5,7)+box(-56,20,112,11)+'</g>'
    s+=f'<path d="M{at(-24,13)}L{at(-26,-26)}Q{at(-20,-36)} {at(-9,-38)}L{at(0,-46)}L{at(9,-38)}Q{at(20,-36)} {at(26,-26)}L{at(24,13)}Z" fill="{C["rust"]}"/>'+dot(0,-16,10,C['light'])
    s+=f'<g clip-path="url(#{key})">'+sea(cx-100*u,cx+100*u,cy+34*u,cy+100*u,16*u,tide,None,1.5*u)+'</g>'
    return s+f'<circle cx="{cx}" cy="{cy}" r="{r-1.5*u:.2f}" fill="none" stroke="{C["light"]}" stroke-width="{2.6*u:.2f}"/><circle cx="{cx}" cy="{cy}" r="{91*u:.2f}" fill="none" stroke="{C["jade"]}" stroke-width="{1.4*u:.2f}"/>'
def frame(w,h,m=12):
    s=f'<rect x="{m}" y="{m}" width="{w-2*m}" height="{h-2*m}" fill="none" stroke="{C["warm"]}" stroke-width="1.5" opacity=".65"/>'
    for x in(m,w-m):
        for y in(m,h-m): s+=f'<path d="M{x} {y-8}l8 8l-8 8l-8 -8z" fill="{C["light"]}"/>'
    return s
def T(t,size,x,y,c,**k): return f'<path d="{text(t,size,x,y,**k)[0]}" fill="{c}"/>'
def words(x,y,k):
    s=emblem(x+62*k,y+62*k,62*k)+seal(x+170*k,y+62*k,31*k)+T('The Cinnabar Sea',25*k,x+216*k,y+58*k,C['bone'],track=1)+T('A TIMELINE OF THE FALL',15*k,x+217*k,y+86*k,C['haze'],track=3*k,weight=500); y+=205*k
    s+=T('The',44*k,x,y,C['warm'],track=3*k)+T('Water',113*k,x-3*k,y+106*k,C['bone'],track=2*k)+T('Sits Down',113*k,x-5*k,y+214*k,C['bone'],track=0)
    s+=f'<rect x="{x}" y="{y+262*k}" width="{470*k}" height="1.5" fill="{C["copper"]}"/><path d="M{x+235*k} {y+255.5*k}l7 7l-7 7l-7 -7z" fill="{C["light"]}"/>'
    return s+T('THE THRONE WAS EMPTY, SO HE ASKED',22*k,x,y+304*k,C['light'],track=3*k,weight=500)
def page(w,h,body,defs=''): return f'<!doctype html><meta charset="utf8"><body style="margin:0;background:{C["bg"]}"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" style="display:block"><defs>{defs}</defs>{body}</svg>'
def waves(w,h,top,r):
    """The sea of the other banners, coming up through his reflection."""
    return '<g mask="url(#m)">'+sea(0,w,top,h,r,lambda t:('#123f47','#1b5558',mix('#4f968b','#b5e2cb',t)),None,1.2)+'</g>'
def fade(h,a,b,o): return f'<linearGradient id="g" x1="0" y1="{a}" x2="0" y2="{b}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="{o}"/></linearGradient><mask id="m"><rect width="100%" height="{h}" fill="url(#g)"/></mask>'
def regions(sheet):
    """Fifteen finds of the five regions and the three that reach everybody. The other six are for those who get there."""
    w,h=1760,1000; cols=('River','The generous measure|The jar behind nine bins|The first sluice key'),('Hills','The brick of good tea|The fish that looks away|The bell inside the pine'),('Peaks','The horn for small things|The helmet with the plume|The last post'),('Coast','The pearl that minds lies|Fourteen letters, unsent|Eighty springs of tribute'),('Ash and grass','One stirrup|The mirror in the salt|The bow at Throat Gate'),('The whole basin','The leftover day|The Empire\'s ladle|The boat with a candle')
    tone={'REGULAR':C['haze'],'UNCOMMON':C['jade'],'RARE':C['warm'],'LEGENDARY':'#f39a72'}
    s=f'<rect width="{w}" height="{h}" fill="{C["bg"]}"/><g opacity=".5">'+sea(0,w,h-64,h,32,tide,None,1.2)+'</g>'+T('What Came Loose',54,w/2,92,C['bone'],anchor='middle',track=2)+T('EIGHTEEN SMALL THINGS THE EMPIRE WAS HOLDING IN PLACE',19,w/2,130,C['haze'],anchor='middle',track=3,weight=500)
    for c,(name,items) in enumerate(cols):
        x=60+c*276; W=260; cx=x+W/2
        s+=f'<rect x="{x}" y="166" width="{W}" height="742" rx="10" fill="{C["lacquer"]}" stroke="{C["warm"] if c==5 else C["edge"]}" stroke-width="1.5"/>'+T(name,27 if len(name)<14 else 23,cx,210,C['light'],anchor='middle',track=1)
        for r,n in enumerate(items.split('|')):
            k=c*3+r; y=232+r*226; kind='LEGENDARY' if c==5 else ('REGULAR','UNCOMMON','RARE')[r]
            s+=f'<svg x="{cx-64}" y="{y}" width="128" height="128" viewBox="0 {96*k} 96 96"><image href="{sheet}" width="96" height="2304"/></svg>'
            a=n.split(' '); half=min(range(1,len(a)),key=lambda i:abs(len(' '.join(a[:i]))-len(' '.join(a[i:])))); 
            for j,q in enumerate((' '.join(a[:half]),' '.join(a[half:]))): s+=T(q,20,cx,y+149+j*23,C['bone'],anchor='middle',weight=500)
            s+=T(kind,13.5,cx,y+195,tone[kind],anchor='middle',track=2.5,weight=600)
    return page(w,h,s+frame(w,h))
def main(hero,out):
    out.mkdir(parents=True,exist_ok=True); art=hero.resolve().as_uri()
    (out/'Emblem.svg').write_text(svg(256,256,emblem(128,128,126),'The Water Sits Down: a chair with the river up to its seat'),newline='\n')
    (out/'Tide.svg').write_text(svg(1600,64,'<defs><clipPath id="c"><rect width="1600" height="64"/></clipPath></defs><g clip-path="url(#c)">'+sea(0,1600,4,64,32,tide,None,1.3)+'</g>','The sea pattern in river colors'),newline='\n')
    (out/'Banner-1760x860.html').write_text(page(1760,860,f'<image href="{art}" width="1760" height="860"/>'+waves(1760,860,690,30)+words(96,66,1)+frame(1760,860),fade(860,690,860,.55)),encoding='utf8')
    k=640/860; W=1760*k; (out/'Link-1280x640.html').write_text(page(1280,640,f'<image href="{art}" x="{1280-W:.1f}" width="{W:.1f}" height="640"/>'+waves(1280,640,520,22)+words(60,44,.7)+frame(1280,640),fade(640,520,640,.55)),encoding='utf8')
    (out/'Finds-1760x1000.html').write_text(regions((HERE/'finds.png').as_uri()),encoding='utf8')
if __name__=='__main__': main(pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2]))
