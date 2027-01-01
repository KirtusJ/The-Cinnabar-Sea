import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loong import *
reset(light=(-.6,-.5,.6),rim=(.75,-.1,.45)); R=random.Random(5); cam=bpy.context.scene.camera; cam.location[2]=.3; cam.data.ortho_scale=14.6
sky(['#08221f','#0e3a33','#1d5f4c','#49936a','#a9cf8a'],stops=[0,.28,.5,.7,.92],bands=10)
disc(-.3,1.55,2.55,28,'#cfe6a4'); disc(-.3,1.55,2.3,27.9,'#e9f5c4')
for r in (2.95,3.5,4.2,5.0,5.9): line([(-.3+r*math.cos(t),1.55+r*math.sin(t)) for t in np.linspace(0,6.29,100)],27.8,.035,'#6fb083')
cloud(-5.3,2.6,.6,20,'#1d5f4c','#06201c','#7fc092',seed=1); cloud(5.3,1.7,.7,20,'#1d5f4c','#06201c','#7fc092',seed=3)
# sea
for i,(z,c) in enumerate(((-1.7,'#2f7a60'),(-2.2,'#1f5f50'),(-2.8,'#154840'))):
    X=np.linspace(-7.2,7.2,160); poly([(x,z+.16*abs(math.sin(x*1.5+i*1.3))**.6) for x in X]+[(7.2,-5),(-7.2,-5)],14-i,c,.04,'#06201c')
    line([(x,z-.14+.16*abs(math.sin(x*1.5+i*1.3))**.6) for x in X],13.9-i,.03,'#9ad6a0')
ROCK=('#0a211f','#17433c','#3d7a62')
mountain(.9,-4.6,10.5,3.6,5,ROCK,4,ow=.05,rough=.3,peak=2.6); mountain(4.6,-4.6,5,3.2,3,ROCK,6,ow=.05); 
BN=('#4f6a52','#b9c79a','#f6f4d4'); bone=toon(BN,'#ffffe8',grain=.06); far=toon(('#1d443a','#3f7058','#76a27c'),grain=.06); dk='#071815'
CU=('#0d4f4a','#27a08a','#8fe6c0'); cu=toon(CU,'#e6fff0',grain=.1)
# spine: skull end first, then down and round the crag
S=[(.55,0,2.55),(1.2,0,2.6),(1.55,.1,2.0),(1.35,.1,1.35),(1.55,.1,.6),(1.75,.1,-.25),(1.55,.1,-1.1),(2.3,-.3,-1.65),(3.5,-.6,-1.75),(4.5,-.8,-2.3),(5.2,-1,-3.1),(6.2,-1.2,-3.2),(6.7,-1.2,-2.5)]
P,L=spline(S,300); T,U,Q=frames(P,(1,0,.3)); 
def sz(i): t=i/299; return .27*(1 if t<.55 else max(.18,1-(t-.55)/.45*.85))*(1+.2*math.exp(-((t-.42)/.1)**2))
i=0
while i<298:
    r=sz(i); blob(P[i],(r*.8,r*.95,r*.72),bone,ow=.045,seg=14); u=U[i] if U[i][0]>-.2 or i>170 else -U[i]
    if i>170: u=A(0,0,1)-T[i]*T[i][2]
    tube([P[i],P[i]+u*r*1.4,P[i]+u*r*2.3+T[i]*r*.5],[r*.42,r*.3,.01],bone,ow=.035,n=8); i+=max(3,int(r*1.5/L*299))
# ribs
ribs=[]
for k in range(7):
    i=int(np.interp(k,[0,6],[92,150])); p=P[i]; w=(1.5,1.85,2.05,2.1,2.0,1.75,1.35)[k]
    for s,m,dx in ((1,far,-.25),(-1,bone,0)):
        c=[p,p+A(-.45*w+dx,s*.7,.28),p+A(-.95*w+dx,s*.9,.02),p+A(-1.2*w+dx*.6,s*.5,-.45),p+A(-1.14*w,s*.15,-.78)]
        tube(c,[.10,.13,.125,.10,.05],m,ow=.045,n=30); 
        if s<0: ribs.append(spline(c,40)[0])
# pelvis, hind leg folded, fore leg planted
blob((1.5,-.4,-1.15),(.62,.3,.5),bone,ow=.05,rot=(0,.5,0)); blob((1.35,-.68,-1.15),(.2,.1,.2),dk,ow=0)
def lb(a,b,r): a=A(a);b=A(b); tube([a,a+(b-a)*.15,(a+b)/2,b-(b-a)*.15,b],[r*1.5,r*.85,r*.7,r*.85,r*1.4],bone,ow=.045,n=20); blob(a,(r*1.5,)*3,bone,ow=.04,seg=12); blob(b,(r*1.35,)*3,bone,ow=.04,seg=12)
def hand(p,r,dx=-1):
    for q in range(4): a=A(p)+A(dx*(.15+.12*q),-.1*q+.1,-.02-.03*q); b=a+A(dx*(.38-.05*q),-.1,-.12); tube([p,a,b,b+A(dx*.12,0,-.2)],[r,r*.8,r*.6,.01],bone,ow=.035,n=12)
lb((1.4,-.7,-1.2),(-.1,-.9,-1.0),.14); lb((-.1,-.9,-1.0),(.75,-.95,-2.05),.12); hand((.7,-1.0,-2.1),.1)
lb((1.0,-.9,.35),(-.75,-1.05,-.6),.13) ; lb((-.75,-1.05,-.6),(-1.25,-1.1,-1.75),.115); hand((-1.25,-1.15,-1.8),.1)
# skull
hs=1.06; hd=nrm(A(-1,-.3,-.10)); hu=nrm(A(0,0,1)-hd*hd[2]); hy=np.cross(hu,hd); O=A(.35,-.5,2.3)
H=lambda x,y=None,z=None: O+hs*((x[0] if y is None else x)*hd+(x[1] if y is None else y)*hy+(x[2] if y is None else z)*hu)
ax=(hd,hy,hu); pm=lambda l:[((c[0],s*c[1],c[2]),r,p) for c,r,p in l for s in((1,-1) if c[1] else (1,))]
sculpt(pm([((-.3,0,.42),(.66,.5,.46),0),((.55,0,.38),(.7,.3,.26),-8),((1.25,0,.24),(.8,.3,.2),-4),((1.95,0,.24),(.3,.28,.2),0),((.45,.3,.70),(.42,.13,.12),-10),((.35,.42,.1),(.62,.1,.1),6),((-.25,.42,.2),(.25,.14,.3),0),((1.2,.24,.06),(.95,.1,.1),2)]),H,ax,hs,bone,.05,.035)
an=math.radians(20); c_,s_=math.cos(an),math.sin(an); J=lambda x,y=None,z=None:(lambda x,y,z:H(-.25+(x+.25)*c_+(z+.1)*s_,y,-.1-(x+.25)*s_+(z+.1)*c_))(*(x if y is None else (x,y,z)))
sculpt(pm([((.85,.2,-.22),(1.0,.1,.1),2),((1.7,0,-.18),(.3,.26,.13),8),((-.1,.38,-.05),(.28,.1,.3),-20)]),J,ax,hs,bone,.05,.035)
blob(H(.42,.36,.44),(.30*hs,.16*hs,.24*hs),dk,ow=.03); blob(H(.44,.52,.42),(.055*hs,)*3,'#c8ffb0',ow=0); blob(H(1.95,.25,.3),(.13*hs,.06*hs,.07*hs),dk,ow=0); blob(H(-.28,.5,.38),(.17*hs,.06*hs,.11*hs),dk,ow=0)
for x,l in ((2.0,.42),(1.75,.2),(1.52,.26),(1.3,.2),(1.08,.27),(.86,.2),(.64,.24)):
    for s in (-1,1): tube([H(x,s*.27,.05),H(x-.02,s*.29,.05-l*.55),H(x-.1,s*.27,.03-l)],[.08*hs,.06*hs,.004],bone,ow=.028,n=8)
for x,l in ((1.85,.36),(1.55,.18),(1.28,.22),(1.0,.18),(.75,.2)):
    for s in (-1,1): tube([J(x,s*.22,-.16),J(x,s*.23,-.16+l*.5),J(x-.07,s*.22,-.14+l)],[.07*hs,.05*hs,.004],bone,ow=.028,n=8)
hm=toon(('#3a5a3c','#9aa868','#e8e6b0'),'#ffffe8',grain=.1)
for s,o in ((-1,.35),(1,0)):   # curly horns
    c=[]; 
    for t in np.linspace(0,1,26): a=-1.9+t*7.2; r=.56*(1-t)**.8+.05; c.append(H(-.95-o-.0+r*math.cos(a)*-1,s*(.38+.25*t),1.02+r*math.sin(a)))
    tube([H(-.35,s*.3,.72)]+c[2:],[.2*hs,.18*hs,.15*hs,.11*hs,.05*hs,.02],hm,ow=.045,n=90)
# copper plates, nailed
def plate(p,s,ang):
    p=A(p); ca,sa=math.cos(ang),math.sin(ang); pts=[]
    for x,z in [(-.5,.5),(.5,.5),(.56,.0),(.34,-.42),(0,-.66),(-.34,-.42),(-.56,.0)]: pts.append((p[0]+s*(x*ca-z*sa),p[2]+s*(x*sa+z*ca)))
    y=p[1]-.25; poly(pts,y,CUF[R.randrange(3)],.04); q=[(p[0]+(a-p[0])*.72+.0,p[2]+(b-p[2])*.72) for a,b in pts]; line(q+[q[0]],y-.02,.022,'#0d4f4a')
    line([(p[0]+s*(x*ca-z*sa),p[2]+s*(x*sa+z*ca)) for x,z in ((-.1,.3),(-.14,0),(-.1,-.35))],y-.02,.05,'#b9f5d6',True)
    for x in(-.34,.34): z=.36; disc(p[0]+s*(x*ca-z*sa),p[2]+s*(x*sa+z*ca),.045,y-.03,'#d98a4a',.015)
CUF=['#27a08a','#3bb899','#1c8474']
for k,ts in enumerate(((8,),(6,13),(9,17),(6,14),(10,18),(7,),(6,12))):
    for t in ts:
        if R.random()<.9: plate(ribs[k][t],R.uniform(.42,.54),R.uniform(-.25,.35))
for i,s in ((30,.46),(44,.5),(58,.5),(73,.52),(190,.5),(206,.46),(222,.42),(240,.36)): plate(P[i]+A(0,-.35,0),s,R.uniform(-.4,.4)-.3)
plate(H(-.42,.62,.62),.42,.2)
# the gull leaving between the ribs
y=-.72; gx,gz=-.12,.2; w='#ffffff'
poly([(gx-.62,gz+.02),(gx-.42,gz+.12),(gx-.1,gz+.12),(gx+.45,gz-.04),(gx+.62,gz-.14),(gx+.1,gz-.12),(gx-.35,gz-.06)],y,w,.04)
poly([(gx-.2,gz+.1),(gx-.38,gz+.55),(gx-.15,gz+.95),(gx+.35,gz+1.15),(gx+.1,gz+.7),(gx+.12,gz+.1)],y-.02,w,.04); poly([(gx-.15,gz+.95),(gx+.35,gz+1.15),(gx+.18,gz+.85)],y-.03,'#1a2c2a',.0)
poly([(gx-.15,gz+.05),(gx-.75,gz-.3),(gx-1.3,gz-.28),(gx-1.75,gz-.55),(gx-1.1,gz-.62),(gx-.4,gz-.4),(gx+.15,gz-.05)],y-.04,w,.04); poly([(gx-1.3,gz-.3),(gx-1.75,gz-.55),(gx-1.25,gz-.58)],y-.05,'#1a2c2a',0)
poly([(gx-.6,gz+.07),(gx-.8,gz-.02),(gx-.6,gz-.01)],y-.05,'#f0a03c',.02); disc(gx-.48,gz+.05,.025,y-.06,'#0a1514')
# puppet threads, going north
for q,tx in ((J(1.9,.1,-.1),-1.9),(J(1.4,.25,-.15),-1.5),(J(.8,.28,-.15),-1.15),(H(2.1,.1,.3),-2.05),(J(.3,.3,-.1),-.8)):
    line([(q[0],q[2]),(tx,5)],-3.2,.02,'#86c293'); disc(q[0],q[2],.045,-3.25,'#f4ffd8',.01)
# shrine ledge, candles, offerings, pilgrims
fr=toon(('#071a18','#0f322d','#28584a'),grain=.1)
for x,r in ((-6,2.4),(-3.2,2.2),(-.4,2.4),(2.4,2.2),(5.3,2.3)): blob((x,-2.5,-4.45),(r,.9,1.05),fr,ow=.05)
def candle(x,z,h,y=-4):
    for r,c in ((.34,'#2c6a4c'),(.2,'#7fae5a')): disc(x,z+h+.12,r,y+.6,c)
    poly([(x-.055,z),(x+.055,z),(x+.05,z+h),(x-.05,z+h)],y,'#f4e8b8',.025); poly([(x-.05,z+h+.02),(x,z+h+.26),(x+.05,z+h+.02)],y-.02,'#ffc24a',.0)
for x in (-1.9,-1.55,-1.15,-.75,-.3,.15,.5,1.55,1.95,2.35,2.9): candle(x,-3.35+R.uniform(-.08,.06),R.uniform(.16,.5))
def bowl(x,z,c='#c8502f'):
    poly([(x-.2,z+.14),(x+.2,z+.14),(x+.1,z-.05),(x-.1,z-.05)],-4.3,c,.03)
    for a,b in((-.09,.2),(.09,.2),(0,.31)): disc(x+a,z+b,.09,-4.25,'#f0a03c',.025)
bowl(-1.35,-3.55); bowl(-.05,-3.6,'#27a08a'); bowl(1.0,-3.5)
def bow(x,z,s,c,dr):
    X=lambda u:x+dr*u*s; y=-4.5
    poly([(X(-.5),z),(X(-.55),z+.3*s),(X(-.3),z+.52*s),(X(.05),z+.42*s),(X(.35),z+.2*s),(X(.62),z+.06*s),(X(.62),z)],y,c,.035)
    for e in(-.13,.13): disc(X(.44+e),z+.47*s,.085*s,y-.02,'#14181a',.01)
    disc(X(.46),z+.26*s,.225*s,y-.03,'#f6ead2',.03)
    for e in (.0,.16): poly([(X(.46+e)+.055*s*math.cos(t)*1.1,z+.17*s+.075*s*math.sin(t)) for t in np.linspace(0,6.1,16)],y-.05,'#14181a',0)
    poly([(X(.2),z+.13*s),(X(.5),z+.05*s),(X(.95),z+.05*s),(X(.98),z-.03*s),(X(.2),z-.03*s)],y-.06,'#14181a',.02)
for x,z,s,c,dr in ((-2.7,-3.62,.72,'#b3382b',1),(-3.6,-3.5,.68,'#d08a34',1),(-4.5,-3.66,.74,'#7a2c3a',1),(-5.5,-3.6,.7,'#b3382b',1),(3.6,-3.6,.72,'#d08a34',-1),(4.5,-3.55,.7,'#b3382b',-1),(5.5,-3.62,.72,'#7a2c3a',-1)): bow(x,z-.1,s*1.3,c,dr)
render('qiu',bgra=True)
