import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gong import *
def go():
    begin('fall4',light=(-.7,-.5,.5),rim=(.6,-.1,.75)); R=random.Random(31); W=-.55
    sky(['#14272e','#27494c','#5b8479','#c9b27c','#f4d596'],stops=[0,.14,.28,.42,.53],bands=16); disc(-3.9,1.35,.8,28,'#fff3cf')
    wl(W); water([(-7.2,W),(7.2,W),(7.2,-4.3),(-7.2,-4.3)],25)
    # the calm wall at the end of the world, level as a shelf
    for i in range(48):
        x0=-7.2+.3*i; c=['#2f6a68','#37766f','#29605f'][(i*5)%3]; poly([(x0,W),(x0+.31,W),(x0+.31,.62),(x0,.62)],24,c,0); line([(x0+.15,W+.1),(x0+.17,W+R.uniform(.5,1))],23.9,.02,'#86bfae')
    poly([(-7.2,.42),(7.2,.42),(7.2,.66),(-7.2,.66)],23.8,'#9fd0bd',0); line([(-7.2,.68),(7.2,.68)],23.7,.05,'#f6f8ea')
    # the others, waiting their turn
    for i,(x,c,k) in enumerate(((-6.5,'#a82a28','#f5d27a'),(-5.75,'#2f6a6c','#fbf8ea'),(-1.35,'#c9a24a','#5a1014'),(-.65,'#7a3f5a','#f5d27a'),(.05,'#d8d2bc','#a82a28'))): wl(-.85); boat(x+.1,-.85,.42,20-i*.1,f=1,sail=c,lamp=False); banner(x-.25,-.8,2.1,20.5-i*.1,c,.36,k)
    # him: a shoulder of coil behind, then the face
    wl(-1.5); coil([(-.6,15,-2.2),(.3,15,.2),(2.0,15.2,2.6),(4.6,15.5,3.1),(6.6,15,1.4),(7.6,14,-1.5)],1.25,end=2,ow=.06)
    wl(-3.42); face(2.75,-.35,2.95,y=-1,f=-1,rot=.03,look=(-.62,-.12),lid=.34,fall=1.35,sweep=.55,below=False,ow=.06,nh=19)
    wl(None)
    w=sp([(-.2,-3.5),(.7,-3.38),(1.6,-3.5),(2.6,-3.62),(3.6,-3.48),(4.8,-3.2),(7.3,-3.05)],60,False); o=water(w+[(7.3,-4.3),(-1.2,-4.3),(-.9,-3.7)],-3.5); line(w,-3.6,.035,'#d9eddd',True)
    for i in range(9): z0=-3.5-.085*i; line(sp([(3.2+.15*i,z0+.2),(2.6-.2*i,z0),(1.0-.25*i,z0-.06),(-.6-.3*i,z0+.05)],40,False),-3.7,.07,HAIR[1+(i%3==0)],True)
    # the jetty, built so that they are eye to eye
    jz=-1.55
    for X in(-6.4,-4.7,-3.0):
        wl(-3.3 if X>-6 else -3.1); z0=-3.3 if X>-6 else -3.1; tube([(X,-4,z0),(X,-4,jz)],[.15,.13],('#2c1210','#6a2c20','#a8553a'),ow=.035,n=4,seg=12); line([(X-.34,z0),(X+.34,z0)],-4.6,.03,'#bfe0d0',True)
    wl(-3.25); poly([(-7.2,jz-.02),(-2.35,jz-.02),(-2.35,jz-.24),(-7.2,jz-.24)],-4.4,'#5a2018',.03); poly([(-7.2,jz+.2),(-2.6,jz+.2),(-2.35,jz-.02),(-7.2,jz-.02)],-4.3,'#b5523a',.03)
    for i in range(16): X=-7.1+.31*i; line([(X-.1,jz+.2),(X,jz-.02)],-4.35,.018,'#4a1a14')
    zp=jz+.08; xp=-3.35; pd(xp,zp,1.72,-5,robe=('#4a0f14','#a82a28','#d8553a'),f=1,arm=(xp+.82,zp+.86)); bowl(xp+1.12,zp+.80,.62,-5.8)
    banner(-5.0,zp,3.3,-4.6,'#b72c26',.6,'#f5d27a',.12); pd(-5.6,zp,1.35,-4.7,robe=('#16343a','#2f6a6c','#6aa79a'),f=1,bow=.35); lantern(-6.45,zp+1.55,.5,-4.7); line([(-6.45,zp),(-6.45,zp+1.35)],-4.5,.06,'#3a1a12')
    def post(a,m):
        a=glow(a,-3.9,1.35,2.2,'#ffe9b4',.42); a=glow(a,-2.2,-.5,1.0,'#fff0c8',.22); a=glow(a,-6.45,0,.9,'#ff9a50',.3); a=dark(a,.35*ss(4.2,7,XX),'#04090b'); a=dark(a,.3*ss(-2.6,-4.3,ZZ),'#04090b'); return vign(a,.42,-.3,.1)
    finish('fall4',post,tint='#0b2429',mix=.38,rip=.09,top=W,lamt=.35)
if __name__=='__main__': go()
