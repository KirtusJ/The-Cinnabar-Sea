import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gong import *
def go():
    begin('fall1',light=(-.65,-.5,.6),rim=(.5,-.1,.8))
    hall(door=False); zb=pr(0,12,0)[1]; wl(zb); w=water([(-7,zb+.02),(7,zb+.02),(7,-4.3),(-7,-4.3)],18.2); wl(zb)
    pillars(rows=(11.2,7.2)); x,z=dais(X=1.9,Y=10.4,w=2.3); throne(x,z,1.7,9); wl(-3.0)
    # from the face, back and up over the chair, round the right pillar, across behind, round the left one, down into the water
    coil([(.9,1.0,-1.7),(2.2,.6,-2.5),(4.2,1.2,-2.5),(5.5,4.5,-1.1),(5.1,10,.9),(3.6,13,2.3),(1.3,13.6,2.6),(-1.2,13.3,1.7),(-2.9,13,.5),(-4.9,11.5,.2),(-6.5,8.2,1.0),(-6.2,6.2,2.4),(-4.8,6.2,3.15),(-3.5,8.0,2.7),(-2.9,8.6,1.0),(-2.75,8,-1.2),(-2.5,8,-3.3)],.84,belly_from=150); cut(-3.0)
    coil([(.9,5.5,-1.35),(1.7,5,-1.02),(3.0,5,-.95),(3.65,6,-.6),(2.9,7.4,-.15),(1.6,7,-.1),(1.1,6,-.4)],.44,end=.7,tip=.4,ow=.04)   # the coil that fills the seat
    wl(-3.3); face(-.75,-1.45,1.55,y=-3.2,f=-1,rot=.10,look=(-.55,-.3),lid=.36,fall=1.9,sweep=1.0,below=False)
    zp=-3.3; xp=-4.75; wl(zp); pd(xp,zp,1.75,-3.5,robe=('#16343a','#2f6a6c','#6aa79a'),f=1,arm=(xp+.55,zp+.85)); umbrella(xp-.28,zp+2.3,1.15,-3.0,tilt=-.10,h=1.5)
    tube([(xp+.42,-4.5,zp+.74),(xp+.95,-4.5,zp+.88)],[.2,.2],('#8a7a50','#e0cf9c','#fff3cc'),ow=.03,n=4,seg=4,flat=.35)   # the ledger
    line([(xp+.62,zp+.98),(xp+.86,zp+1.42)],-4.8,.05,'#3a1a12'); wl(-3.62); bowl(-3.12,-3.62,.85,-3.8)
    wl(None)
    for i in range(8): z0=-3.2-.1*i; line(sp([(.2+.2*i,z0),(1.5+.2*i,z0-.12),(2.9+.3*i,z0+.05),(4.6+.25*i,z0-.08)],40,False),-4,.08,HAIR[1+(i%3==0)],True)
    for X,Z,r in((xp,zp,.8),(xp,zp,1.15),(-3.05,-3.6,.55),(-3.05,-3.6,.85),(-.5,-3.2,1.75)): line([(X+r*math.cos(t),Z+r*.16*math.sin(t)) for t in np.linspace(math.pi*.96,2*math.pi*1.02,60)],-3.1,.024,'#a9d3c2',True)
    def post(a,m):
        a=np.clip(a*1.12,0,1)
        d=np.hypot((XX+1.6)*.7,(ZZ+1.5)); a=dark(a,.55*ss(1.6,5.5,d),'#04090b')
        a=shaft(a,(-4.6,4.4),(-2.4,-3.1),.5,1.9,'#cfe8d2',.30,.35,.2); a=glow(a,-4.3,-1.7,1.5,'#ffb070',.16); a=glow(a,-3.05,-3.1,.7,'#e6f4dc',.42); a=glow(a,2.5,.3,1.9,'#e8a04a',.2); return vign(a,.45,-.5,-.6)
    finish('fall1',post,tint='#07161a',mix=.35,rip=.1,top=zb,lamt=.35)
if __name__=='__main__': go()
