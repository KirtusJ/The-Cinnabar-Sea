import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from loong import *
reset(light=(-.55,-.45,.75),rim=(.7,-.1,.7)); R=random.Random(8)
sky(['#b8473a','#e0763f','#f2a655','#fbd58a','#fff0c0'],stops=[0,.25,.45,.65,.85],bands=9)
disc(-3.6,1.5,1.75,28,'#fff3cc'); 
for r in (2.1,2.5,3.0,3.6,4.3): line([(-3.6+r*math.cos(t),1.5+r*math.sin(t)) for t in np.linspace(0,6.29,90)],27.9,.035,'#ffe6a8')
mountain(-5.2,-4.3,7,4.2,24,('#9c4a44','#c46a4c','#e39a5e'),3,ow=.03,ink='#8a3c3c'); mountain(4.6,-4.3,9,6.4,22,('#7d3c42','#a8553f','#d98a50'),5,ow=.03,ink='#6b2c36')
cloud(5.2,2.9,.62,20,'#f7c274','#8a3c36','#fff0c0',seed=2); cloud(-5.6,3.2,.5,20,'#f7c274','#8a3c36','#fff0c0',seed=4)
GRN=('#24403a','#4d7146','#94a552')
mountain(1.2,-4.4,11,5.2,7,GRN,9,ow=.05,rough=.25)
pts=[(-2.5,-3,-1.0),(-1.5,-2.7,-1.75),(.3,-2.5,-2.15),(2.6,-2.0,-1.9),(3.9,.3,-1.1),(2.2,2.6,-.5),(-.6,2.5,-.2),(-1.7,.7,.0),(-.4,-1.2,.2),(1.5,-.9,.55),(2.3,.8,1.2),(.9,1.9,1.6),(-.1,.6,1.95),(.9,-.6,2.15),(2.3,-.9,1.9),(3.6,-1.6,.9),(4.5,-2.3,-.6),(5.3,-2.7,-2.1),(6.2,-2.8,-2.75),(6.75,-2.8,-2.3)]
C=dict(body=('#7a3a12','#d9922a','#f9c84a'),rim='#fff0b0',edge='#4a2210',belly=('#b56a30','#f6cf86','#fff2cc'),fin=('#3a5a3c','#7a9a4c','#c0c468'),mane=('#2c4a3c','#5d8448','#a6b65c'),
 horn=('#5a3a20','#a8763c','#e6c27a'),eye='#fffbe8',pupil='#2a140c',tooth=('#e6c890','#fff2d0','#fffaf0'),whisker=('#c08a3a','#ffe08a','#fff6cc'))
d=loong(pts,radius=.98,colors=C,head_dir=(-1,-.42,.12),head_scale=1.32,jaw=4,brow=False,fins=False,profile=lambda t:(.8+.2*min(1,t/.1))*(1 if t<.42 else max(.05,1-.95*((t-.42)/.58)**.9)),
 whisk=[(1.95,.42,.2),(2.4,.9,.0),(2.5,1.2,-.5),(2.1,1.3,-.85),(1.3,1.3,-.95),(.5,1.3,-.85)])
tm=toon(C['tooth'],grain=.02)
for o in list(bpy.data.objects):
    if o.type=='MESH' and len(o.data.materials) and o.data.materials[0]==tm: bpy.data.objects.remove(o)
H=d['head'];hs=d['hs'];hd,hy,hu=d['axes']
# the anxious eye
e=A(.45,.46,.52);k=nrm(A(.25,.95,.05)); blob(H(e+k*.0),(.36*hs,.3*hs,.36*hs),'#4a2210',ow=.03); blob(H(e+k*.08),(.315*hs,.28*hs,.315*hs),'#fffbe8',ow=0)
g=nrm(k+hd*0+A(.12,0,.40)); blob(H(e+k*.08+g*.17),(.2*hs,.16*hs,.2*hs),'#8a4a1a',ow=0); blob(H(e+k*.09+g*.22),(.165*hs,.14*hs,.165*hs),'#d98a2a',ow=0); blob(H(e+k*.1+g*.27),(.11*hs,.11*hs,.11*hs),'#2a140c',ow=0)
blob(H(e+k*.1+g*.40+A(.07,0,.07)),(.045*hs,)*3,'#ffffff',ow=0); blob(H(e+k*.1+g*.40+A(-.06,0,-.06)),(.024*hs,)*3,'#ffffff',ow=0)
sk=toon(C['body'],C['rim'],grain=.1)
tube([H(e+k*.25+A(.42,0,.38)),H(e+k*.3+A(.1,0,.42)),H(e+k*.22+A(-.38,0,.16))],[.1*hs,.12*hs,.05*hs],toon(C['mane']),ow=.04)   # brow lifted in worry
tube([H(e+k*.25+A(.3,0,-.2)),H(e+k*.28+A(0,0,-.32)),H(e+k*.22+A(-.3,0,-.16))],[.03*hs,.06*hs,.03*hs],sk,ow=.03)
def at(f): i=int(f*599); return d['P'][i],d['T'][i],d['U'][i],d['R'][i]
def top(f,a=0):  # point on the back, a degrees toward the viewer
    p,t,u,r=at(f); s=np.cross(t,u); s=s if s[1]<0 else -s; q=math.radians(a); n=math.cos(q)*u+math.sin(q)*s; return p+n*r*1.05,n,t
ng=toon(GRN,grain=.1);pg=toon(('#16322e','#2f5c40','#78984a'),grain=.08);bk=toon(('#3a1c14','#7a4426','#b06a34'))
def pine(p,s):
    p=A(p); ln=R.uniform(-.25,.25); q=p+A(ln*s,0,s); tube([p-A(0,0,.1),p+A(ln*s*.1,0,s*.5),q],[.06*s+.015,.05*s,.02],bk,ow=.025,n=10)
    for i in range(3): w=s*(.5-.11*i); blob(p+(q-p)*(.5+.27*i)+A(R.uniform(-.1,.1)*s,-.05*i,0),(w,w*.6,w*.3),pg,ow=.03,seg=14)
def house(p,s,y=0):
    p=A(p)+A(0,y,0); x,yy,z=p
    poly([(x-.42*s,z-.1),(x+.42*s,z-.1),(x+.42*s,z+.45*s),(x-.42*s,z+.45*s)],yy,'#fbe6b8',.03); poly([(x-.1*s,z-.08),(x+.1*s,z-.08),(x+.1*s,z+.28*s),(x-.1*s,z+.28*s)],yy-.02,'#7a2c20',.0)
    poly([(x-.72*s,z+.42*s),(x-.5*s,z+.5*s),(x-.3*s,z+.82*s),(x+.3*s,z+.82*s),(x+.5*s,z+.5*s),(x+.72*s,z+.42*s)],yy-.05,'#b33a2a',.035)
# moss patches and trees along the back
n=0
for f in np.linspace(.05,.80,64):
    p,n_,t=top(f,R.uniform(-15,38)); 
    if n_[2]<.3: continue
    r=at(f)[3]; blob(p-n_*.1*r,(r*R.uniform(.35,.6),r*.35,r*.16),ng,ow=.03,seg=14)
    if R.random()<.62: pine(top(f,R.uniform(-20,12))[0],R.uniform(.45,.85)*(.55+.5*r))
# the road: pale ribbon over the front coils, with steps
for a,b,ang in ((.055,.235,42),(.43,.55,40),(.66,.76,35)):
    F=np.linspace(a,b,60); v=[]
    for f in F:
        for da in(-8,8): q,n_,t=top(f,ang+da); v.append(q+n_*.035)
    mk(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(59)],'#fff0c4',False)
    for da in(-9,9): tube([top(f,ang+da)[0]+top(f,ang+da)[1]*.04 for f in F[::4]],[.022,.022],INK,ow=0,n=50,seg=5)
    for f in np.linspace(a,b,int((b-a)*260)): tube([top(f,ang-7)[0]+top(f,ang-7)[1]*.05,top(f,ang+7)[0]+top(f,ang+7)[1]*.05],[.015,.015],'#a8643a',ow=0,n=4,seg=5)
for f,a,s in ((.11,18,.72),(.15,14,.9),(.19,20,.7),(.455,15,.75),(.495,15,.95),(.535,15,.65),(.69,10,.6)): house(top(f,a)[0],s,-.35)
# walkers on the road
for f,c in ((.085,'#b3242b'),(.13,'#2c5a66'),(.47,'#b3242b')): q=top(f,42)[0]; panda(q[0],q[2],.34,q[1]-.3,c)
# children on the tail slide
for i,f in enumerate((.785,.825,.865,.90)):
    q,n_,t=top(f,15); x,z=q[0],q[2]+.0; y=-4.2; s=.5; c=('#c22f2a','#2c6a72','#8a3a6a','#c22f2a')[i]
    panda(x+.04,z-.02,s,y,c); line([(x-.1,z+.3),(x-.28,z+.55)],y-.05,.06,c); line([(x+.14,z+.3),(x+.34,z+.52)],y-.05,.06,c); line([(x,z+.02),(x+.3,z-.14)],y-.05,.09,'#1a1418')
for x,c,f in ((4.3,'#2c6a72',1),(3.75,'#c22f2a',1)): panda(x,-3.55,.5,-4.5,c,face=f)
# foreground meadow
fg=toon(('#1c3430','#3a5f3e','#6f8c48'),grain=.1)
for x,r in ((-6.5,2.2),(-3.6,2.3),(-.6,2.4),(2.4,2.3),(5.4,2.5)): blob((x,-3.2 if x<4 else -2.2,-4.55),(r,1,1.0+.1*(x%2)),fg,ow=.05)
for x in(-6.5,-5.9,-.3,1.9,2.6): pine((x,-4.6,-3.75),R.uniform(.6,.95))
render('pan',bgra=True)
