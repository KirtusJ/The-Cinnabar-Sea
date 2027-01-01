import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loong import *
R=random.Random(4)

reset(light=(-.35,-.55,.75),rim=(.35,-.35,-.85))
sky(['#17101c','#3a1420','#8a1f1c','#e2521c','#ffae34','#ffe48a'],stops=[0,.12,.26,.42,.56,.7],bands=16)
for i in range(15):
    a=math.pi*(i/14); line([(3.0*math.cos(a),-1+3.0*math.sin(a)),(7.5*math.cos(a),-1+7.5*math.sin(a))],29,.16,'#f08a2c')
cloud(-4.6,3.5,.8,20,'#3a2430','#0e080e','#a83a24',seed=3); cloud(4.4,3.6,.7,20,'#3a2430','#0e080e','#a83a24',seed=8); cloud(0,3.95,.6,21,'#3a2430','#0e080e','#a83a24',seed=1)
RK=('#120c16','#2a1a26','#4a2a30')
for s in(-1,1):
    for k,(dx,c,e,yy) in enumerate(((-1.5,'#8a2a20','#ffae34',12),(-.5,'#4a1c26','#e2521c',11),(.55,'#1c111d','#8a2a20',10))):
        w=[]; 
        for q in np.linspace(0,1,15): w.append((7.6-4.4*q**.75+dx+R.uniform(-.16,.16),2.9-.55*k-4.9*q**1.5+R.uniform(-.14,.14)))
        poly([(s*9,w[0][1]+.1)]+[(s*a,b) for a,b in w]+[(s*2,-5),(s*9,-5)],yy,c,.07); line([(s*(9),w[0][1]+.1)]+[(s*a,b) for a,b in w],yy-.1,.07,e)
        for a,b in w[2:-3:2]: line([(s*(a+.1),b-.12),(s*(a+.35),b-.6),(s*(a+.3),b-1.1)],yy-.12,.06,e,True)
C=dict(body=('#0c0a12','#241e2c','#4a404e'),rim='#ff9a2e',edge='#f0a824',belly=('#6a3a10','#c07a1e','#ffd050'),fin=('#3a1410','#a8301a','#ff8a2a'),mane=('#2a0c10','#8a1f1a','#e2521c'),horn=('#6a4010','#e8a82a','#ffe894'),
 eye='#ffe46a',whisker=('#a86a14','#ffc83a','#fff0a0'),tooth=('#c8a868','#fff0c8','#ffffff'),socket='#000000')
d=loong([(.3,-1.6,1.0),(1.9,-1.0,1.75),(3.7,-.7,1.6),(4.95,-.5,.1),(3.7,-1.0,-1.5),(1.4,-1.6,-1.85),(-1.8,-1.7,-1.9),(-4.4,-.8,-1.3),(-5.2,.8,.2),(-3.9,2.2,1.5),(-1.8,3,2.0),(-.3,3,2.9),(-1.6,3,3.5)],radius=.92,head_dir=(-.9,-.5,-.3),head_scale=1.3,jaw=8,colors=C,
 whisk=[(1.95,.42,.2),(2.3,.9,.15),(2.5,1.2,.7),(2.1,1.3,1.1),(1.75,1.3,.8),(2.0,1.3,.6)])
# hoard of ingots
sv=toon(('#5a6480','#c4cad8','#fffdf4'),rim='#ffb040',grain=.05)
def ingot(x,y,z,s):
    v=[(x+a*s*w,y+b*s*.3*w,z+h*s) for w,h in((.62,0),(.95,.42)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; v[4]=(v[4][0]-.1*s,v[4][1],v[4][2]+.16*s);v[7]=(v[7][0]-.1*s,v[7][1],v[7][2]+.16*s);v[5]=(v[5][0]+.1*s,v[5][1],v[5][2]+.16*s);v[6]=(v[6][0]+.1*s,v[6][1],v[6][2]+.16*s)
    fixn(mk(v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],sv,False,.045)); blob((x,y-.02,z+.45*s),(.48*s,.3*s,.27*s),sv,.035,seg=16)
for r in range(6):
    n=7-r
    for i in range(n): ingot(1.0+(i-(n-1)/2)*.98+R.uniform(-.07,.07),.3+r*.12-R.random()*.1,-1.3+r*.5,.43)
# slate account books
sl=toon(('#1c2836','#3c5468','#7a9aa6'),grain=.05); bx,bz=-3.35,-1.25
for i in range(3):
    w=.75-.05*i; x=bx+R.uniform(-.08,.08); z=bz+i*.2; mk_=[(x-w,-3,z),(x+w,-3,z),(x+w,-3,z+.17),(x-w,-3,z+.17)]; poly([(p[0],p[2]) for p in mk_],-3,'#3c5468' if i%2 else '#2a3c4e',.05); line([(x-w+.1,z+.085),(x+w-.1,z+.085)],-3.05,.035,'#c8c8b0')
poly([(bx-1.0,bz+.66),(bx,bz+.56),(bx,bz+1.02),(bx-.85,bz+1.16)],-3.1,'#7a9aa6',.05); poly([(bx+1.0,bz+.66),(bx,bz+.56),(bx,bz+1.02),(bx+.85,bz+1.16)],-3.1,'#5c7c8c',.05)
for s in(-1,1):
    for q in range(4):
        for p in range(3): x=bx+s*(.18+.22*p); line([(x,bz+.69+q*.1+.025*p),(x+s*.13,bz+.705+q*.1+.025*p)],-3.2,.04,'#fff0c0')
# spectacles of fire-light
H=d['head']; g=H(1.3,.1,.72)
for q,r in((-.32,.3),(.36,.3)):
    c=(g[0]+q,g[2]+.05*(q>0)); ring=[(c[0]+r*math.cos(t),c[1]+r*math.sin(t)) for t in np.linspace(0,6.3,50)]
    line(ring,-5.0,.17,'#c03a10'); line(ring,-5.05,.1,'#fff2a0')
line([(g[0]-.06,g[2]+.05),(g[0]+.02,g[2]+.12),(g[0]+.1,g[2]+.07)],-5.06,.09,'#fff2a0'); line([(g[0]+.66,g[2]+.1),(g[0]+1.3,g[2]+.3)],-5.0,.07,'#fff2a0')
# crater lip, then the street far below
lip=[(-8,-1.9)]+[(-6.9+i*.55,-2.62+.22*R.random()+.9*(abs(-6.9+i*.55)/6.9)**3) for i in range(26)]+[(8,-1.9),(8,-6),(-8,-6)]
poly(lip,-3.5,'#1a0f1a',.08)
for i in range(22): x=-6.6+i*.62; z=-2.75+.7*(abs(x)/6.9)**3; line([(x,z),(x+R.uniform(-.25,.25),z-R.uniform(.2,.55))],-3.6,.05,R.choice(['#e2521c','#8a1f1c','#4a2a30']),True)
poly([(-8,-3.55),(8,-3.55),(8,-6),(-8,-6)],-3.7,'#3a1c28',.05)
for i in range(15):
    x=-6.5+i*.93+R.uniform(-.12,.12); z=-3.72 if i%2 else -4.02; c=R.choice(['#c4322a','#e8a82a','#2f6a70'])
    poly([(x-.29,z),(x+.29,z),(x+.29,z+.24),(x-.29,z+.24)],-4,'#ffcf6a',.035); poly([(x-.4,z+.22),(x+.4,z+.22),(x+.26,z+.4),(x-.26,z+.4)],-4.1-.02*(i%2==0),c,.04)
    panda(x-.1,z-.01,.22,-4.2,'#27405e'); line([(x+.15+.06*math.sin(q*9),z+.42+q*.42) for q in np.linspace(0,1,16)],-4.1,.035,'#f4e4c8',True); disc(x+.44,z+.1,.06,-4.2,'#ff7a2a',.02)
for i in range(150): x=R.uniform(-6.9,6.9); z=R.uniform(-4,4.1); disc(x,z,R.uniform(.018,.05),-6,R.choice(['#d8c8b8','#a89a94','#ffb04a']))
render('zang',bgra=True,samples=8)
