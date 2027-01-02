"""The picture on the banner: the chair on what is left of its stair, in front of the moon, and who came to ask about it.
From this folder: blender -b --factory-startup -P banner.py -- OUT.png [width]
1760 x 860. Title, rings and sea are laid over it by brand.py."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import *
W,H=1760,860; PX=100
# A wider sheet than the plates, in the same hand.
kit.W_,kit.H_=W,H
kit.XX,kit.ZZ=np.meshgrid((np.arange(W)+.5)/PX-W/PX/2,H/PX/2-(np.arange(H)+.5)/PX); XX,ZZ=kit.XX,kit.ZZ
def nz(fx,fz,seed=0,oct=3):
    o=np.zeros((H,W)); amp=1; r=np.random.default_rng(seed)
    for q in range(oct):
        g=r.uniform(-1,1,(int(10*fz)+6,int(19*fx)+6)); u=(XX+9)*fx; v=(ZZ+4.6)*fz; i=u.astype(int);j=v.astype(int); a=u-i;b=v-j; a=a*a*(3-2*a);b=b*b*(3-2*b)
        o+=amp*((g[j,i]*(1-a)+g[j,i+1]*a)*(1-b)+(g[j+1,i]*(1-a)+g[j+1,i+1]*a)*b); amp*=.5;fx*=2;fz*=2
    return o
kit.nz=nz
from gong import *
def scene():
    s=begin('banner',light=(-.45,-.55,.7),rim=(-.55,.25,.8)); s.camera.data.ortho_scale=W/PX
    R=random.Random(8); sea=-1.95; mx,mz,mr=3.05,1.05,2.62
    cols=['#061118','#08171f','#0b212a','#0f2c36','#163c45','#225152','#3b6c67','#5f8c80']; n=len(cols); z0=4.4
    for i,c in enumerate(cols):
        z1=z0-(1.15 if i<4 else .62); poly([(-9,z0),(9,z0),(9,z1),(-9,z1)],40-i*.01,c,0); z0=z1
    for _ in range(90):
        x,z=R.uniform(-8.7,8.7),R.uniform(.4,4.2)
        if x<-2 and z<3.75: continue   # the title goes here
        disc(x,z,R.choice((.008,.011,.018)),39,R.choice(('#ffefd0','#a1bcb7','#e9bd73')))
    disc(mx,mz,mr+.1,30,'#e9bd73'); disc(mx,mz,mr+.06,29.9,'#102a33'); disc(mx,mz,mr,29.8,'#fbedc6')
    for a,b,r in((-.9,.8,.5),(.9,1.2,.34),(1.2,-.5,.62),(-.4,-.9,.4)): disc(mx+a,mz+b,r,29.7,'#f3dfb0')
    wl(sea); water([(-9,sea),(9,sea),(9,-4.5),(-9,-4.5)],28)
    # roofs that are islands now
    for x,z,w,y in((-1.9,sea,.62,24),(-.65,sea+.02,.42,25),(8.35,sea,.5,25)): wl(z); roof(x,z,w,w*.62,y,wall=False,ow=.025,th=.36)
    # the stair, as far as it still goes
    wl(sea)
    for i in range(7):
        z,w=sea-.06+.2*i,2.05-.15*i; poly([(mx-w,z),(mx+w,z),(mx+w,z+.1),(mx-w,z+.1)],14-.05*i,'#7a1a1a',.022); poly([(mx-w,z+.1),(mx+w,z+.1),(mx+w-.14,z+.21),(mx-w+.14,z+.21)],14-.05*i,'#cf4430' if i%2 else '#c03a29',.022); line([(mx-w,z+.1),(mx+w,z+.1)],13.9-.05*i,.022,'#f2a05a')
    top=sea-.06+1.4; throne(mx,top,1.42,11.5)
    bowl(mx+1.02,sea+.96,.4,10.5)
    # him: out of the sea on the left, over the moon, and down again to be polite
    wl(sea); coil([(7.9,5,-1.2),(8.5,6,1.2),(7.5,7,3.35),(4.7,7.6,4.35),(1.6,7.6,3.75),(-.25,7.2,1.75),(-.55,6.8,-.7),(-.2,6.6,-3.0)],.74,end=2,ow=.055,ups=[(1,-.3,.1),(1,-.3,.5),(.4,-.3,1),(0,-.3,1),(-.5,-.3,1),(-1,-.3,.4),(-1,-.3,0),(-1,-.3,-.1)]); cut(sea)
    wl(sea); line([(-1.35,sea+.02),(.35,sea+.02)],6.0,.035,'#cfe9dc',True)
    wl(-2.75); face(6.55,-.55,1.78,y=-1,f=-1,rot=.05,look=(-.62,-.1),lid=.36,fall=1.5,sweep=.5,below=False,ow=.05,nh=19)
    # somebody had to be sent
    wl(sea); px,pz=mx-1.52,sea+.35; pd(px,pz,1.0,9.6,f=1,robe=('#16343a','#2f6a6c','#6aa79a'),ow=.022,arm=(px+.44,pz+.55)); umbrella(px-.02,pz+1.42,.62,9.2,h=.9)
def finish(out):
    wl(None); s=bpy.context.scene; s.render.engine='BLENDER_EEVEE'; s.eevee.taa_render_samples=12; s.view_settings.view_transform='Standard'
    s.render.resolution_x=W*2; s.render.resolution_y=H*2; s.render.resolution_percentage=100; s.render.image_settings.file_format='PNG'; raw=out+'.raw.png'
    a=kit._shot(raw)[:,:,:3]; m=np.clip(np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1],0,1); m=np.where(m<.14,0,m); hid=[];mv=[]
    for o in s.objects:
        if o.type!='MESH': continue
        if 'key' in o or o.get('wl')=='x': o.hide_render=True; hid.append(o)
        else: o.scale.z=-1; o.location.z+=2*o['wl']; mv.append(o)
    b=kit._shot(raw); dp=np.clip(-1.95-ZZ,0,9); n=nz(.5,5,3); n2=nz(1.1,9,4)
    ii=np.clip(np.arange(W)[None,:]+(n*.09*(.4+.45*dp)+n2*.03)*PX,0,W-1).astype(int); jj=np.clip(np.arange(H)[:,None]+n2*3,0,H-1).astype(int)
    q=hexc('#0b2d34')*.45+b[jj,ii][:,:,:3]*.55; k=np.abs(nz(.35,3.2,8)+.25*nz(1.2,7,9)); q=screen(q,'#8fc4b4',ss(.035,0,k-.01*dp)*ss(-.3,.5,nz(.25,.8,12))*.4)
    a=np.clip(a-m[:,:,None]*A(1,0,1),0,1)+m[:,:,None]*q
    a=glow(a,3.05,1.05,3.9,'#ffe2a0',.2); a=glow(a,3.05,-2.4,1.5,'#ffe9b4',.16,sx=1.2); a=dark(a,.35*ss(-3,-9,XX),'#061118')
    c=np.pad(np.clip(a,0,1),((1,1),(1,1),(0,0)),'edge'); a=a+.25*(a-(c[:-2,1:-1]+c[2:,1:-1]+c[1:-1,:-2]+c[1:-1,2:])/4)
    g=np.random.default_rng(5); k=g.normal(0,1,(H,W+30)); f=np.cumsum(k,1); f=(f[:,30:]-f[:,:-30])/math.sqrt(30); a=np.clip(a+(.012*f+.009*g.normal(0,1,(H,W)))[:,:,None],0,1)
    kit.HERE=os.path.dirname(out); png(os.path.basename(out)[:-4],np.dstack([a,np.ones((H,W))])); print('RENDERED',out)
if __name__=='__main__': scene(); finish(os.path.abspath(sys.argv[sys.argv.index('--')+1]))
