import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from toonb import *
OPEN='open' in sys.argv; out=sys.argv[-1]; s=reset(); rnd=random.Random(4)
K='#120a16'; eyeP=(0,-3.2,.9)
if OPEN:
    sky([(0,'#ffe08a'),(.24,'#ffb84a'),(.36,'#ee7a34'),(.48,'#b93a30'),(.6,'#6d1c3a'),(.74,'#351338'),(.88,'#1a0d2c')],-2,13,30)
    far,mid=flat('f','#a83a30'),flat('g','#6d1f36')
    rockm=mat('rock',[(-1,'#2b1230'),(.0,'#4d1735'),(.5,'#96342f'),(.8,'#ef8a3c')],L=(-.1,-1,-.35),nz=.25,rim=[((.0,.2,1),.75,'#ffd98a')])
    body=mat('body',[(-1,'#3d0a1c'),(.05,'#7d1420'),(.45,'#c42a22'),(.78,'#f0602c'),(.95,'#ffb54a')],L=(0,-1,-.55),nz=.05,scales=(9,1.1),line='#3d0a1c')
    ground=mat('gr',[(-1,'#6d1f36')],nz=0)
    face=mat('face',[(-1,'#a34a3c'),(-.1,'#e08a5a'),(.2,'#f7c48a'),(.5,'#ffe6b8'),(.86,'#fff6dc')],L=(0,-1,.05),nz=.03)
    hair=mat('hair',[(-1,'#1a0c1e'),(.25,'#3d1830'),(.8,'#6b2335')],L=(0,-.6,.8),nz=.06)
    cl=mat('cl',[(-1,'#4d1735'),(-.1,'#96342f'),(.35,'#ef8a3c'),(.72,'#ffd98a')],L=(0,-.5,-.8),nz=.04); cll=flat('cll','#4d1735')
else:
    sky([(0,'#3c4a78'),(.2,'#2b3765'),(.4,'#1f2850'),(.62,'#161c3d'),(.82,'#0e122b')],-2,11,30)
    far,mid=flat('f','#232d57'),flat('g','#1a2145')
    rockm=mat('rock',[(-1,'#0d1026'),(-.1,'#1d2346'),(.3,'#33406e'),(.55,'#7186b4')],L=(-.75,-.35,.6),nz=.25,rim=[((-.6,.2,.8),.9,'#a9bcd6')])
    body=mat('body',[(-1,'#22061a'),(-.05,'#4d0c22'),(.3,'#86152a'),(.66,'#b82a30')],L=(-.65,-.5,.6),nz=.05,scales=(9,1.1),line='#1c0516',rim=[((-.55,.1,.85),.93,'#e8705a')])
    ground=mat('gr',[(-1,'#222b52')],nz=0)
    face=mat('face',[(-1,'#4c4270'),(-.12,'#8a7a9e'),(.14,'#c9b4bd'),(.42,'#efdfd2'),(.9,'#fbf3e4')],L=(-.5,-.75,.35),nz=.03,rim=[((.1,-.25,-1),.9,'#e39a62')])
    hair=mat('hair',[(-1,'#0b0a1c'),(.3,'#1b1d3c'),(.75,'#39466f')],L=(-.6,-.4,.7),nz=.06)
    cl=mat('cl',[(-1,'#1a2145'),(0,'#2d3a68'),(.4,'#4c6090'),(.78,'#8ea6c4')],L=(-.5,-.4,.8),nz=.04); cll=flat('cll','#161c3d')
# sky: rings of the count, stars
rc=flat('rc','#ff9a4a' if OPEN else '#31407a',.5)
for r in ([3.4,4.2,5.1,6.1,7.2,8.4,9.7,11.1] if OPEN else [5,6.2,7.5,8.9,10.4]):
    ring((0,24,5),r,.07,rc)
    if not OPEN:
        for k in range(int(r*9)):
            a=k/int(r*9)*6.283; 
            if k%5: tube([(r*math.cos(a),23.9,5+r*math.sin(a)),((r+.3)*math.cos(a),23.9,5+(r+.3)*math.sin(a))],.022,rc,0,4)
st=flat('st','#f6ecd0')
for i in range(130):
    x,z=rnd.uniform(-13,13),rnd.uniform(-1,12)
    if OPEN and z<6.5: continue
    ball((x,23,z),rnd.choice([.03,.04,.05,.09]),st,0,6)
ridge(21,1.6,1.9,3,far,20); ridge(17,.5,1.7,8,mid,18)
# the pillar
def pillar():
    n,h=40,46; vs=[];fs=[]; top=lambda a:4.15+.8*math.cos(a-2.7)+.55*noise.noise(V((math.cos(a)*3,math.sin(a)*3,2)))*2
    for j in range(h+1):
        t=j/h
        for k in range(n):
            a=2*math.pi*k/n; z=-1.6+t*(top(a)+1.6); r=(2.5-.75*min(t*1.3,1)+.25*max(0,t-.75))
            q=noise.noise(V((math.cos(a)*2.6,math.sin(a)*2.6,z*.35)))*.55+noise.noise(V((math.cos(a)*6,math.sin(a)*6,z*.9)))*.25
            r+=q; vs.append((r*math.cos(a),6+r*math.sin(a),z))
    for j in range(h):
        for k in range(n): fs.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
    vs.append((0,6,3.6)); c=len(vs)-1
    for k in range(n): fs.append((h*n+k,h*n+(k+1)%n,c))
    return obj(vs,fs,rockm,.045,False)
pl=pillar(); sk=Skin(pl)
for i in range(9): # what broke off still hangs there
    rock((rnd.uniform(-.6,2.6),6+rnd.uniform(-1,1),4.85+rnd.uniform(-.3,.5)),rnd.uniform(.1,.34),rockm,.03,i)
# tallies cut in the stone
tl=flat('tl','#ffe7a0' if OPEN else '#a9bcd6')
for zz in [1.9+.48*i for i in range(7)]:
    for gx in (-1.25,-.55,.15,.85):
        if rnd.random()<.12: continue
        if sk.b.ray_cast(V((gx-.1,-50,zz+.34)),V((0,1,0)))[0] is None or sk.b.ray_cast(V((gx+.45,-50,zz+.34)),V((0,1,0)))[0] is None: continue
        for k in range(4): 
            x=gx+k*.11; sk.line([(x,zz),(x+.01,zz+.13),(x,zz+.26)],.018,tl,.03,False)
        sk.line([(gx-.07,zz+.04),(gx+.16,zz+.13),(gx+.42,zz+.22)],.018,tl,.03,False)
# coils
T=3.15; P=[];n=420; Rr=[]
for i in range(n):
    t=i/(n-1); a=-.45+t*T*2*math.pi; R=3.95-1.6*min(1,t*1.5)**.8
    z=-.5+4.45*t**1.0+.16*math.sin(a+1); P.append((R*math.cos(a),6+R*math.sin(a)*.95,z))
neck=cr([(.1,.75,-.1),(.9,.55,-.42),(1.9,.35,-.5),(2.9,.9,-.5),(3.5,2.4,-.5)],18); P=neck[:-1]+P[6:]
# tail end hangs over the broken lip
e=V(P[-1]); d=(e-V(P[-4])).normalized(); P+= [e+d*.25*k+V((0,0,.05*k-.02*k*k)) for k in range(1,9)]
rf=lambda t:.66*(1-.5*t)*(1 if t<.9 else max(.03,(1-t)/.1)**.7)
o,fr=tube(P,rf,body,.05,30)
sp=flat('sp','#8a1f26' if OPEN else '#2a0a20')
for i in range(20,len(fr)-4,5):
    p,T_,S,U,r=fr[i]; out_=V((p.x,p.y-6,0)).normalized(); up=(U*.9+out_*.35).normalized()
    cone(p+up*r*.9,p+up*r*1.5+T_*r*.45,r*.2,sp,.015,6)
# ground: terrace
N=50; g=[];gf=[]
for j in range(N):
    for i in range(N): 
        x=-12+24*i/(N-1); y=-5+14*j/(N-1); g.append((x,y,-1.12+.0*x))
for j in range(N-1):
    for i in range(N-1): gf.append((j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i))
obj(g,gf,ground,0,False)
def gpoly(pts,m,z=-1.115): return obj([(x,y,z) for x,y in pts],[tuple(range(len(pts)))],m,0,False)
def gell(cx,cy,rx,ry,m,z): gpoly([(cx+rx*math.cos(a*.1309)*(1+.05*math.sin(a*3.1)),cy+ry*math.sin(a*.1309)) for a in range(48)],m,z)
if OPEN:
    for i,(r,c) in enumerate([(7.4,'#a8392f'),(5.9,'#dd6a30'),(4.6,'#f9a040'),(3.3,'#ffcc62'),(2.2,'#ffeaa0')]): gell(0,-.3,r,r*.62,flat('p%d'%i,c),-1.118+.001*i)
else:
    for i,(r,c) in enumerate([(5.5,'#2b3765'),(3.2,'#36447a')]): gell(-.6,-.2,r,r*.5,flat('p%d'%i,c),-1.118+.001*i)
    gell(-.1,-.1,1.7,.55,flat('sh','#141936'),-1.113); gell(2.3,.3,1.5,.5,flat('sh','#141936'),-1.1125)
for i in range(24):
    x=rnd.choice([-1,1])*rnd.uniform(2.3,6.5); y=rnd.uniform(-.6,2.4); r=rnd.uniform(.12,.42)
    rock((x,y,-1.12+r*.3),r,rockm,.02,i+20)
# the face
S=1.38; C=V((-.15,0,S*.93-1.12))
def fn(p):
    b=1.0
    for sx in(-1,1): b+=.10*math.exp(-((p-V((sx*.62,-.62,-.38))).length/.38)**2)
    b+=.07*math.exp(-((p-V((0,-.99,-.12))).length/.11)**2)
    b+=.05*math.exp(-((p-V((0,-.8,-.62))).length/.2)**2)
    b-=.05*max(0,-p.z-.5)
    return b
fo=ball(C,(S*1.06,S*.95,S*.96),face,.035,96,fn); F=Skin(fo); a=lambda x,z:(C.x+x*S,C.z+z*S)
inkm=flat('ik',K if not OPEN else '#2a0c1c'); soft=flat('pt','#a794ae' if not OPEN else '#eda76c'); soft2=flat('pt2','#857398' if not OPEN else '#d9804e')
# hair: cap, two buns that could be ears
def cap(p): return 1.045 if p.z>.1 else .9
def cf(p):
    f=fn(p)*1.055; edge=.56+.02*math.cos(p.x*8)-.42*max(0,abs(p.x)-.45)-3*max(0,p.y+.3)-.16*math.exp(-(p.x/.1)**2)
    return f*(1-.12*max(0,min(1,(edge-p.z)/.07)))
ball(C+V((0,.05,.0)),(S*1.06,S*.97,S*.97),hair,.035,256,cf)
for sx in(-1,1):
    ball(C+V((sx*.84*S,.15,.86*S)),(.37*S,.3*S,.36*S),hair,.035,32)
    tie=flat('tie','#d8402c'); tube([C+V((sx*(.66+.2*math.cos(q)*.55)*S,-.14+.0*q,(.66+.17*math.sin(q)*.9)*S)) for q in [0]]+[C+V((sx*.66*S,-.2,.68*S))],.05,tie)
    F.blob(a(sx*.40,-.02),lambda q:(.30*S*(1+.05*math.cos(2*q)),.25*S),soft,.006)
    F.blob(a(sx*.405,-.02),lambda q:(.235*S,.185*S),soft2,.009)
    F.blob(a(sx*.60,-.36),lambda q:(.17*S,.115*S),flat('ck','#e2707a' if not OPEN else '#ff7a50',.75),.011)
F.blob(a(0,.34),lambda q:(.055*S,.075*S),flat('mk','#c8202c'),.012)
if not OPEN:
    for sx in(-1,1):
        F.line([a(sx*.20,-.05),a(sx*.30,-.115),a(sx*.42,-.13),a(sx*.54,-.09),a(sx*.62,.0)],.036,inkm,.02)
        for dx,dz,l in((.60,.02,.11),(.645,-.05,.10),(.56,.08,.1)): F.line([a(sx*dx,dz),a(sx*(dx+l*.6),dz+.02),a(sx*(dx+l),dz+.055)],.015,inkm,.02)
        for k in range(4): x=.28+.085*k; F.line([a(sx*x,-.13),a(sx*(x+.01),-.165),a(sx*(x+.025),-.2)],.014,inkm,.02)
        F.line([a(sx*.2,.10),a(sx*.34,.055),a(sx*.5,.085)],.012,inkm,.018)
        F.line([a(sx*.17,.24),a(sx*.3,.235),a(sx*.44,.285)],.026,inkm,.018)
    F.blob(a(0,-.49),lambda q:(.105*S,.088*S),flat('lip','#b0505c'),.014); F.blob(a(0,-.495),lambda q:(.078*S,.062*S),flat('mo','#240a1e'),.02)
    F.line([a(-.05,-.63),a(0,-.645),a(.05,-.63)],.012,soft2,.014)
else:
    for sx in(-1,1):
        c=a(sx*.405,.03)
        F.blob(c,lambda q:(.36*S,.37*S),inkm,.02); F.blob(c,lambda q:(.333*S,.343*S),flat('ew','#fffdf0',1,1.0),.03)
        F.blob(c,lambda q:(.27*S,.28*S),flat('i0','#c8401e'),.036); F.blob(c,lambda q:(.252*S,.262*S),flat('i1','#ffb020'),.04)
        F.blob(c,lambda q:(.17+.05*math.cos(14*q))*S,flat('i2','#ffe36a'),.055,10,96)
        F.blob(c,lambda q:.062*S,inkm,.08); F.blob((c[0]-.06*S,c[1]+.08*S),lambda q:.036*S,flat('hl','#ffffff'),.1)
        F.blob((c[0]+.07*S,c[1]-.085*S),lambda q:.02*S,flat('hl','#ffffff'),.1)
        for k in range(5):
            q=math.radians([20,42,64,90,115][k]); F.line([(c[0]+sx*.37*S*math.cos(q),c[1]+.38*S*math.sin(q)),(c[0]+sx*.42*S*math.cos(q),c[1]+.43*S*math.sin(q)),(c[0]+sx*.45*S*math.cos(q-.1),c[1]+.47*S*math.sin(q-.1))],.016,inkm,.02)
    def mo(q): 
        x=math.cos(q);z=math.sin(q); return (.43*S,(.05 if z>0 else .25)*S)
    mc=a(0,-.46)
    F.blob(mc,lambda q:tuple(v+.022*S for v in mo(q)),inkm,.02); F.blob(mc,mo,flat('mo','#7a1020'),.03)
    F.blob((mc[0],mc[1]-.15*S),lambda q:(.17*S,.085*S),flat('tg','#f0604a'),.036)
    tw=flat('tw','#fffbe6')
    for k in range(-4,5): F.blob((mc[0]+k*.083*S,mc[1]+.02*S-.006*k*k*S*-.4),lambda q:(.038*S,.05*S),tw,.04,4,24)
# clouds
for c,w,sd in [((-5.9,4,.5),1.7,1),((6.1,4.4,1.3),1.7,2),((-7.2,9,3.9),1.7,3),((7.0,9,5.0),1.4,4)]: cloud(c,w,cl,.035,sd,line=cll)
# people
pm=mat('pm',[(-1,'#1c1030'),(.3,'#40264a')],L=(.5,-.3,.5),nz=0) if not OPEN else flat('pm','#22081c')
if not OPEN:
    figure((-.16,-1.3,-1.1),.25,pm,0); figure((.17,-1.25,-1.1),.19,pm,0,arms=[(-.6,.15)])
    w=flat('w','#ffd27a'); ball((.06,-1.33,-.99),.032,w,0,12); ball((.06,-1.34,-.99),.07,flat('wg','#ff9a3c',.35),0,16)
    for i,(r,c) in enumerate([(1.0,'#4a4468'),(.72,'#8a5a5a'),(.48,'#d98a4e'),(.28,'#ffcf7a')]): gell(.03,-1.28,r,r*.42,flat('lp%d'%i,c),-1.112+.001*i)
    for x,w_ in((-.16,.05),(.17,.04)): gpoly([(x-.03,-1.3),(x+.03,-1.3),(x+(x-.06)*2.2+w_,-1.55),(x+(x-.06)*2.2-w_,-1.55)],flat('sd','#1c1838'),-1.105)
else:
    sd=flat('sd','#4d1230',.9); pts=[]
    tries=0
    while len(pts)<44 and tries<3000:
        tries+=1; y=rnd.uniform(-2.1,.9); x=rnd.uniform(-4.6,4.6)
        if (x/1.5)**2+((y-.1)/1.15)**2<1 or any((x-p[0])**2+((y-p[1])*1.5)**2<.05 for p in pts): continue
        pts.append((x,y))
    for x,y in pts:
        h=rnd.uniform(.14,.2); d=V((x,y-.9,0)).normalized(); p=V((x,y,0)); q=V((-d.y,d.x,0)); L=h*rnd.uniform(7,10)
        v=[p+q*.03,p-q*.03,p+d*L-q*.085,p+d*L+q*.085]; gpoly([(k.x,k.y) for k in v],sd,-1.108)
        u=rnd.random(); figure((x,y,-1.1),h,pm,0,arms=[(-.45,.45),(.45,.45)] if u<.3 else ([(.5,.3)] if u<.5 else None),lean=rnd.uniform(-.15,.15))
    # rays
    for k in range(-1,7):
        for sx in(-1,1):
            q=math.radians(90-sx*(k*17+6)); L=12; w=math.radians(3.2); c=V((C.x+sx*.405*S,1.0,C.z+.03*S))
            obj([c,c+V((math.cos(q-w)*L,0,math.sin(q-w)*L)),c+V((math.cos(q+w)*L,0,math.sin(q+w)*L))],[(0,1,2)],flat('ry','#ffe08a',.17),0,False)
render(out,(0,-9,1.9),(0,0,1.0),2.95)
