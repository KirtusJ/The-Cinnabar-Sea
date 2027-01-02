import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gong import *
def go():
    begin('fall3',light=(-.3,-.55,.75),rim=(.6,-.1,.7)); R=random.Random(11)
    sky(['#0c1a22','#163139','#2f5a58','#87a88c','#e8cf96'],stops=[0,.1,.2,.28,.36],bands=14); disc(-3.2,2.95,.55,28,'#fdf3d2')
    zb=lambda x:.95-.034*x*x; zt=lambda x:2.15+.040*x*x
    wl(.9); water([(x,zb(x)+.03) for x in np.linspace(-7.2,7.2,40)]+[(7.2,-4.3),(-7.2,-4.3)],24)
    # the standing wall: level on top, calm, with a door in it
    E=np.linspace(-7.2,7.2,61); DX=3.25
    for i in range(60):
        x0,x1=E[i],E[i+1]; xm=(x0+x1)/2; wl(zb(xm)); k=abs(xm)/7.2; c=['#1f5a5c','#26686a','#2c7472','#1b4f54'][(i*7)%4]
        poly([(x0,zb(x0)),(x1,zb(x1)),(x1,zt(x1)),(x0,zt(x0))],23,c,0); h=zt(xm)-zb(xm)
        poly([(x0,zt(x0)-h*.22),(x1,zt(x1)-h*.22),(x1,zt(x1)),(x0,zt(x0))],22.9,'#5fa79a',0); poly([(x0,zt(x0)-h*.09),(x1,zt(x1)-h*.09),(x1,zt(x1)),(x0,zt(x0))],22.8,'#b5dcc8',0)
        line([(xm,zb(xm)+h*R.uniform(.0,.2)),(xm+.02,zb(xm)+h*R.uniform(.5,.95))],22.7,R.uniform(.015,.04),R.choice(['#8fcbb8','#4f958e','#123e46']))
    wl(.9); line([(x,zt(x)) for x in E],22.5,.06,'#f6f8ea'); line([(x,zb(x)) for x in E],22.5,.03,'#cfe6d4')
    wl(.62); D=[(DX-.48,.55),(DX-.48,1.6),(DX-.4,1.85),(DX,2.02),(DX+.4,1.85),(DX+.48,1.6),(DX+.48,.55)]; poly(D,22.2,'#f8e4ae',.07,'#e9f3df'); poly([(DX-.48,.55),(DX-.48,.95),(DX+.48,.95),(DX+.48,.55)],22.1,'#c9b070',0)
    # the city: roofs as islands, lamps left burning beneath
    lamps=[]
    def isle(x,z,w,y,c=('#4a1014','#93231f','#c8452c'),wall=False):
        wl(z); roof(x,z+(.34*w if wall else .0),w,w*.62,y,rc=c,wall=wall,ow=.025,th=.36)
        for e in(-.55,0,.55): lamps.append((x+e*w,z-.24*w-.1,w*.3))
    wl(.2); # the palace, on what is left of its stair
    for i in range(6): W=2.1-.12*i; poly([(-1.6-W,.0+.09*i),(-1.6+W,.0+.09*i),(-1.6+W-.06,.09+.09*i),(-1.6-W+.06,.09+.09*i)],17-.05*i,'#d0482f' if i%2 else '#8a1f1d',.015)
    wl(.0); roof(-1.6,1.02,1.55,.78,16,th=.4); roof(-1.6,1.84,.98,.5,15.9,th=.2)
    for x,z,w,y in((-5.9,-.0,.62,15),(-4.5,.18,.5,15.5),(1.1,.12,.55,15.5),(5.6,-.05,.6,15),(-5.5,-1.15,.95,12),(.35,-.62,.66,13),(5.75,-1.25,.95,12),(-3.3,-1.0,.72,12.6),(-6.1,-2.95,1.35,8),(5.3,-3.05,1.45,8)): isle(x,z,w,y)
    # where he comes up for a moment: three arches between the roofs
    for (xa,xb,z,h,r,y) in((-4.9,-1.6,-2.35,1.35,.44,10),(-.3,1.8,-1.55,.85,.32,12),(3.7,5.0,-.55,.55,.2,14)):
        wl(z); coil([(xa,y+.3,z-.7),(xa+(xb-xa)*.1,y,z+h*.35),(xa+(xb-xa)*.5,y-.2,z+h),(xa+(xb-xa)*.9,y,z+h*.35),(xb,y+.3,z-.7)],r,end=2,ow=.03,ups=[(-1,-.35,0),(-.85,-.35,.6),(0,-.35,1),(.85,-.35,.6),(1,-.35,0)],belly_from=125); 
        cut(z)
        for X in(xa+.05*(xb-xa),xb-.05*(xb-xa)):
            for k in(1.3,1.9): line([(X+r*k*math.cos(t),z+r*k*.24*math.sin(t)) for t in np.linspace(math.pi*.97,2*math.pi*1.01,40)],y-.9,.022,'#bfe0d0',True)
    # tribute, in line, from the door
    cols=(('#c9a24a',GOLD),('#2f6a6c',('#16343a','#2f6a6c','#6aa79a')),('#a82a28',RED),('#d8d2bc',('#7f958c','#d8d2bc','#fbf8ea')),('#7a3f5a',('#34182a','#7a3f5a','#b0708a')))
    for i,(x,z,s) in enumerate(((3.05,.35,.2),(2.6,-.12,.27),(3.0,-.85,.38),(2.35,-1.75,.52),(1.0,-3.0,.78))): wl(z); boat(x,z,s,11-i*1.3,f=-1,sail=cols[i][0],crew=cols[i][1])
    def post(a,m):
        a=screen(a,'#2c6a66',m*.28*ss(-4.3,.8,ZZ)); a=under(a,m,[(-1.5,-2.4),(-.9,-3.0),(-.9,-2.0),(-.4,-1.6)],[.42,.4,.36,.32]); a=under(a,m,[(1.75,-1.55),(2.7,-2.3),(4.4,-2.1),(4.3,-1.2),(3.7,-.6)],[.32,.34,.3,.26,.2]); a=under(a,m,[(-4.9,-2.4),(-5.2,-3.3),(-3.6,-3.9),(-1.4,-3.75),(.6,-4.0),(3.0,-3.6),(5.0,-4.3)],[.46,.55,.6,.62,.6,.58,.5])
        mg=lambda a,x,z,r,c,s: screen(a,c,s*m*np.exp(-((XX-x)**2/.64+(ZZ-z)**2)/(r*r)))
        for x,z,w in lamps: a=mg(a,x,z,.14+.36*w,'#ff9a44',.8); a=mg(a,x,z-.02,.05+.09*w,'#ffe2a6',.85)
        for _ in range(46): x=R.uniform(-6.5,6.5); z=R.uniform(-4,.1); s=.05+.035*(.8-z); i,j=int((4.12-z)*50),int((x+6.9)*50); a=glow(a,x,z,s*1.6,'#ff9a44',.6*m[min(i,411),j])
        a=glow(a,DX,1.1,1.5,'#ffe2a0',.45); a=glow(a,-3.2,2.95,1.3,'#fdf3d2',.25); return vign(a,.45,0,-.2)
    finish('fall3',post,tint='#06181e',mix=.45,rip=.06,top=.9,lamt=.28)
if __name__=='__main__': go()
