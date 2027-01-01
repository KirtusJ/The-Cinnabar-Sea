import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
def go(post_extra=None):
    begin('fall2',light=(-.3,-.5,.8),rim=(.7,-.1,.6)); R=random.Random(5)
    sky(['#0f1a24','#1f3a40','#52766c','#c9a25c','#f3cf8a'],stops=[0,.12,.24,.36,.47],bands=8); disc(1.55,3.0,.62,28,'#fdf3d2')
    N=22; zt=1.55; zb=-4.3; e=lambda t:(zb+(zt-zb)*(1-(1-t)**1.55), 7.4-5.0*(1-(1-t)**1.45))   # step edges: height and half width, t 0..1 upward
    poly([(-7,-4.3),(7,-4.3),(7,1.2),(2.3,1.62),(-2.3,1.62),(-7,1.2)],20,'#1b0e12',0)
    for s in(-1,1):   # terraces beside the stair, with their roofs
        for k,(t,d) in enumerate(((.16,3.0),(.36,2.5),(.58,2.0),(.78,1.6))):
            z,w=e(t); poly([(s*w,z-1.5),(s*9,z-1.5),(s*9,z+.28),(s*w,z+.28)],19-k*-.15,('#3a1a1c','#44201f','#4f2722','#5b2f26')[k],.03); line([(s*w,z+.3),(s*9,z+.3)],18.9,.07,'#a9772e')
            roof(s*(w+d*.62+.25),z+.62,d*.5,.62-.06*k,18.5-k*-.1)
    for i in range(N):
        z0,w0=e(i/N); z1,w1=e((i+1)/N); zm=z0+(z1-z0)*.52; y=15-i*-.05
        poly([(-w0,z0),(w0,z0),(w0,zm),(-w0,zm)],y,'#7a1a1a',.018); poly([(-w0,zm),(w0,zm),(w1,z1),(-w1,z1)],y,'#cf4430' if i%2 else '#c43d2b',.018); line([(-w0,zm),(w0,zm)],y-.05,.022,'#f2a05a')
    z,w=e(1); roof(0,2.15,2.0,.95,16.4,th=.42); roof(0,3.12,1.25,.62,16.2,th=.2); poly([(-.32,1.5),(.32,1.5),(.32,2.1),(-.32,2.1)],16.0,'#0a0508',.02)
    for s in(-1,1):   # balustrade
        rail=[(s*(e(t)[1]+.02),e(t)[0]+.34*(1-.62*t)) for t in np.linspace(0,1,30)]; line(rail,11,.1,'#8a1f1d'); line([(a,b+.05) for a,b in rail],10.9,.035,'#e9a04c')
    lamps=[]
    for t in(.06,.2,.34,.48,.62,.76,.9):
        z,w=e(t); k=1-.62*t
        for s in(-1,1): x=s*(w+.02); tube([(x,10,z),(x,10,z+.95*k)],[.07*k,.06*k],RED,ow=.025,n=4); lantern(x,z+1.2*k,.62*k,9.8); lamps.append((x,z+1.2*k,k))
    # the water, going up: a tongue on the steps with fingers at its head
    L=[(-7.5,-.75),(-6.3,-.95),(-5.2,-.55),(-4.3,-.6),(-3.5,-.1),(-3.0,-.2)]; F=[(-2.75,.35),(-2.5,.62),(-2.38,.38),(-2.42,.2),(-2.1,.1),(-1.75,.55),(-1.35,.98),(-1.08,.8),(-1.2,.52),(-.85,.4),(-.45,.9),(.05,1.42),(.42,1.2),(.3,.86),(.62,.55),(1.0,.8),(1.42,1.02),(1.62,.72),(1.5,.45),(1.85,.15),(2.3,.5),(2.62,.5),(2.66,.2)]; Rr=[(3.1,-.25),(3.9,-.15),(4.8,-.7),(5.8,-.5),(6.6,-.95),(7.5,-.8)]
    S=sp(L+F+Rr,420,False); line(S,7.5,.085,'#f4f6e6'); line([(a*.985,b-.13) for a,b in S],7.5,.035,'#9fcdbb'); line([(a*.97,b-.25) for a,b in S],7.5,.02,'#6fa89c')
    lvl=lambda x:np.interp(x,[p[0] for p in S],[p[1] for p in S])
    for q in range(17):   # lines of the current, all leading up the stair
        u=-1+2*(q+.5)/17; l0=R.uniform(.0,.35); l1=R.uniform(.55,.93); pts=[]
        for t in np.linspace(l0,l1,26): z,w=e(t*.95); pts.append((u*w*.93+.22*math.sin(t*9+q*1.7)*(1-.5*t),z))
        pts=[p for p in pts if p[1]<lvl(p[0])-.2]
        if len(pts)>3: line(pts,7.3,R.uniform(.018,.045),R.choice(['#8fc4b4','#5f9a90','#cfe6d4']),True)
    for a,b in((-2.45,.62),(-1.15,.98),(.3,1.42),(1.55,1.02),(2.6,.5)):   # curls and thrown drops
        spiral(a-.13,b-.2,.12,7.2,.035,'#eef4e2',turns=1.3)
        for _ in range(4): disc(a+R.uniform(-.22,.22),b+R.uniform(.08,.4),R.uniform(.02,.045),7.1,'#eef4e2',.012)
    lit=lamps
    pd(-.95,1.45,.52,6,f=1,ow=.018); pd(.95,1.45,.52,6,f=-1,robe=('#16343a','#2f6a6c','#6aa79a'),ow=.018)
    def post(a,m):
        lv=np.interp(XX[0],[p[0] for p in sorted(S)],[p[1] for p in sorted(S)])[None,:]-ZZ; u=ss(-.01,.03,lv); pale=ss(.62,.8,a.min(2))
        L_=a@A(.3,.5,.2); dp=np.clip(lv/3.5,0,1); t_=hexc('#2f8f8a')*(1-dp)[:,:,None]+hexc('#0c3a48')*dp[:,:,None]; w=a*A(.12,.42,.46)+(np.minimum(L_,.55)[:,:,None]*.75+.26)*t_*1.05; near=sum(np.exp(-((XX-x)**2+(ZZ-z)**2)/(.40*k_)**2) for x,z,k_ in lit); lam=ss(.3,.6,near)*ss(.66,.8,a[:,:,0])*ss(.36,.44,a[:,:,1])*ss(.15,.35,a[:,:,0]-a[:,:,2]); k=(u*(1-pale)*(1-.85*lam))[:,:,None]; a=a*(1-k)+w*k
        for q in range(3): a=screen(a,'#9fd6c4',u*.16*ss(.06,.0,np.abs(nz(.5,1.3,20+q)))*ss(3.5,.3,lv))
        for x,z,k in lit:
            uw=z<lvl(x)-.05; a=glow(a,x,z,.95*k,'#c8501c',.5*uw); a=glow(a,x,z,.95*k if uw else .6*k,'#ff7a24' if uw else '#ffb45a',.4 if uw else .45)
            if uw: a=glow(a,x,z,.2*k,'#ffc070',.5)
        a=glow(a,1.55,3.0,1.5,'#ffe9b0',.35); return vign(a,.55,0,.2)
    finish('fall2',post)
if __name__=='__main__': go()
