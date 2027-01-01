"""kit.py - what these plates add to ../dragons/loong.py: a one point perspective, a second render for reflections,
water keyed in afterwards, light painted on top, a throne, a hall, and pandas with weight to them."""
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','dragons'))
from loong import *
import loong as _l; HERE=os.path.dirname(os.path.abspath(__file__))
_tube=_l.tube
def tube(path,*a,**k):
    """upright tubes need a sideways 'up', or their frame collapses"""
    d=np.abs(A([float(q) for q in path[-1]])-A([float(q) for q in path[0]]))
    if 'up' not in k and d[2]>4*max(d[0],d[1]): k['up']=(0,1,0)
    return _tube(path,*a,**k)
_l.tube=tube
KEY='#ff00ff'; G=dict(wl=None,f=10,h=2.2,vx=.5,vz=-.4)
def begin(name,light=(-.5,-.6,.7),rim=(.8,-.1,.5)):
    """a fresh scene in the same file, so one .blend can hold every plate"""
    _l._M.clear(); _l._L['light']=light; _l._L['rim']=rim; G['wl']=None
    s=bpy.data.scenes.new(name); bpy.context.window.scene=s; w=bpy.data.worlds.new('w'); s.world=w
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o
    c.type='ORTHO'; c.ortho_scale=13.8; c.clip_end=200; o.location=(0,-40,0); o.rotation_euler=(math.pi/2,0,0); return s
def wl(z):
    """everything made since the last call stands in water whose surface meets it at the old z; set the next one"""
    for o in bpy.context.scene.objects:
        if o.type=='MESH' and 'wl' not in o: o['wl']=float(G['wl']) if G['wl'] is not None else 'x'
    G['wl']=z
def pr(X,Y,Z): k=G['f']/Y; return (G['vx']+X*k, G['vz']+(Z-G['h'])*k)
def quad(pts,mat,ow=.03,ink=INK,y=None):
    """flat shape from room points (X,Y,Z), put at the depth of its mean Y"""
    return poly([pr(*p) for p in pts],y if y is not None else sum(p[1] for p in pts)/len(pts),mat,ow,ink)
def sp(pts,n=90,closed=True):
    """smooth a list of (x,z)"""
    P=A([list(p) for p in pts])
    if closed: Q=np.vstack([P[-1:],P,P[:2]])
    else: Q=np.vstack([2*P[:1]-P[1:2],P,2*P[-1:]-P[-2:-1]])
    out=[]; seg=len(Q)-3; k=max(3,int(n/seg)); t=np.linspace(0,1,k,endpoint=False)[:,None]
    for i in range(1,seg+1):
        a,b,c,d=Q[i-1:i+3]; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    if not closed: out.append(P[-1:])
    return [tuple(p) for p in np.vstack(out)]
def veil(col,a):
    """a see-through flat colour"""
    k=('v',col,a)
    if k in _l._M: return _l._M[k]
    m=flat_mat(col).copy(); n=m.node_tree; e=[x for x in n.nodes if x.type=='EMISSION'][0]; o=[x for x in n.nodes if x.type=='OUTPUT_MATERIAL'][0]
    t=n.nodes.new('ShaderNodeBsdfTransparent'); x=n.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=a
    n.links.new(t.outputs[0],x.inputs[1]); n.links.new(e.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],o.inputs[0])
    m.surface_render_method='BLENDED'; _l._M[k]=m; return m
# ------------------------------------------------ light and water, painted on the finished picture
W_,H_=690,412
XX,ZZ=np.meshgrid((np.arange(W_)+.5)/50-6.9,4.12-(np.arange(H_)+.5)/50)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def nz(fx,fz,seed=0,oct=3):
    o=np.zeros((H_,W_)); amp=1; r=np.random.default_rng(seed)
    for q in range(oct):
        g=r.uniform(-1,1,(int(9*fz)+5,int(15*fx)+5)); u=(XX+7)*fx; v=(ZZ+4.3)*fz; i=u.astype(int);j=v.astype(int); a=u-i;b=v-j; a=a*a*(3-2*a);b=b*b*(3-2*b)
        o+=amp*((g[j,i]*(1-a)+g[j,i+1]*a)*(1-b)+(g[j+1,i]*(1-a)+g[j+1,i+1]*a)*b); amp*=.5;fx*=2;fz*=2
    return o
def hexc(h): h=h.lstrip('#'); return A([int(h[i:i+2],16)/255 for i in(0,2,4)])
def screen(a,c,m): return 1-(1-a)*(1-hexc(c)*np.clip(m,0,1)[:,:,None])
def glow(a,x,z,r,c,s=.6,sx=1): return screen(a,c,s*np.exp(-(((XX-x)/sx)**2+(ZZ-z)**2)/(r*r)))
def shaft(a,p0,p1,w0,w1,c,s=.5,soft=.12,fade=.0,dust=True,seed=1):
    """a beam from p0 to p1 with half widths w0,w1"""
    p0=A(p0);p1=A(p1);d=p1-p0;L=np.linalg.norm(d);d=d/L; u=(XX-p0[0])*d[0]+(ZZ-p0[1])*d[1]; v=(XX-p0[0])*-d[1]+(ZZ-p0[1])*d[0]; t=np.clip(u/L,0,1); w=w0+(w1-w0)*t
    m=ss(-soft,soft,w-np.abs(v))*ss(0,.1,u+.1)*ss(0,.5,L-u+.25)*(1-fade*t)
    m=m*(.8+.2*np.sin(v*9/(w+.2)+2)*np.sin(v*4+1)); a=screen(a,c,m*s)
    if dust:
        r=np.random.default_rng(seed)
        for _ in range(120):
            q=r.uniform(0,1); k=r.uniform(-.9,.9)*(w0+(w1-w0)*q); p=p0+d*q*L+A(-d[1],d[0])*k; a=glow(a,p[0],p[1],r.uniform(.016,.032),'#fff4d0',r.uniform(.25,.8)*(1-fade*q))
    return a
def dark(a,m,c='#05070a'): m=np.clip(m,0,1)[:,:,None]; return a*(1-m)+hexc(c)*m
def vign(a,s=.5,cx=0,cz=0,r0=3.2,r1=8.5): return dark(a,s*ss(r0,r1,np.hypot(XX-cx,(ZZ-cz)*1.45)))
def _shot(raw):
    s=bpy.context.scene; s.render.filepath=raw; bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(raw); a=np.zeros(W_*H_*16,np.float32); im.pixels.foreach_get(a); a=a.reshape(H_*2,W_*2,4)[::-1]; bpy.data.images.remove(im); os.remove(raw); return a.reshape(H_,2,W_,2,4).mean((1,3)).astype(float)
def finish(name,post=None,tint='#0a1a1e',mix=.45,rip=.16,lines='#8fc4b4',lamt=.5,top=-1.5,grain=.02,samples=12,seed=3):
    """render, then pour the water into everything painted KEY. post(a, water) may add light; it returns the picture"""
    wl(None); s=bpy.context.scene; s.render.engine='BLENDER_EEVEE'; s.eevee.taa_render_samples=samples; s.view_settings.view_transform='Standard'
    s.render.resolution_x=W_*2; s.render.resolution_y=H_*2; s.render.resolution_percentage=100; s.render.image_settings.file_format='PNG'; raw=os.path.join(HERE,'_raw_'+name+'.png')
    a=_shot(raw)[:,:,:3]; m=np.clip(np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1],0,1); m=np.where(m<.14,0,m)
    if m.max()>.3:
        hid=[];mv=[]
        for o in s.objects:
            if o.type!='MESH': continue
            if 'key' in o or o.get('wl')=='x': o.hide_render=True; hid.append(o)
            else: o.scale.z=-1; o.location.z+=2*o['wl']; mv.append(o)
        b=_shot(raw)
        for o in hid: o.hide_render=False
        for o in mv: o.scale.z=1; o.location.z-=2*o['wl']
        dp=np.clip(top-ZZ,0,9); n=nz(.5,5,seed); n2=nz(1.1,9,seed+1); dx=(n*rip*(.4+.45*dp)+n2*rip*.35)*50; dz=n2*rip*14
        ii=np.clip(np.arange(W_)[None,:]+dx,0,W_-1).astype(int); jj=np.clip(np.arange(H_)[:,None]+dz,0,H_-1).astype(int); r=b[jj,ii]; t=hexc(tint)
        q=t*mix+r[:,:,:3]*(1-mix)   # the mirror, sunk into the tint
        k=np.abs(nz(.35,3.2,seed+5)+.25*nz(1.2,7,seed+6)); l=ss(.035,.0,k-.01*dp)*ss(-.3,.5,nz(.25,.8,seed+9)); q=screen(q,lines,l*lamt)
        a=np.clip(a-m[:,:,None]*A(1,0,1),0,1)+m[:,:,None]*q
    if post: a=post(a,m)
    a=np.clip(a,0,1); c=np.pad(a,((1,1),(1,1),(0,0)),'edge'); bl=(c[:-2,1:-1]+c[2:,1:-1]+c[1:-1,:-2]+c[1:-1,2:])/4; a=a+.3*(a-bl)
    g=np.random.default_rng(5); k=g.normal(0,1,(H_,720)); fib=np.cumsum(k,1); fib=(fib[:,30:]-fib[:,:-30])/math.sqrt(30); a=a+(grain*.8*fib+grain*.6*g.normal(0,1,(H_,W_)))[:,:,None]
    a=np.clip(a*A(1,.99,.96)+A(.014,.011,.009),0,1); png(name,np.dstack([a,np.ones((H_,W_))]))
    z=(np.dstack([a,np.ones((H_,W_))])*255+.5).astype(np.uint8)[:,:,[2,1,0,3]]; open(os.path.join(HERE,'..','..','catalog',name+'.bgra'),'wb').write(z.tobytes()); s.render.filepath='//'+name+'.png'; print('RENDERED',name)
def png(name,a):
    import zlib,struct
    q=(np.clip(a,0,1)*255+.5).astype(np.uint8); h,w=q.shape[:2]; c=lambda k,d:struct.pack('>I',len(d))+k+d+struct.pack('>I',zlib.crc32(k+d))
    open(os.path.join(HERE,name+'.png'),'wb').write(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+c(b'IDAT',zlib.compress(b''.join(b'\0'+r.tobytes() for r in q),9))+c(b'IEND',b''))
def water(pts,y): o=poly(pts,y,KEY,0); o['key']=1; return o
# ------------------------------------------------ people
def pd(x,z,s=1.2,y=-3,robe=('#4a0f14','#a82a28','#d8553a'),f=1,hat=None,bow=0,arm=None,sash='#d9a441',ow=.03):
    """a panda s tall, standing on z, facing f (+1 right). arm=(x,z) where the near paw reaches"""
    k=('#0c0a10','#1b1820','#3a3844'); w=('#a7b0aa','#efe9d8','#fffaf0'); q=lambda a,b:(x+(a*math.cos(bow)+b*math.sin(bow))*s*f,z+(b*math.cos(bow)-a*math.sin(bow))*s)
    def b(a,c,r,m,dy=0,o=ow): p=q(a,c); return blob((p[0],y+dy,p[1]),(r[0]*s,r[1]*s,r[2]*s),m,ow=o,seg=18)
    c=[q(-.02,0),q(0,.2),q(.0,.42),q(.02,.6)]; tube([(p[0],y,p[1]) for p in c],[.27*s,.25*s,.22*s,.13*s],robe,ow=ow,seg=18,n=16); b(-.02,.015,(.29,.2,.04),robe)
    p=[q(-.25,.31),q(0,.285),q(.25,.31)]; tube([(r[0],y-.24*s,r[1]) for r in p],[.03*s]*3,sash,ow=.0,n=8)
    for e in(-.15,.17): b(e,.985,(.085,.06,.085),k,.03)
    b(.02,.78,(.235,.2,.205),w,0); b(.15,.72,(.11,.12,.085),w,-.1*s,0); b(.225,.755,(.04,.04,.03),k,-.18*s,0)
    for e,r in((.0,.06),(.165,.045)): b(e,.815,(r,.03,r*1.25),k,-.2*s,0); b(e+.015,.825,(.016,.02,.016),'#fffaf0',-.235*s,0)
    if arm:
        a=q(-.03,.53); m_=((a[0]+arm[0])/2,(a[1]+arm[1])/2-.05*s); tube([(a[0],y-.2*s,a[1]),(m_[0],y-.3*s,m_[1]),(arm[0],y-.3*s,arm[1])],[.085*s,.1*s,.105*s],robe,ow=ow,n=12); blob((arm[0],y-.33*s,arm[1]),(.06*s,)*3,k,ow=ow*.6,seg=12)
    if hat: p=q(.01,.93); tube([(p[0],y-.02,p[1]-.02*s),(p[0],y-.02,p[1]+.1*s),(p[0],y-.02,p[1]+.24*s)],[.36*s,.2*s,.01],hat,ow=ow,seg=20,n=8)
def umbrella(x,z,r,y,col=('#5a0f12','#b72c26','#e8643c'),tilt=.12,h=1.3):
    c,s_=math.cos(tilt),math.sin(tilt); R_=lambda a,b:(x+a*c+b*s_,z+b*c-a*s_)
    p0,p1=R_(0,-h),R_(0,r*.58); tube([(p0[0],y+.05,p0[1]),(p1[0],y+.05,p1[1])],[.035,.03],('#3a2012','#8a5a2a','#c89a50'),ow=.02,n=6)
    n=8; rim=[-math.cos(math.pi*i/n)*r for i in range(n+1)]
    for i in range(n):
        a,b=rim[i],rim[i+1]; E=lambda e,t:R_(e*math.cos(t*math.pi/2)**.8,r*.52*math.sin(t*math.pi/2)**1.1)
        poly([R_(a,0),R_((a+b)/2,.05*r),R_(b,0)]+[E(b,t) for t in np.linspace(.1,1,8)]+[E(a,t) for t in np.linspace(.95,.1,8)],y,col[2] if 1<=i<=3 else (col[1] if i<6 else col[0]),.014)
# ------------------------------------------------ the chair
RED=('#3c0b10','#9c2420','#d8482e'); GOLD=('#5a3714','#c08a34','#f5d27a')
def throne(x,z,s,y,red=RED,gold=GOLD,seat=('#5a1014','#b8302a','#e0603c'),ow=.035):
    """a wide lacquer chair, s = width of the seat; z = floor"""
    T=lambda pts,r,m=red,o=ow,n=24:tube([(x+p[0]*s,y+(p[2] if len(p)>2 else 0),z+p[1]*s) for p in pts],[q*s for q in r] if hasattr(r,'__len__') else [r*s]*2,m,ow=o,n=n,seg=12)
    def pl(pts,dy,m,o=ow): return poly([(x+a*s,z+b*s) for a,b in pts],y+dy,m,o)
    back=sp([(-.44,.5),(-.47,1.2),(-.42,1.52),(-.2,1.62),(0,1.78),(.2,1.62),(.42,1.52),(.47,1.2),(.44,.5)],60,False)
    pl(back,.25,red[1]); pl([(a*.84,.55+(b-.55)*.88) for a,b in back],.2,red[0],.02); pl([(a*.62,.66+(b-.6)*.72) for a,b in back],.17,seat[1],.02)
    disc(x,z+1.2*s,.13*s,y+.14,gold[2],.02)   # a gold sun over waves
    for i in range(3): line([(x+s*(-.22+.44*t),z+s*(.84+.07*i+.022*math.sin(t*19+i*1.6))) for t in np.linspace(0,1,40)],y+.14,.018*s,gold[1])
    for e in(-1,1): T([(e*.47,.5),(e*.5,1.1),(e*.46,1.5),(e*.58,1.66)],[.045,.04,.035,.03])
    T([(-.46,1.5),(-.2,1.62),(0,1.8),(.2,1.62),(.46,1.5)],[.035,.045,.06,.045,.035]); blob((x,y-.05,z+1.86*s),(.07*s,)*3,gold,ow=ow)
    for e in(-1,1): blob((x+e*.6*s,y-.03,z+1.68*s),(.05*s,)*3,gold,ow=ow)
    pl([(-.56,.5),(.56,.5),(.62,.4),(-.62,.4)],-.3,seat[2]); pl([(-.62,.4),(.62,.4),(.62,.29),(-.62,.29)],-.32,red[1]); pl([(-.5,.37),(.5,.37),(.5,.32),(-.5,.32)],-.34,gold[1],0)
    for e in(-1,1):
        T([(e*.5,.86,.1),(e*.58,.88,-.3),(e*.66,.84,-.5),(e*.7,.74,-.55)],[.04,.045,.05,.035],n=18); T([(e*.6,.84,-.4),(e*.6,.4,-.4)],.035); blob((x+e*.69*s,y-.6,z+.79*s),(.06*s,)*3,gold,ow=ow)
        T([(e*.56,.3,-.35),(e*.6,.12,-.35),(e*.55,.0,-.35)],[.05,.045,.06]); T([(e*.42,.3,.1),(e*.42,.05,.1)],.035)
    pl([(-.5,.29),(.5,.29),(.46,.2),(.2,.23),(0,.17),(-.2,.23),(-.46,.2)],-.31,red[0],.02)
def bowl(x,z,s,y,full=True,c=('#7f8f84','#cfd8c6','#fbf8ea'),fill='#0c2428',ow=.025):
    """the one bowl that is in every picture"""
    tube([(x,y,z),(x,y,z+.1*s),(x,y,z+.3*s),(x,y,z+.62*s)],[.26*s,.24*s,.52*s,.66*s],c,ow=ow,n=14,seg=24)
    e=[(x+.64*s*math.cos(t),z+.62*s+.15*s*math.sin(t)) for t in np.linspace(0,2*math.pi,40,endpoint=False)]; poly(e,y-.8*s,fill if full else '#8a9488',.014)
    if full: line([(x+.5*s*math.cos(t),z+.62*s+.1*s*math.sin(t)) for t in np.linspace(.6,2.4,20)],y-.82*s,.03*s,'#dff2e2')
def lantern(x,z,s,y,lit=True,ow=.022):
    c=('#a82a1c','#f07a30','#ffd27a') if lit else RED
    blob((x,y,z),(.5*s,.4*s,.42*s),c,ow=ow,seg=16)
    for e in(-1,1): poly([(x-.24*s,z+e*.4*s-.05*s),(x+.24*s,z+e*.4*s-.05*s),(x+.24*s,z+e*.4*s+.06*s),(x-.24*s,z+e*.4*s+.06*s)],y-.45*s,'#3a1a12',.01)
    line([(x,z-.45*s),(x,z-.9*s)],y-.1,.06*s,'#c93a26')
def roof(x,z,w,h,y,rc=('#4a1014','#93231f','#c8452c'),wall=True,ow=.03,ridge=GOLD,th=.45):
    """an upswept roof, w half width, standing with its eaves at z"""
    Lf=[(-1.12,.12),(-.95,-.0),(-.7,.0),(.7,.0),(.95,-.0),(1.12,.12),(.84,.3),(.6,.62),(.46,1),(-.46,1),(-.6,.62),(-.84,.3)]
    if wall:
        poly([(x-.72*w,z-th*h*1.6),(x+.72*w,z-th*h*1.6),(x+.72*w,z+.05*h),(x-.72*w,z+.05*h)],y+.1,'#3c1a18',ow)
        for t in np.linspace(-.66,.66,7): line([(x+t*w,z-th*h*1.6),(x+t*w,z)],y+.08,.05*w,'#a03224')
    pq=lambda P,dy,c,o=0: poly([(x+a*w,z+b*h) for a,b in P],y+dy,c,o)
    pq(Lf,0,rc[1],ow); pq(((.1,.03),(.7,.03),(.95,.02),(1.08,.12),(.8,.3),(.57,.62),(.43,.97),(.2,.97)),-.02,rc[0]); pq(((-.95,.05),(-.7,.06),(-.55,.06),(-.44,.5),(-.36,.96),(-.45,.96),(-.58,.62),(-.82,.3),(-1.05,.12)),-.02,rc[2])
    for t in np.linspace(-.9,.9,13): line([(x+t*w*.96,z+.04*h),(x+t*w*.62,z+.5*h),(x+t*w*.47,z+.97*h)],y-.04,.012*w+.006,'#2a0a0e')
    line([(x-.5*w,z+1.05*h),(x,z+1.01*h),(x+.5*w,z+1.05*h)],y-.06,.075*h+.01,ridge[1])
    for e in(-1,1): line([(x+e*.48*w,z+1.02*h),(x+e*.55*w,z+1.22*h)],y-.07,.06*h+.01,ridge[2]); line([(x+e*1.0*w,z+.03*h),(x+e*1.17*w,z+.18*h)],y-.07,.05*h+.01,ridge[1])
# ------------------------------------------------ the hall
def hall(door=True):
    """the throne hall at Red Stair, in room coordinates: 12 wide, 12 deep, 7.2 high"""
    bw=12; q=quad
    poly([(-7,-4.3),(7,-4.3),(7,4.3),(-7,4.3)],29,'#14090b',0); q([(-6,bw,0),(6,bw,0),(6,bw,7.2),(-6,bw,7.2)],'#4a1716',.03,y=20)
    for i,X in enumerate(np.arange(-5.8,5,1.66)):
        if door and i==1: continue
        q([(X+.1,bw,.4),(X+1.5,bw,.4),(X+1.5,bw,4.9),(X+.1,bw,4.9)],'#2c0d10',.02,y=19.8); q([(X+.22,bw,1.9),(X+1.38,bw,1.9),(X+1.38,bw,4.75),(X+.22,bw,4.75)],'#6b2a1e',.015,y=19.7)
        for t in np.linspace(.32,1.28,5): line([pr(X+t,bw,1.95),pr(X+t,bw,4.7)],19.6,.022,'#2c0d10')
        for t in np.linspace(2.2,4.5,8): line([pr(X+.24,bw,t),pr(X+1.36,bw,t)],19.6,.022,'#2c0d10')
        q([(X+.3,bw,.6),(X+1.3,bw,.6),(X+1.3,bw,1.6),(X+.3,bw,1.6)],'#5a1f1a',.015,y=19.7)
    q([(-6,bw,5.1),(6,bw,5.1),(6,bw,5.8),(-6,bw,5.8)],'#7c5622',.02,y=19.5)
    for i,X in enumerate(np.arange(-5.6,5.9,.62)): x,z=pr(X,bw,5.45); spiral(x,z,.19,19.4,.028,'#d9a441',flip=1 if i%2 else -1)
    for e in(-1,1): q([(e*6,bw,0),(e*6,4,0),(e*6,4,7.2),(e*6,bw,7.2)],'#2a0c0f',.02,y=19)
    q([(-6,bw,7.2),(6,bw,7.2),(6,4,7.2),(-6,4,7.2)],'#1e0a0c',.02,y=18.9)
    for Y in(11.5,10,8.6,7.5): q([(-6,Y,6.5),(6,Y,6.5),(6,Y,7.1),(-6,Y,7.1)],'#5a1a17',.03,y=Y+6); x0,z0=pr(-6,Y,6.5);x1,_=pr(6,Y,6.5); line([(x0,z0+.05),(x1,z0+.05)],Y+5.9,.05,'#a9772e')
    q([(-6,bw,0),(6,bw,0),(8,5,0),(-8,5,0)],'#3a1a18',.02,y=18.5)
    for X in np.arange(-9,9.1,1): line([pr(X,bw,0),pr(X,5,0)],18.4,.018,'#1c0a0c')
    for Y in(11.2,10.3,9.5,8.8,8.1,7.5,6.9,6.4,5.9): line([pr(-9,Y,0),pr(9,Y,0)],18.4,.018,'#1c0a0c')
def pillars(rows=(11.2,9,7),X=4.7,skip=()):
    for i,Y in enumerate(rows):
        for e in(-1,1):
            if (i,e) in skip: continue
            k=G['f']/Y; x,z=pr(e*X,Y,0); zt=pr(0,Y,6.9)[1]; r=.36*k; y=Y; wl(z)
            tube([(x,y,z),(x,y,(z+zt)/2),(x,y,zt)],[r,r*.97,r*.94],('#2c090d','#8a1f1d','#c63c28'),ow=.045,seg=24,n=6)
            for a,b in((.0,.28),(5.6,5.95)): tube([(x,y-.02,pr(0,Y,a)[1]),(x,y-.02,pr(0,Y,b)[1])],[r*1.22,r*1.12],('#4a3a30','#9a8a72','#d6c8a4') if a==0 else GOLD,ow=.035,seg=24,n=4)
            zz=pr(0,Y,5.1)[1]; tube([(x,y-.03,zz-.1*k),(x,y-.03,zz+.1*k)],[r*1.05]*2,GOLD,ow=.02,seg=24,n=3)
def dais(X=.1,Y=10.2,w=2.2,steps=3,d=.9):
    """three steps and the top; returns the floor point for the chair"""
    wl(pr(0,Y-d,0)[1])
    for i in range(steps):
        W=w-.28*i; Yf=Y-d+.28*i; h0,h1=.26*i,.26*(i+1); yb=Yf+.6+(i==steps-1)*1.2
        quad([(X-W,Yf,h0),(X+W,Yf,h0),(X+W,Yf,h1),(X-W,Yf,h1)],RED[1],.03,y=14-i*.3); quad([(X-W,Yf,h1),(X+W,Yf,h1),(X+W,yb,h1),(X-W,yb,h1)],'#c9472f',.03,y=14.05-i*.3)
        line([pr(X-W,Yf,h1-.05),pr(X+W,Yf,h1-.05)],13.95-i*.3,.045,GOLD[1])
    return pr(X,Y-.1,.26*steps)
# ------------------------------------------------ things that stand or float outside
def boat(x,z,s,y,f=1,sail='#a82a28',crew=('#4a0f14','#a82a28','#d8553a'),lamp=True):
    """a tribute boat, s = half length, sitting on the water at z"""
    X=lambda a:x+a*s*f; h=sp([(X(-1.1),z+.34*s),(X(-.8),z+.12*s),(X(0),z+.08*s),(X(.8),z+.14*s),(X(1.2),z+.46*s),(X(.95),z+.1*s),(X(.7),z-.04*s),(X(-.7),z-.04*s),(X(-.95),z+.08*s)],70)
    poly(h,y,'#5a241a',.022); line([(X(-1.0),z+.24*s),(X(-.7),z+.1*s),(X(.7),z+.11*s),(X(1.1),z+.36*s)],y-.05,.05*s,'#c08a34')
    line([(X(-.25),z+.1*s),(X(-.25),z+1.75*s)],y+.1,.05*s+.01,'#3a1a12'); S=[(X(-.28),z+1.7*s),(X(.5),z+1.5*s),(X(.62),z+.5*s),(X(-.3),z+.42*s)]; poly(S,y+.05,sail,.02)
    for t in(.25,.5,.75): line([(S[0][0]+(S[3][0]-S[0][0])*t,S[0][1]+(S[3][1]-S[0][1])*t),(S[1][0]+(S[2][0]-S[1][0])*t,S[1][1]+(S[2][1]-S[1][1])*t)],y,.02*s+.006,'#1a0c0e')
    pd(X(-.62),z+.1*s,.85*s,y-.2,robe=crew,f=f,ow=.014)
    if lamp: lantern(X(1.12),z+.72*s,.3*s,y-.1,ow=.012)
def banner(x,z,h,y,c,w=.34,mark='#f5d27a',sway=.08):
    line([(x,z),(x,z+h)],y+.02,.05,'#3a1a12'); n=14; P=[(x+.02+sway*math.sin(i*.55)*i/n,z+h*.97-i/n*h*.62) for i in range(n)]; poly(P+[(P[-1][0]+w*.5,P[-1][1]-.12)]+[(a+w,b) for a,b in P[::-1]],y,c,.022); disc(x+w*.52+sway*.3,z+h*.72,w*.24,y-.03,mark)
def under(a,m,path,w,col='#2c6a68',edge='#8fd0bd',s=.8):
    """a long body seen through the water m: path of (x,z), w = half widths along it"""
    P=A(sp(path,260,False)); W=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(w)),w); d=np.full(XX.shape,9.); u=np.zeros(XX.shape)
    for i,(p,r) in enumerate(zip(P,W)): q=np.hypot(XX-p[0],(ZZ-p[1])*1.5)/r; k=q<d; d=np.where(k,q,d); u=np.where(k,i,u)
    b=ss(1,.86,d)*m; sc=.5+.5*np.cos(u*.9)*np.cos(d*7); sh=(1-d*.55)*(.72+.5*sc); a=a*(1-(b*s)[:,:,None])+(b*s*np.clip(sh,0,1.3))[:,:,None]*hexc(col); return screen(a,edge,b*ss(.14,.0,np.abs(d-.84))*.45)
