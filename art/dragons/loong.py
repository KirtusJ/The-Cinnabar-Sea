"""loong.py - a Chinese long for woodblock plates. Blender 5.3, run with:  blender.exe -b -t 3 -P myplate.py

WORLD: orthographic camera looks along +Y. x = right, z = up, smaller y = nearer. Frame is 13.8 wide x 8.24 high,
centred on 0,0 (1 unit = 50 px in the final 690x412). Put the sky at y=30, things in front of the dragon at y=-4.

USAGE
    import sys; sys.path.insert(0, r'<this folder>')
    from loong import *
    reset(light=(-.5,-.6,.7), rim=(.8,-.1,.5))               # main light and rim light directions (towards the light)
    sky(['#1b1030','#7a1f2b','#e8782f','#ffd27a'])           # top to bottom
    cloud(-4,2.5,1.2,y=20,fill='#c65a3a',line='#3a1420')
    mountain(3,-4,6,5,y=12,cols=('#20162b','#3b2440','#6b3b4c'))
    d = loong([(-2,0,1),(0,.5,2.4),(3,1,1),(2,0,-1.5),(5,1,-3)], radius=.8,   # points run HEAD -> TAIL
              head_dir=(-1,-.5,-.1), jaw=28, antlers=True,
              colors=dict(body=('#3a0a12','#a3202a','#e2502f'), belly=('#8a5a30','#f0c77a','#fff0c0')))
    # d['P'],d['T'],d['U'],d['R'] are sampled centre line, tangent, dorsal dir, radius (numpy) ; d['head'](x,y,z) maps head->world
    leg(d, .35, foot=(1,-.6,-1))                             # fraction along the body, where the foot goes
    wing((1,0,2),(2.5,0,3.6),(6,0,4), fall=(.4,0,-1), length=2.6)
    render('name', bgra=True)                                # name.png 690x412 (+ ../../catalog/name.bgra)
Head face: pass face=False to get the body only (headless), then build your own head with blob()/tube()/blade().
"""
import bpy, math, os, random, sys
# numpy's .pyd paths are over 260 characters in this folder: load it through a \\\\?\\ path
sys.path[:0]=['\\\\?\\'+p for p in sys.path if p.endswith('site-packages') and not p.startswith('\\\\?')]
import numpy as np
from mathutils import Vector, Matrix, noise
HERE=os.path.dirname(os.path.abspath(__file__))
INK='#140c14'
_L=dict(light=(-.5,-.6,.7), rim=(.8,-.1,.5)); _M={}
def A(*v): return np.array(v if len(v)>1 else v[0],float)
def nrm(v): v=np.asarray(v,float); return v/(np.linalg.norm(v)+1e-9)
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def reset(light=None, rim=None):
    bpy.ops.wm.read_factory_settings(use_empty=True); _M.clear()
    if light: _L['light']=light
    if rim: _L['rim']=rim
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o
    c.type='ORTHO'; c.ortho_scale=13.8; c.clip_end=200; o.location=(0,-40,0); o.rotation_euler=(math.pi/2,0,0)
    return s
# ---------- materials (pure emission: same look in EEVEE and Cycles, no lamps needed)
def flat_mat(col):
    k=('f',col)
    if k in _M: return _M[k]
    m=bpy.data.materials.new('f'); m.use_nodes=True; n=m.node_tree; n.nodes.clear()
    e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=lin(col); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0])
    _M[k]=m; return m
def ink_mat(col=INK):
    k=('i',col)
    if k in _M: return _M[k]
    m=flat_mat(col).copy(); m.use_backface_culling=True; n=m.node_tree
    e=[x for x in n.nodes if x.type=='EMISSION'][0]; o=[x for x in n.nodes if x.type=='OUTPUT_MATERIAL'][0]
    g=n.nodes.new('ShaderNodeNewGeometry'); t=n.nodes.new('ShaderNodeBsdfTransparent'); x=n.nodes.new('ShaderNodeMixShader')
    n.links.new(g.outputs['Backfacing'],x.inputs[0]); n.links.new(e.outputs[0],x.inputs[1]); n.links.new(t.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],o.inputs[0])
    _M[k]=m; return m
def toon(cols, rim=None, stops=(.0,.5), grain=.16, rimat=.72, scale=2.5):
    """cols = (shadow, mid, light) ; rim = optional colour for the rim light; stops = N.L values where mid and light begin"""
    k=('t',tuple(cols),rim,stops,grain,rimat,scale)
    if k in _M: return _M[k]
    m=bpy.data.materials.new('t'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new; lk=n.links.new
    g=N('ShaderNodeNewGeometry')
    def dot(v):
        d=N('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=nrm(v); lk(g.outputs['Normal'],d.inputs[0]); return d.outputs['Value']
    tx=N('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value=scale; tx.inputs['Detail'].default_value=4
    mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3.5); lk(g.outputs['Position'],mp.inputs[0]); lk(mp.outputs[0],tx.inputs['Vector'])
    a=N('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=grain*2; a.inputs[2].default_value=-grain; lk(tx.outputs[0],a.inputs[0])
    b=N('ShaderNodeMath'); b.operation='ADD'; lk(dot(_L['light']),b.inputs[0]); lk(a.outputs[0],b.inputs[1])
    h=N('ShaderNodeMath'); h.operation='MULTIPLY_ADD'; h.inputs[1].default_value=.5; h.inputs[2].default_value=.5; lk(b.outputs[0],h.inputs[0])
    r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; el=r.color_ramp.elements
    el[0].position=0; el[0].color=lin(cols[0]); el[1].position=stops[0]*.5+.5; el[1].color=lin(cols[1])
    if len(cols)>2: q=el.new(stops[1]*.5+.5); q.color=lin(cols[2])
    lk(h.outputs[0],r.inputs[0]); out=r.outputs[0]
    if rim:
        c=N('ShaderNodeMath'); c.operation='GREATER_THAN'; c.inputs[1].default_value=rimat; lk(dot(_L['rim']),c.inputs[0])
        x=N('ShaderNodeMix'); x.data_type='RGBA'; lk(c.outputs[0],x.inputs[0]); lk(out,x.inputs[6]); x.inputs[7].default_value=lin(rim); out=x.outputs[2]
    e=N('ShaderNodeEmission'); lk(out,e.inputs[0]); o=N('ShaderNodeOutputMaterial'); lk(e.outputs[0],o.inputs[0])
    _M[k]=m; return m
def M(c): return c if isinstance(c,bpy.types.Material) else (flat_mat(c) if isinstance(c,str) else toon(c))
# ---------- mesh basics
def mk(v,f,mat,smooth=True,ow=0,ink=INK):
    me=bpy.data.meshes.new('m'); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.materials.append(M(mat))
    me.polygons.foreach_set('use_smooth',[smooth]*len(f)); me.update()
    o=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(o)
    if ow: outline(o,ow,ink)
    return o
def outline(o,w=.05,ink=INK):
    """inverted hull outline of width w on any closed mesh object"""
    o.data.materials.append(ink_mat(ink)); s=o.modifiers.new('ol','SOLIDIFY'); s.thickness=w; s.offset=1; s.use_flip_normals=True
    s.material_offset=len(o.data.materials)-1; s.material_offset_rim=s.material_offset; s.use_rim=False; return o
def spline(pts,n=200):
    P=np.array(pts,float)
    if len(P)==2: P=np.array([P[0],(P[0]+P[1])/2,P[1]])
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); out=[]
    for i in range(1,len(Q)-2):
        t=np.linspace(0,1,40,endpoint=False)[:,None]; a,b,c,d=Q[i-1:i+3]
        out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    C=np.vstack(out+[P[-1:]]); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    s=np.linspace(0,L[-1],n); return np.array([np.interp(s,L,C[:,k]) for k in range(3)]).T, L[-1]
def frames(P,up=(0,0,1),ups=None):
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; U=np.zeros_like(P); u=A(up)
    for i in range(len(P)):
        if ups is not None: u=ups[i]
        u=u-T[i]*np.dot(u,T[i]); u=nrm(u); U[i]=u
    return T,U,np.cross(T,U)
def tube(path,r,mat,ow=.04,seg=10,n=40,flat=1,up=(0,0,1),ink=INK,profile=None):
    """tapered tube. r = start radius, or list of radii; flat<1 squashes it along `up`'s side"""
    P,_=spline(path,n); T,U,S=frames(P,up); t=np.linspace(0,1,n)
    R=np.interp(t,np.linspace(0,1,len(r)),r) if hasattr(r,'__len__') else r*(1-t)**.8+.004
    v=[];f=[]
    for i in range(n):
        for j in range(seg):
            a=2*math.pi*j/seg; v.append(P[i]+R[i]*(math.cos(a)*U[i]+flat*math.sin(a)*S[i]))
    for i in range(n-1):
        for j in range(seg): k=(j+1)%seg; f.append((i*seg+j,i*seg+k,(i+1)*seg+k,(i+1)*seg+j))
    f.append(tuple(range(seg-1,-1,-1))); f.append(tuple((n-1)*seg+j for j in range(seg)))
    return fixn(mk(v,f,mat,ow=ow,ink=ink))
def fixn(o):
    import bmesh
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return o
def lock(path,w,mat,ow=.035,**k):
    """a lock of hair / flame: thin root, fat belly, sharp tip"""
    return tube(path,[w*.55,w,w*.85,w*.5,.004],mat,ow=ow,**k)
def blob(c,r,mat,ow=.04,rot=(0,0,0),seg=24):
    v=[];f=[];n=seg//2; from mathutils import Euler; m=Euler(rot).to_matrix()
    for i in range(n+1):
        for j in range(seg):
            a=math.pi*i/n; b=2*math.pi*j/seg; p=m@Vector((r[0]*math.sin(a)*math.cos(b),r[1]*math.sin(a)*math.sin(b),r[2]*math.cos(a))); v.append(p+Vector(c))
    for i in range(n):
        for j in range(seg): k=(j+1)%seg; f.append((i*seg+j,(i+1)*seg+j,(i+1)*seg+k,i*seg+k))
    return mk(v,f,mat,ow=ow)
def poly(pts,y,mat,ow=.04,ink=INK,thick=0):
    """flat 2D shape in the picture plane from (x,z) points, with an ink border"""
    P=[(p[0],y,p[1]) for p in pts]; o=mk(P,[tuple(range(len(P)))],mat,False)
    if ow: line(list(pts)+[pts[0]],y-.01,ow,ink)
    return o
def line(pts,y,w=.04,col=INK,taper=False):
    """flat brush line through (x,z) points, not smoothed"""
    P=np.array(pts,float); d=np.gradient(P,axis=0); N=np.stack([-d[:,1],d[:,0]],1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    n=len(P); w=np.full(n,w/2) if not taper else w/2*np.sin(np.linspace(.12,math.pi*.98,n))**.6
    v=[(p[0],y,p[1]) for p in P+N*w[:,None]]+[(p[0],y,p[1]) for p in P-N*w[:,None]]
    return mk(v,[(i,i+1,n+i+1,n+i) for i in range(n-1)],col,False)
# ---------- scenery
def sky(cols,y=30,stops=None,bands=0):
    """vertical gradient, colours top to bottom; bands>0 gives flat printed bands"""
    m=bpy.data.materials.new('sky'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new; lk=n.links.new
    g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); lk(g.outputs['Position'],s.inputs[0]); a=N('ShaderNodeMapRange'); lk(s.outputs[2],a.inputs[0]); a.inputs[1].default_value=4.3; a.inputs[2].default_value=-4.3
    v=a.outputs[0]
    if bands:
        b=N('ShaderNodeMath'); b.operation='SNAP'; b.inputs[1].default_value=1/bands; lk(v,b.inputs[0]); v=b.outputs[0]
    r=N('ShaderNodeValToRGB'); el=r.color_ramp.elements; st=stops or np.linspace(0,1,len(cols))
    while len(el)<len(cols): el.new(.5)
    for e,p in zip(el,st): e.position=p
    for e,c in zip(el,cols): e.color=lin(c)
    lk(v,r.inputs[0]); e=N('ShaderNodeEmission'); lk(r.outputs[0],e.inputs[0]); o=N('ShaderNodeOutputMaterial'); lk(e.outputs[0],o.inputs[0])
    return mk([(-12,y,-7),(12,y,-7),(12,y,7),(-12,y,7)],[(0,1,2,3)],m,False)
def disc(x,z,r,y,col,ow=0): return poly([(x+r*math.cos(a),z+r*math.sin(a)) for a in np.linspace(0,2*math.pi,96,endpoint=False)],y,col,ow)
def spiral(x,z,r,y,w,col,turns=1.4,flip=1,a0=0): 
    t=np.linspace(0,1,60); return line([(x+flip*r*(1-.85*q)*math.cos(a0+q*turns*6.283),z+r*(1-.85*q)*math.sin(a0+q*turns*6.283)) for q in t],y,w,col,True)
def cloud(x,z,s=1,y=10,fill='#7fb3a5',line_col=INK,hi=None,n=5,seed=0,line=None):
    """auspicious cloud: overlapping curls on a flat tail, each with a spiral"""
    line_col=line or line_col; R=random.Random(seed*99+7)
    ln=globals()['line']
    poly([(x-2.4*s,z-.05*s),(x+2.6*s,z-.05*s),(x+1.9*s,z-.3*s),(x-1.7*s,z-.3*s)],y+.3,fill,.05*s,line_col)
    for i in range(n):
        u=(i/(n-1)-.5)*2; r=s*(.75-.4*abs(u))*R.uniform(.85,1.15); cx=x+u*1.5*s; cz=z+r*.45; yy=y-.05*(n-abs(i-n//2))
        disc(cx,cz,r,yy,fill,0); 
        for a,b in ((0,2*math.pi),): ln([(cx+r*math.cos(t),cz+r*math.sin(t)) for t in np.linspace(a,b,60)],yy-.01,.05*s,line_col)
        if hi: spiral(cx,cz,r*.84,yy-.02,.05*s,hi,1.5,1 if i%2 else -1)
        spiral(cx,cz,r*.68,yy-.02,.05*s,line_col,1.5,1 if i%2 else -1)
def mountain(x,z,w,h,y=12,cols=('#20162b','#3b2440','#6b3b4c'),seed=1,ow=.05,rough=.35,nx=26,peak=1.3,ink=INK,rim=None):
    """faceted rock mountain, base centre x,z, width w, height h"""
    v=[];f=[];ny=12
    for j in range(ny):
        for i in range(nx):
            a=i/(nx-1)*2-1; b=j/(ny-1); q=noise.noise(Vector((a*3.1+seed*7,b*2.3,seed)))+.5*noise.noise(Vector((a*8+seed,b*6,seed*3)))
            k=max(0,1-abs(a)**peak); zz=z+h*(k*b*(1+rough*q)+ (0 if b else 0)); v.append((x+a*w/2*(1+.12*q*b),y-(1-b)*w*.35*(k+.15)+rough*q*w*.1,zz))
    for j in range(ny-1):
        for i in range(nx-1):
            p=j*nx+i; f+= [(p,p+1,p+nx+1),(p,p+nx+1,p+nx)] if (i+j)%2 else [(p,p+1,p+nx),(p+1,p+nx+1,p+nx)]
    o=mk(v,f,toon(cols,rim=rim),False)
    if ow: top=[(p[0],p[2]) for p in v[(ny-1)*nx:]]; line(top,y-w*.02-.3,ow*1.6,ink)
    return o
def panda(x,z,s=.3,y=-3,robe='#b3242b',hat=None,face=1):
    """tiny panda in a robe, s = height"""
    k='#1a1418'; w='#f6ead2'
    poly([(x-.3*s,z),(x+.3*s,z),(x+.2*s,z+.55*s),(x-.2*s,z+.55*s)],y,robe,.03*s+.008)
    for e in(-1,1): disc(x+e*.19*s,z+.95*s,.1*s,y-.02,k)
    disc(x,z+.75*s,.25*s,y-.04,w,.03*s+.006)
    for e in(-1,1): disc(x+e*.1*s+face*.03*s,z+.76*s,.065*s,y-.07,k)
    if hat: poly([(x-.42*s,z+.92*s),(x+.42*s,z+.92*s),(x,z+1.25*s)],y-.09,hat,.02)
# ---------- the dragon
DEF=dict(body=('#3a0a12','#a3202a','#e2502f'), rim='#ffc46b', edge='#2a0810', belly=('#8a5a30','#f0c77a','#fff0c0'), fin=('#7a1a10','#f0882c','#ffd36b'),
         mane=('#16222e','#1f5c63','#56a99a'), horn=('#6b4a2a','#e0b260','#fff0c0'), eye='#ffd24a', pupil='#1a0a0a', tooth=('#c8b890','#fff6dc','#ffffff'),
         mouth='#4a0812', tongue=('#8a1420','#e0402f','#ff8a60'), claw=('#8a7a5a','#fff0c8','#ffffff'), whisker=('#b07028','#ffd36b','#fff0b0'))
def _profile(t): return (.72+.28*min(1,t/.18)) * (1 if t<.45 else max(.03,(1-((t-.45)/.55)**1.5)))
def loong(points, radius=.8, colors=None, head_dir=None, head_up=(0,0,1), head_scale=None, jaw=25, antlers=True, whiskers=True, mane=True, fins=True,
          face=True, ups=None, up=(0,0,1), around=15, belly_from=112, profile=None, ow=.055, scale_every=.40, fin_size=.75, whisk=None, seed=3, eye_shut=False, brow=True):
    """points HEAD->TAIL; ups = dorsal direction per control point (else `up` carried along); returns dict with sampled frames"""
    C=dict(DEF); C.update(colors or {}); n=600; P,L=spline(points,n); pr=profile or _profile; t=np.linspace(0,1,n); R=np.array([pr(q) for q in t])*radius
    if ups is not None:
        k=np.linspace(0,1,len(ups)); UU=np.array([np.interp(t,k,np.array(ups,float)[:,i]) for i in range(3)]).T
    else: UU=None
    T,U,S=frames(P,up,UU); d=dict(P=P,T=T,U=U,S=S,R=R,L=L,C=C)
    def pt(i,th,k=1.0): return P[i]+R[i]*k*(math.cos(th)*U[i]+math.sin(th)*S[i])
    idx=list(range(0,n,4)); seg=24
    for k,add,mat in ((.97,0,M(C['edge'])),(1.06,ow,ink_mat())):
        v=[];f=[]
        for i in idx:
            for j in range(seg): th=2*math.pi*j/seg; v.append(P[i]+(R[i]*k+add)*(math.cos(th)*U[i]+math.sin(th)*S[i]))
        for a in range(len(idx)-1):
            for j in range(seg): b=(j+1)%seg; f.append((a*seg+j,a*seg+b,(a+1)*seg+b,(a+1)*seg+j))
        o=fixn(mk(v,f,mat))
        if add: o.data.flip_normals()
    s=np.linspace(0,L,n); at=lambda q:int(np.clip(np.searchsorted(s,q),0,n-1))
    bf=math.radians(belly_from); dth=2*bf/around; ve=[];fe=[];vi=[];fi=[];vb=[];fb=[]
    shape=[(0,-.35),(.0,.35),(.35,.5),(.62,.46),(.84,.28),(1,0),(.84,-.28),(.62,-.46),(.35,-.5)]
    q=0;row=0
    while q<L-.02:
        i=at(q); st=max(.05,R[i]*scale_every); ln=st*1.75
        for j in range(around+ (row%2)):
            th=-bf+dth*(j+.5*(1-row%2))
            for V,F,k,l0 in ((ve,fe,1.0,0),(vi,fi,.80,.012)):
                b=len(V)
                for a,w in shape:
                    a2=.5+(a-.5)*k if k<1 else a; ii=at(q+a2*ln); V.append(pt(ii,th+w*k*dth*1.06,1.0+.075*a2+l0))
                F.append(tuple(range(b,b+9)))
        q+=st; row+=1
    q=0
    while q<L-.02:
        i=at(q); st=max(.06,R[i]*.5); b=len(vb); m=9
        for a,k in ((0,1.0),(st*.86,1.07)):
            ii=at(q+a)
            for j in range(m): th=bf+(2*math.pi-2*bf)*j/(m-1); vb.append(pt(ii,th,k))
        fb+=[(b+j,b+j+1,b+m+j+1,b+m+j) for j in range(m-1)]; q+=st
    for V,F,c,sm in ((ve,fe,M(C['edge']),0),(vi,fi,toon(C['body'],C['rim'],grain=.1),0),(vb,fb,toon(C['belly'],grain=.08),0)):
        fixside(mk(V,F,c,False),P)
    if fins:
        q=L*.05; mat=toon(C['fin'],grain=.1)
        while q<L*.97:
            i=at(q); h=R[i]*fin_size+.04; w=R[i]*.55; fp=[]
            a=pt(i,0,.92); tt=T[i]; uu=U[i]
            tube([a+tt*w*.2,a+uu*h*.55+tt*w*.35,a+uu*h*1.0+tt*w*1.35],[w*.55,w*.42,.005],mat,ow=ow*.7,seg=8,n=10,flat=.3,up=tt); q+=max(.09,w*.95)
    hs=head_scale or radius*1.05; hd=nrm(head_dir if head_dir is not None else -T[0]); d['hs']=hs
    hu=A(head_up); hu=nrm(hu-hd*np.dot(hu,hd)); hy=np.cross(hu,hd); O=P[0]+hd*hs*.35
    H=lambda x,y=None,z=None: O+hs*((x[0] if y is None else x)*hd+(x[1] if y is None else y)*hy+(x[2] if y is None else z)*hu)
    d['head']=H; d['axes']=(hd,hy,hu)
    if face: head(d,jaw,antlers,whiskers,mane,whisk,ow,seed,eye_shut,brow)
    return d
def fixside(o,P):
    me=o.data; n=len(me.polygons); c=np.zeros(n*3);nn=np.zeros(n*3); me.polygons.foreach_get('center',c); me.polygons.foreach_get('normal',nn); c=c.reshape(-1,3);nn=nn.reshape(-1,3)
    fl=[]
    for i in range(n):
        q=P[::6]; k=np.argmin(((q-c[i])**2).sum(1))
        if np.dot(c[i]-q[k],nn[i])<0: fl.append(i)
    if fl:
        import bmesh
        b=bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.reverse_faces(b,faces=[b.faces[i] for i in fl]); b.to_mesh(me); b.free()
def sculpt(parts,H,ax,hs,mat,ow,vox=.045):
    """melt ellipsoids (centre, radii, pitch degrees) in head space into one smooth form"""
    v=[];f=[];seg=20;n=10
    for c,r,p in parts:
        b=len(v); cp,sp=math.cos(math.radians(p)),math.sin(math.radians(p))
        for i in range(n+1):
            for j in range(seg):
                a=math.pi*i/n; e=2*math.pi*j/seg; x,y,z=r[0]*math.sin(a)*math.cos(e),r[1]*math.sin(a)*math.sin(e),r[2]*math.cos(a)
                v.append(H(c[0]+x*cp-z*sp,c[1]+y,c[2]+x*sp+z*cp))
        for i in range(n):
            for j in range(seg): k=(j+1)%seg; f.append((b+i*seg+j,b+(i+1)*seg+j,b+(i+1)*seg+k,b+i*seg+k))
    o=mk(v,f,mat); m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=vox*hs; m.use_smooth_shade=True
    m=o.modifiers.new('s','SMOOTH'); m.iterations=5; m.factor=.5; outline(o,ow); return o
def head(d,jaw=25,antlers=True,whiskers=True,mane=True,whisk=None,ow=.055,seed=3,eye_shut=False,brow=True):
    C=d['C'];H=d['head'];hs=d['hs'];ax=d['axes']; R=random.Random(seed); skin=toon(C['body'],C['rim'],grain=.1); pale=toon(C['belly'],grain=.08)
    pm=lambda l:[((c[0],q*c[1],c[2]),r,p) for c,r,p in l for q in((1,-1) if c[1] else (1,))]
    sculpt(pm([((-.35,0,.3),(.85,.66,.58),0),((.55,0,.3),(.85,.5,.38),-8),((1.3,0,.2),(.75,.42,.27),-3),((2.0,0,.33),(.33,.36,.3),0),((1.93,.27,.36),(.25,.2,.2),20),
      ((1.15,.36,.02),(.95,.13,.14),4),((2.05,.2,.08),(.28,.22,.14),15),((-.2,.55,.02),(.5,.25,.42),0),((.3,.42,.74),(.58,.19,.15),-14),((.95,.2,.5),(.5,.12,.12),-12)]),H,ax,hs,skin,ow)
    cj,sj=math.cos(math.radians(jaw)),math.sin(math.radians(jaw)); hx,hz=-.25,-.12
    J=lambda x,y=None,z=None:(lambda x,y,z:H(hx+(x-hx)*cj+(z-hz)*sj,y,hz-(x-hx)*sj+(z-hz)*cj))(*(x if y is None else (x,y,z)))
    sculpt(pm([((.6,0,-.3),(1.05,.4,.15),2),((1.55,0,-.25),(.34,.32,.17),12),((1.0,.3,-.2),(.75,.1,.12),4),((-.1,.48,-.2),(.42,.18,.28),0)]),J,ax,hs,skin,ow)
    # mouth, tongue, teeth
    for y in (0,): 
        v=[H(-.2,-.36,.05),H(1.8,-.26,.05),H(1.8,.26,.05),H(-.2,.36,.05),J(-.2,-.36,-.25),J(1.5,-.24,-.18),J(1.5,.24,-.18),J(-.2,.36,-.25)]
        fixn(mk(v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(3,2,6,7),(0,3,7,4)] if jaw<8 else [(0,1,2,3),(4,5,6,7),(0,3,7,4),(0,4,5),(3,7,6)][:3],C['mouth'],False))
    if jaw>8: tube([J(.0,0,-.1),J(.8,0,-.02),J(1.4,0,.12),J(1.95,0,.02),J(2.2,0,.22)],[.2*hs,.2*hs,.17*hs,.1*hs,.01],toon(C['tongue']),ow=ow*.6,flat=.9,up=ax[1])
    tm=toon(C['tooth'],grain=.02)
    for s in(1,-1):
        for x,l in ((1.95,.48),(1.66,.2),(1.44,.24),(1.2,.2),(.97,.26),(.72,.2),(.5,.34)):
            tube([H(x,s*.34,-.02),H(x-.02,s*.36,-.02-l*.5),H(x-.1,s*.34,-.04-l)],[.085*hs*(1+l),.06*hs*(1+l),.004],tm,ow=ow*.5,n=8)
        if jaw>8:
            for x,l in ((1.68,.42),(1.4,.17),(1.15,.2),(.9,.17),(.65,.22)):
                tube([J(x,s*.28,-.14),J(x,s*.3,-.14+l*.5),J(x-.08,s*.28,-.12+l)],[.075*hs*(1+l),.055*hs*(1+l),.004],tm,ow=ow*.5,n=8)
        # eye, looking out and forward
        e=A(.5,s*.43,.5); blob(H(e),(.27*hs,)*3,C.get('socket','#1a0a0c'),ow=ow*.5); k=nrm(A(.35,s*.92,.02))
        if eye_shut: tube([H(e+k*.2+A(-.2,0,.02)),H(e+k*.25+A(0,0,-.08)),H(e+k*.2+A(.2,0,.02))],[.01,.04*hs,.01],C['eye'],ow=0)
        else:
            blob(H(e+k*.06),(.24*hs,)*3,C['eye'],ow=0); blob(H(e+k*.24),(.075*hs,.075*hs,.13*hs),C['pupil'],ow=0); blob(H(e+k*.32+A(.03,0,.07)),(.03*hs,)*3,'#ffffff',ow=0)
            # heavy lid
            tube([H(e+k*.17+A(.27,0,-.02)),H(e+k*.2+A(.05,0,.14)),H(e+k*.15+A(-.27,0,.2))],[.02*hs,.09*hs,.03*hs],skin,ow=ow*.5)
        # nostril
        blob(H(2.1,s*.33,.36),(.085*hs,.085*hs,.06*hs),C['edge'],ow=0)
        mm=toon(C['mane'],grain=.12); fm=toon(C['fin'],grain=.1)
        if brow:
            for i in range(5): x=.72-.26*i; l=.45+.16*i; lock([H(x,s*.5,.8),H(x-.15,s*.62,.95+l*.25),H(x-.45-l*.3,s*.7,1.0+l*.55)],.11*hs,fm,ow=ow*.6,n=14)
        # ear, cheek fins
        for i,(z,l) in enumerate(((.35,1.15),(.05,1.0),(-.25,.85))):
            lock([H(-.45,s*.68,z),H(-.45-l*.5,s*(1.0),z+.12-.1*i),H(-.5-l,s*1.12,z+.3-.25*i)],.19*hs,skin if i==0 else fm,ow=ow*.7,n=16,flat=.45,up=ax[2])
        if antlers:
            hm=toon(C['horn'],grain=.1); b=[(-.3,.3,.78),(-.7,.48,1.25),(-1.3,.66,1.6),(-1.75,.7,2.15),(-2.3,.66,2.35)]
            tube([H(p[0],s*p[1],p[2]) for p in b],[.15*hs,.13*hs,.11*hs,.07*hs,.01],hm,ow=ow)
            tube([H(-.75,s*.5,1.28),H(-.7,s*.66,1.75),H(-.95,s*.74,2.2)],[.1*hs,.07*hs,.01],hm,ow=ow); tube([H(-1.4,s*.67,1.66),H(-1.85,s*.85,1.7),H(-2.2,s*.9,1.5)],[.08*hs,.05*hs,.01],hm,ow=ow)
        if whiskers:
            w=whisk or [(1.95,.42,.2),(2.3,.9,.05),(2.2,1.2,-.7),(1.5,1.3,-1.2),(.6,1.3,-1.0),(.2,1.3,-1.6),(.6,1.3,-2.1),(1.0,1.3,-1.8),(.75,1.3,-1.55)]
            tube([H(p[0],s*p[1],p[2]) for p in w],[.075*hs,.07*hs,.055*hs,.04*hs,.012*hs],toon(C['whisker']),ow=ow*.65,n=90,seg=8)
        if mane:
            for i in range(11):
                a=i/10*2.5; y=math.sin(a)*.62; z=.25+math.cos(a)*.62; l=R.uniform(1.5,2.3); k=R.uniform(-.25,.25)
                lock([H(-.55,s*y,z),H(-.55-l*.35,s*(y*1.5+.1),z*1.35+.22),H(-.55-l*.7,s*(y*1.6+.1),z*1.5-.05+k),H(-.55-l,s*(y*1.7+.1),z*1.6+.35+k)],.2*hs,mm,ow=ow*.7,n=22)
            for i in range(4):
                x=.0+.38*i; l=R.uniform(.6,.95); lock([J(x,s*.3,-.38),J(x-.15,s*.34,-.38-l*.5),J(x-.5,s*.32,-.4-l)],.13*hs,mm,ow=ow*.6,n=14)
    if mane: lock([J(1.6,0,-.38),J(1.55,0,-.85),J(1.2,0,-1.2),J(1.15,0,-1.65)],.17*hs,toon(C['mane'],grain=.12),ow=ow*.7)
def leg(d,frac,foot,side=-1,size=None,knee=None,toes=4,ow=.05,spread=(1,0,0),down=(0,0,-1)):
    """limb from the body at fraction `frac` to world point foot; claws fan along `spread`, pointing `down`"""
    i=int(frac*599); C=d['C']; r=size or d['R'][i]*.42; a=A(d['P'][i]); foot=A(foot); m=toon(C['body'],C['rim'],grain=.1)
    n=A(0,side*d['R'][i]*.75 if side else 0,0); a=a+n; k=A(knee) if knee is not None else (a+foot)/2+nrm(np.cross(foot-a,(0,1,0)))*r*2
    blob(a,(r*1.9,r*1.2,r*1.7),m,ow=ow); tube([a,k,foot],[r*1.3,r*.95,r*.7,r*.62],m,ow=ow,n=24)
    for q in range(3): lock([k+(foot-a)*.05*q,k+nrm(k-(a+foot)/2)*r*(1.6+.4*q)+(a-foot)*.1,k+nrm(k-(a+foot)/2)*r*(2.2+.5*q)+(a-foot)*.3],r*.45,toon(C['fin'],grain=.1),ow=ow*.7,n=14)
    sp=nrm(spread);dn=nrm(down); blob(foot,(r*.95,r*.8,r*.75),m,ow=ow)
    for q in range(toes):
        u=(q/(toes-1)-.5)*2; e=nrm(sp*u*1.1+dn*(1-.45*abs(u))+A(0,-.35,0)); p=foot+e*r*1.5+sp*u*r*.3
        tube([foot,foot+e*r*.9-dn*r*.35,p],[r*.5,r*.42,r*.34],m,ow=ow,n=10); tube([p-e*r*.15,p+e*r*.55+dn*r*.1,p+e*r*.8+dn*r*.75],[r*.34,r*.22,.005],toon(C['claw'],grain=.02),ow=ow*.8,n=10)
def wing(root,wrist,tip,fall=(.3,0,-1),length=2.4,n=16,cols=(('#8a93a8','#dfe3ea','#ffffff'),('#6d7791','#b9c3d6','#eef2f8'),('#4a5372','#8f9cba','#d5dded')),rim=None,arm=None,ow=.045,y=0):
    """feathered wing: arm root->wrist->tip, three layers of feathers fanning from `fall` at the root to along the arm at the tip"""
    P,_=spline([root,wrist,tip],60); f0=nrm(fall); f1=nrm(A(tip)-A(wrist))
    for lay,(ln,w,cnt) in enumerate(((1,.17,n),(.62,.16,n),(.34,.13,n+2))):
        m=toon(cols[2-lay],rim,grain=.1)
        for i in range(cnt):
            t=i/(cnt-1); p=P[int(t*59)]; g=nrm(f0*(1-t**1.6)+f1*(t**1.6)+A(0,0,-.25*t)); l=length*ln*(.55+.75*t-.25*max(0,t-.8)/.2)
            p=p+A(0,-.16*lay-.012*i+y,0); s=np.cross(g,(0,1,0))
            tube([p,p+g*l*.5+s*l*.05,p+g*l*.85+s*l*.03,p+g*l-s*l*.02],[w*.5*length/2.4,w*length/2.4,w*.95*length/2.4,w*.3],m,ow=ow,n=14,seg=8,flat=.18,up=s)
    tube([A(root)+A(0,-.5+y,0),A(wrist)+A(0,-.5+y,0),A(tip)+A(0,-.5+y,0)],[.26*length/2.4,.2*length/2.4,.05],toon(arm or cols[0],rim),ow=ow)
# ---------- output
def render(name,bgra=False,engine='BLENDER_EEVEE',samples=16,grain=.022,out=None,ss=2):
    s=bpy.context.scene; out=out or HERE
    try: s.render.engine=engine
    except TypeError: s.render.engine='CYCLES'
    if s.render.engine=='CYCLES': s.cycles.samples=samples; s.cycles.use_denoising=False
    else:
        try: s.eevee.taa_render_samples=samples
        except Exception: pass
    s.view_settings.view_transform='Standard'; s.render.resolution_x=690*ss; s.render.resolution_y=412*ss; s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG'; raw=os.path.join(out,'_'+name+'_raw.png'); s.render.filepath=raw; bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(raw); a=np.zeros(690*412*ss*ss*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(412*ss,690*ss,4)[:,:,:3].reshape(412,ss,690,ss,3).mean((1,3))
    b=np.pad(a,((1,1),(1,1),(0,0)),'edge'); bl=(b[:-2,1:-1]+b[2:,1:-1]+b[1:-1,:-2]+b[1:-1,2:])/4; a=a+.35*(a-bl)
    g=np.random.default_rng(5); k=g.normal(0,1,(412,720)); fib=np.cumsum(k,1); fib=(fib[:,30:]-fib[:,:-30])/math.sqrt(30); a=a+(grain*.8*fib+grain*.7*g.normal(0,1,(412,690)))[:,:,None]; a=a*A(1,.985,.95)+A(.018,.012,.008); a=np.clip(a,0,1)
    o=bpy.data.images.new('o',690,412); q=np.ones((412,690,4),np.float32); q[:,:,:3]=a; o.pixels.foreach_set(q.ravel()); o.filepath_raw=os.path.join(out,name+'.png'); o.file_format='PNG'; o.save(); os.remove(raw)
    if bgra:
        z=(q[::-1]*255+.5).astype(np.uint8)[:,:,[2,1,0,3]]; open(os.path.join(HERE,'..','..','catalog',name+'.bgra'),'wb').write(z.tobytes())
    print('RENDERED',name,s.render.engine)
