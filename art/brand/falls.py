"""The picture of both falls: Nacre on the left, Gonggong on the right, one empty chair between them.
python art/brand/falls.py HERO.png OUT.html   HERO is the picture of art/fall/banner.py. 1760 x 760."""
import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from kit import C,ROOT,text,seal,sea
hero,out=(pathlib.Path(p).resolve() for p in sys.argv[1:3]); W,H=1760,760
def T(t,size,x,y,c,**k): return f'<path d="{text(t,size,x,y,anchor="middle",**k)[0]}" fill="{c}"/>'
census=(ROOT/'docs/ash/The-Last-Census.png').as_uri()
b='<defs><clipPath id="l"><path d="M0 0H920L840 760H0z"/></clipPath><clipPath id="r"><path d="M920 0H1760V760H840z"/></clipPath>'
b+='<linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a171e" stop-opacity="0"/><stop offset=".62" stop-color="#0a171e" stop-opacity=".9"/><stop offset="1" stop-color="#0a171e"/></linearGradient></defs>'
b+=f'<rect width="{W}" height="{H}" fill="{C["bg"]}"/><g clip-path="url(#l)"><image href="{census}" x="-20" y="-20" width="960" height="573" preserveAspectRatio="xMidYMid slice"/></g>'
b+=f'<g clip-path="url(#r)"><image href="{hero.as_uri()}" x="560" y="-10" width="1210" height="591" preserveAspectRatio="xMidYMid slice"/></g>'
b+=f'<rect y="330" width="{W}" height="430" fill="url(#v)"/><path d="M920 0L865.3 520" stroke="{C["light"]}" stroke-width="3"/>'
b+=seal(880,548,44)
for x,n,l,k in((430,'The Ash Interregnum','HE KEEPS THE BOOKS. HE KNOWS WHAT YOU OWE.','X'),(1330,'The Water Sits Down','HE ASKS. HE BELIEVES WHATEVER YOU SAY.','F')):
    b+=T(n,57,x,610,C['bone'],track=1)+T(l,19,x,654,C['light'],track=3,weight=500)
    b+=f'<rect x="{x-27}" y="678" width="54" height="44" rx="7" fill="{C["rust"]}" stroke="{C["light"]}" stroke-width="1.5"/>'+T(k,26,x,709,C['bone'],weight=600)
b+=T('ONE EMPTY CHAIR',19,880,636,C['haze'],track=3,weight=500)
for m in(12,): b+=f'<rect x="{m}" y="{m}" width="{W-2*m}" height="{H-2*m}" fill="none" stroke="{C["warm"]}" stroke-width="1.5" opacity=".65"/>'
out.write_text(f'<!doctype html><meta charset="utf8"><body style="margin:0;background:{C["bg"]}"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" style="display:block">{b}</svg>',encoding='utf8')
