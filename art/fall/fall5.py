import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
SALT=('#9fb0b4','#e6e6dc','#fffdf4')
def go():
    begin('fall5',light=(-.8,-.35,.5),rim=(-.6,-.1,.8)); R=random.Random(21); hz=-.35
    sky(['#6f9492','#93aea6','#bfcab6','#e8dcbc','#f6d3a4'],stops=[0,.14,.28,.4,.5],bands=16); disc(-5.1,.55,.62,28,'#fffbe6')
    poly([(-7.2,hz+.12)]+[(x,hz+.16+.10*math.sin(x*1.3)+.07*math.sin(x*3.1+1)) for x in np.linspace(-7.2,7.2,60)]+[(7.2,hz-.1),(-7.2,hz-.1)],27,'#a9bcb4',0)
    poly([(-7.2,hz),(7.2,hz),(7.2,-4.3),(-7.2,-4.3)],26,'#efece0',0)
    for i in range(7): z0=hz-.02-.5*(i/7)**1.6*3.6; poly([(-7.2,z0),(7.2,z0),(7.2,z0-.03-.05*i),(-7.2,z0-.03-.05*i)],25.9,'#dfe0d6',0)
    # the plates of the salt, smaller and smaller to the edge of the world
    def g(X,Y): k=1/Y; return (X*k,hz-3.95*k)
    pts={}
    for j in range(15):
        Y=.9*1.22**j
        for i in range(-34,35): pts[i,j]=g((i+.5*(j%2)+R.uniform(-.28,.28))*1.5*1.0,Y*R.uniform(.96,1.05))
    for j in range(14):
        w=.045*.80**j+.006
        for i in range(-33,34):
            a=pts[i,j]; 
            if abs(a[0])>8: continue
            for b in(pts[i+1,j],pts[i+(j%2),j+1]):
                if R.random()<.93: line([a,((a[0]+b[0])/2+R.uniform(-.02,.02),(a[1]+b[1])/2),b],25.8,w,'#b3beb9'); line([(a[0],a[1]+w),(b[0],b[1]+w)],25.79,w*.7,'#fffef8')
    SH=veil('#6f8a98',.50)
    def shadow(ps,y=25): poly(ps,y,SH,0)
    # the red stair, going up to nothing
    N=13; o=A(1.75,-.70); S_=A(.31,.045); H=A(0,.235); V=A(.95,-.78); pt=lambda i,h,v:tuple(o+S_*i+H*h+V*v)
    shadow([pt(0,0,1),pt(1,0,1),pt(N,0,1),(7.3,-1.0),(7.3,-1.75),(4.6,-1.72)])
    prof=[pt(0,0,1)]
    for i in range(N): prof+=[pt(i,i+1,1),pt(i+1,i+1,1)]
    poly(prof+[pt(N,0,1)],18,'#5c1419',.035); line([(a+.0,b-.05) for a,b in prof[1:]],17.9,.05,'#a9772e')
    for i in range(1,N): line([pt(i,0,1),pt(i,i,1)],17.95,.02,'#3c0b10')
    poly([pt(N,0,1),pt(N,N,1),pt(N,N,0),pt(N,0,0)],21,'#3c0b10',.03)
    for i in range(N):
        y=19+.05*i; poly([pt(i,i,0),pt(i,i+1,0),pt(i,i+1,1),pt(i,i,1)],y,'#c23a2a',.022); poly([pt(i,i+1,0),pt(i+1,i+1,0),pt(i+1,i+1,1),pt(i,i+1,1)],y-.01,'#ee6a48',.022)
        u0=R.uniform(0,.5)*(i/N); u1=1-R.uniform(.0,.6)*(i/N); e=[pt(i+.98,i+1,u0+(u1-u0)*q) for q in np.linspace(0,1,9)]; f_=[pt(i+R.uniform(.0,.25),i+1-R.uniform(.0,.55),u0+(u1-u0)*q) for q in np.linspace(1,0,12)]; poly(e+f_,y-.02,'#fbf9ee',.014)
    def drift(x0,x1,z,h,y,seed=0):
        q=random.Random(seed); n=max(5,int((x1-x0)/.22)); T_=[(x0+(x1-x0)*i/n,z+h*math.sin(math.pi*i/n)**.6*q.uniform(.45,1.1)) for i in range(n+1)]; B_=[(x1,z),((x0+x1)/2+q.uniform(-.2,.2),z-.3*h),(x0,z)]
        t_=sp(T_,90,False); poly(t_+sp(B_,20,False),y,'#fdfbf0',.022,'#6f8088'); k=[(a,b-.35*(b-z)-.02) for a,b in t_]; poly([p for p in k if p[0]>x0+.25*(x1-x0)]+sp(B_,20,False)[:10],y-.01,'#c9d2d0',0)
    a_=pt(0,0,1); b_=pt(N,0,1); drift(a_[0]-.5,a_[0]+1.7,a_[1]-.10,.36,17,1); drift(a_[0]+1.3,b_[0]-.3,(a_[1]+b_[1])/2-.06,.3,17.1,2); drift(b_[0]-1.3,b_[0]+.9,b_[1]-.06,.5,17.2,3)
    for v,h in((1.06,1.25),(-.06,1.0)): X,Z_=pt(-.4,0,v); tube([(X,17 if v>0 else 22,Z_),(X,17 if v>0 else 22,Z_+h)],[.14,.12],RED,ow=.03,n=4,seg=16); blob((X,16.8 if v>0 else 21.8,Z_+h),(.2,.2,.1),SALT,ow=.02,seg=14); drift(X-.4,X+.4,Z_-.05,.2,16.5 if v>0 else 21.5,7)
    # the chair
    x,z,s=-3.0,-3.05,2.0; shadow([(x-1.2,z-.02),(x+1.3,z-.02),(x+4.9,z+.62),(x+5.3,z+.95),(x+4.4,z+1.0),(x+3.4,z+.85)],24)
    throne(x,z,s,6,red=('#a8a5a2','#e9e6da','#fffdf4'),gold=('#8d8a78','#d9d2b4','#fffbe8'),seat=('#7a2422','#b5483a','#e9b09c'))
    for (a,b,r,h) in((-.47,1.53,.12,.06),(0,1.86,.13,.07),(.47,1.53,.12,.06),(-.3,1.62,.2,.05),(.28,1.62,.22,.05),(-.66,.87,.15,.06),(.66,.87,.15,.06),(-.3,.5,.26,.05),(.25,.52,.3,.07),(.0,.5,.3,.05)): blob((x+a*s,4.9,z+b*s),(r*s,.3,h*s),SALT,ow=.02,seg=18)
    for a in np.linspace(-.6,.6,15):   # hanging from the seat
        l=R.uniform(.05,.2); tube([(x+a*s,5.2,z+.33*s),(x+a*s,5.2,z+(.33-l*.6)*s),(x+a*s,5.2,z+(.33-l)*s)],[.05,.04,.004],SALT,ow=.014,n=6,seg=8)
    drift(x-1.75,x+.3,z-.10,.42,4.6,11); drift(x-.5,x+1.7,z-.14,.5,4.5,12); drift(x-.9,x+.9,z-.2,.2,4.4,13)
    shadow([(x+2.0,z-.55),(x+2.5,z-.55),(x+3.7,z-.34),(x+3.4,z-.28)],24); bowl(x+2.15,z-.6,.62,4,full=False); blob((x+2.15,3.3,z-.6+.38),(.3,.1,.07),SALT,ow=.0,seg=14)
    # somebody went away on foot, and the prints are still wet
    for i in range(34):
        t=i/33; Y=1.02+ (t**1.7)*13; X=-1.1+ .9*t*Y*.55+.9*math.sin(t*3.2)*Y*.2+(.16 if i%2 else -.16); px,pz=g(X*1.0,Y); k=1/Y; a=.2*k; poly([(px+a*1.0*math.cos(q)+.02*k,pz+a*.62*math.sin(q)) for q in np.linspace(0,6.28,16,endpoint=False)],23,'#3f6f74',0); disc(px+a*.5,pz+a*.95,a*.36,22.95,'#3f6f74'); 
    pz=-1.75; pd(.35,pz,.72,12,robe=('#4a0f14','#a82a28','#d8553a'),f=1,ow=.02); umbrella(.25,pz+.98,.5,12.2,tilt=-.12,h=.6); shadow([(.2,pz),(.5,pz),(2.3,pz+.2),(2.1,pz+.27)],24)
    def post(a,m):
        a=glow(a,-5.1,.55,2.6,'#fff0c4',.5); a=dark(a,.22*ss(1.0,4.3,ZZ),'#3f6468'); a=dark(a,.16*ss(-2.6,-4.3,ZZ),'#5a7480'); return vign(a,.28,-.5,-.2)
    finish('fall5',post,grain=.016)
if __name__=='__main__': go()
