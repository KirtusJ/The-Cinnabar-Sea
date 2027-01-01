import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loong import *
R=random.Random(4)

reset(light=(-.55,-.5,.7),rim=(.7,-.2,.5))
sky(['#0f4a7c','#1d6c9c','#4f9cb4','#a9cdb8','#f4e3b0','#f4e3b0'],stops=[0,.25,.5,.68,.8,1],bands=18)
W=('#5b7296','#c6d2dc','#fffaf0'); W2=('#47608a','#93a9c2','#dfe6e6')
mountain(-5.5,-2.9,7,2.3,22,('#6f93a8','#9dbab8','#d8dcc0'),3,ow=.03,ink='#3c5c7c'); mountain(5.5,-2.9,9,3.3,21,('#6f93a8','#9dbab8','#d8dcc0'),8,ow=.03,ink='#3c5c7c')
I='#16203c'
C=dict(body=W,rim=None,edge='#34486e',belly=('#8a7a6a','#e6cf9a','#fff2cc'),fin=('#3c5884','#7f9cba','#e8eeee'),mane=('#2c4470','#6c8db0','#d4e0e6'),horn=('#8a6230','#dfae54','#fff0b8'),eye='#ffb81e',whisker=('#a87a30','#f0c050','#fff0b0'),mouth='#5a1420',tongue=('#8a1f2c','#d4483c','#ff9a78'),socket='#16203c')
d=loong([(-.35,-1.4,.55),(.8,-.9,.65),(1.7,-.3,-.3),(2.9,.2,-1.3),(4.1,.4,-.7),(5.1,.8,.1),(6.1,1.0,-.7),(7.6,1.2,-1.5),(9,1.5,-1.6)],radius=.88,head_dir=(-1,-.46,.24),head_scale=1.2,jaw=14,colors=C,profile=lambda t:(.85+.2*min(1,t*3))*(1 if t<.5 else 1-.5*(t-.5)))
# wings: far one first
FW=(('#3c5884','#6c8db0','#a8c0d0'),('#34507c','#5a7ca4','#93aec4'),('#2c4470','#4c6c98','#7f9cba'))
wing((.7,2.5,.6),(1.0,2.5,2.5),(2.7,2.5,3.5),fall=(.95,0,.15),length=1.9,n=13,cols=FW)
wing((1.6,-.1,.2),(2.5,-.1,1.9),(4.6,-.1,2.75),fall=(.8,0,-.5),length=2.3,n=16)
# she is the ridge: cliffs fall from her body
for i,(x,w,h,y) in enumerate(((-.6,5.2,2.5,1.2),(3.0,5.0,2.0,-.6),(5.9,5.0,2.3,-.2),(1.2,3.6,2.1,-1.0),(-3.9,4.4,1.3,.5))): mountain(x,-3.2,w,h,y,W2 if i%2 else ('#5b7296','#b0c0ce','#f2f0e6'),11+i,ow=.05,ink=I,rough=.4)
leg(d,.2,(-.6,-3.2,-1.7),size=.36,knee=(.9,-3.0,-.5))
# steppe
poly([(-8,-6),(8,-6),(8,-2.5),(3,-2.35),(-2,-2.5),(-8,-2.4)],-4.5,'#d99a4e',.07,I); poly([(-8,-6),(8,-6),(8,-3.45),(1,-3.3),(-8,-3.5)],-4.6,'#b86f3a',0)
rows=[-2.62,-2.85,-3.13,-3.46,-3.85,-4.3]; G={}
for j,z in enumerate(rows):
    w=.75+.2*j
    for i in range(-12,13): G[j,i]=((i+.5*(j%2))*w+R.uniform(-.2,.2)*w,z+R.uniform(-.06,.06)*(1+.4*j))
for (j,i),p in G.items():
    def crk(q):
        if abs(p[0])<9: m=[(p[0]+(q[0]-p[0])*t+(R.uniform(-.05,.05) if 0<t<1 else 0),p[1]+(q[1]-p[1])*t+(R.uniform(-.035,.035) if 0<t<1 else 0)) for t in (0,.3,.6,1)]; line(m,-4.7,.025+.012*j,'#5a2c24')
    if R.random()<.85 and (j,i+1) in G: crk(G[j,i+1])
    if R.random()<.8 and j<5: crk(min((G[j+1,k] for k in range(-12,13)),key=lambda q:abs(q[0]-p[0])))
def horse(x,z,s,c,f=1):
    q=lambda l:[(x+f*a*s,z+b*s) for a,b in l]; Y=-5
    for o,cc in((.07,I),(0,c)):
        y=Y-(0 if o else .1)
        line(q([(-.5,.62),(-.2,.58),(.2,.58),(.45,.66)]),y,.36*s+o,cc); line(q([(.4,.62),(.6,.95),(.66,1.1)]),y,.2*s+o,cc); line(q([(.6,1.1),(.95,.92)]),y,.16*s+o,cc)
        for l in(-.5,-.34,.28,.44): line(q([(l,.5),(l+.03,.25),(l-.03,0)]),y,.08*s+o*.8,cc)
        line(q([(-.55,.7),(-.8,.5),(-.85,.25)]),y,.1*s+o*.7,I)
    line(q([(.35,.8),(.52,1.05),(.6,1.2)]),Y-.15,.08*s,I)
for x,z,s,c,f in((-5.7,-3.2,.42,'#8a3c28',1),(-4.9,-3.45,.46,'#f0dcb0',1),(-4.0,-3.15,.4,'#5a2c24',1),(-2.9,-3.5,.44,'#a8522c',-1),(3.6,-3.3,.42,'#f0dcb0',-1),(4.5,-3.5,.46,'#8a3c28',-1)): horse(x,z,s,c,f)
panda(-2.1,-3.55,.5,-5,'#b3242b',hat='#dfae54',face=-1); panda(-1.65,-3.6,.38,-5,'#27405e',face=-1)
# the shut door of heaven
x,z=-5.5,3.0
_p,_l,_d=poly,line,disc; Z=lambda P:[(x+(a-x)*.68,z+(b-z)*.68) for a,b in P]
poly=lambda P,*a:_p(Z(P),*a); line=lambda P,*a:_l(Z(P),*a); disc=lambda a,b,r,*k:_d(x+(a-x)*.68,z+(b-z)*.68,r*.68,*k)
poly([(x-.5,z-.1),(x+.5,z-.1),(x+.5,z),(x-.5,z)],10,'#ffffff',.04,I); poly([(x-.68,z-.22),(x+.68,z-.22),(x+.68,z-.1),(x-.68,z-.1)],10.1,'#e8eeee',.04,I)
poly([(x-.33,z),(x+.33,z),(x+.33,z+.72),(x-.33,z+.72)],10,'#ffffff',.05,I); line([(x,z),(x,z+.72)],9.8,.045,I)
for s in(-1,1): disc(x+s*.08,z+.34,.04,9.7,'#dfae54',.02)
poly([(x-.6,z+.72),(x+.6,z+.72),(x+.38,z+.9),(x-.38,z+.9)],9.8,'#ffffff',.05,I)
render('ying',bgra=True,samples=8)
