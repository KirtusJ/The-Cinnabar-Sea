"""The seal, the lettering and the sea pattern as vectors.

Run from the source root: python art/brand/kit.py
Needs fontTools. Writes docs/brand/*.svg. Colors are the ones in source/paper.txt.
"""
import math,pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib.instancer import instantiateVariableFont

ROOT=pathlib.Path(__file__).resolve().parents[2]
OUT=ROOT/'docs/brand'
C=dict(paper='#f6e4bd',bone='#ffefd0',warm='#e9bd73',light='#ffdb94',ink='#0c1f26',bg='#0a171e',jade='#68d0ad',
       copper='#a78a55',rust='#a1392b',hot='#f18162',haze='#a1bcb7',lacquer='#143139',edge='#435e59')
FONTS={}
def font(name,weight=None):
    if (name,weight) not in FONTS:
        f=TTFont(ROOT/'fonts'/name)
        if weight and 'fvar' in f: f=instantiateVariableFont(f,{'wght':weight})
        FONTS[name,weight]=f
    return FONTS[name,weight]
def text(s,size,x=0,y=0,track=0,name='Cinzel.ttf',weight=400,anchor='start',caps=1.0):
    """One SVG path for a line of text, and its width. Small letters of Cinzel are small capitals."""
    f=font(name,weight); k=size/f['head'].unitsPerEm; g=f.getGlyphSet(); m=f.getBestCmap(); h=f['hmtx']
    w=sum(h[m[ord(c)]][0]*k+track for c in s)-track
    if anchor=='middle': x-=w/2
    if anchor=='end': x-=w
    pen=SVGPathPen(g,ntos=lambda v:('%.2f'%v).rstrip('0').rstrip('.'))
    for c in s:
        n=m[ord(c)]; g[n].draw(TransformPen(pen,(k,0,0,-k,x,y))); x+=h[n][0]*k+track
    return pen.getCommands(),w
def seal(cx,cy,r,ring=True):
    """A gate on a stair: the lock at Red Stair. Measured from the seal the game draws."""
    u=r/100
    def b(x,y,w,h): return f'<rect x="{cx+x*u:.2f}" y="{cy+y*u:.2f}" width="{w*u:.2f}" height="{h*u:.2f}"/>'
    s=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{C["rust"]}"/>'
    if ring: s+=f'<circle cx="{cx}" cy="{cy}" r="{r-1.5*u:.2f}" fill="none" stroke="{C["light"]}" stroke-width="{2.6*u:.2f}"/><circle cx="{cx}" cy="{cy}" r="{91*u:.2f}" fill="none" stroke="#ec9263" stroke-width="{1.4*u:.2f}"/>'
    s+=f'<g fill="{C["light"]}"><path d="M{cx} {cy-73*u:.2f}l{13.5*u:.2f} {13.5*u:.2f}l{-13.5*u:.2f} {13.5*u:.2f}l{-13.5*u:.2f} {-13.5*u:.2f}z"/>'
    s+=b(-51,-41,102,10)+b(-35,-31.5,10,31)+b(-5,-31.5,10,31)+b(25,-31.5,10,31)+b(-35,10,70,8)+b(-51,30,102,8)+b(-65,50,130,8)+'</g>'
    return s
def scale(x,y,r,tone,line,w=1.4):
    """One scale of the seigaiha sea."""
    s=''
    for i,q in enumerate((1,.78,.56,.34)):
        s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*q:.1f}" fill="{tone if i%2==0 else line[1]}" stroke="{line[0]}" stroke-width="{w}"/>'
    return s
def sea(x0,x1,y0,y1,r,tones,line,w=1.4):
    """Rows from back to front. tones(t) gives (dark, light, stroke) for t from 0 at the back to 1."""
    s='' ; rows=int((y1-y0)/(r*.5))+2
    for j in range(rows):
        t=j/max(1,rows-1); a,b,c=tones(t); y=y0+r+j*r*.5
        x=x0-r+(j%2)*r
        while x<x1+r: s+=scale(x,y,r,a,(c,b),w); x+=2*r
    return s
def mix(a,b,t):
    p=[int(a[i:i+2],16) for i in(1,3,5)]; q=[int(b[i:i+2],16) for i in(1,3,5)]
    return '#%02x%02x%02x'%tuple(round(u+(v-u)*t) for u,v in zip(p,q))
def svg(w,h,body,title): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{title}</title>{body}</svg>\n'
def main():
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'Seal.svg').write_text(svg(256,256,seal(128,128,126),'The seal of The Cinnabar Sea'),newline='\n')
    for n,ink,sub in(('Wordmark-dark',C['bone'],C['warm']),('Wordmark-light',C['ink'],C['rust'])):
        a,w=text('The Cinnabar Sea',92,240,132,track=2); b,_=text('COURTS OF SMOKE',25,244,186,track=11.5)
        (OUT/f'{n}.svg').write_text(svg(round(w+262),224,seal(112,112,100)+f'<path d="{a}" fill="{ink}"/><path d="{b}" fill="{sub}"/>','The Cinnabar Sea. Courts of Smoke'),newline='\n')
    t=lambda t:(mix('#7c241c','#b23a29',t),mix('#8f2d22','#c64a33',t),mix('#c9804f','#ffdb94',t))
    (OUT/'Sea.svg').write_text(svg(1600,64,'<defs><clipPath id="c"><rect width="1600" height="64"/></clipPath></defs><g clip-path="url(#c)">'+sea(0,1600,4,64,32,t,None,1.3)+'</g>','The sea pattern'),newline='\n')
if __name__=='__main__': main()
