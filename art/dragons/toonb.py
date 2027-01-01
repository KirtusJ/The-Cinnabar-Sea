# Plate B helpers: emission-only toon shading (no light noise), hull outlines.
import bpy, math, random, sys
sys.path[:0]=['\\\\?\\'+p for p in sys.path if p.endswith('site-packages') and not p.startswith('\\\\?')]  # long paths
import numpy as np
from mathutils import Vector, noise
from mathutils.bvhtree import BVHTree
V=Vector
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.world=bpy.data.worlds.new('w'); return s
def scale_img():
    n=128; im=np.zeros((n,n),float)
    yy,xx=np.mgrid[0:n,0:n]/n
    im[:]=-1
    for row in range(3,-2,-1):          # overlapping scallops, later rows over earlier
        for k in range(-1,3):
            cx=k+(.5 if row%2 else 0); cy=row*.5
            d=np.hypot((xx-cx)*1.0,(yy-cy)*1.05)
            m=(d<.56)&(yy>=cy-.02)
            im[m]=d[m]/.56
    v=np.where(im>.87,0.0,np.where(im>.6,1.0,.55))
    px=np.ones((n,n,4)); px[...,0]=px[...,1]=px[...,2]=v
    i=bpy.data.images.new('sc',n,n); i.colorspace_settings.name='Non-Color'
    i.pixels=px.ravel().tolist(); return i
def mat(name,stops,L=(-.4,-.6,.7),P=None,R=0,rim=None,nz=.12,ns=2.5,scales=None,line='#120a16',lift=0,fade=None,grad=None):
    """stops [(t,hex)] over N.L; P point light with reach R; rim [(dir,thr,hex)]; scales (nu,nv); fade (y0,y1,hex)"""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    N=t.nodes.new; K=t.links.new
    g=N('ShaderNodeNewGeometry')
    def M(op,a,b=None,c=None):
        n=N('ShaderNodeMath'); n.operation=op
        for i,x in enumerate((a,b,c)):
            if x is None: continue
            if isinstance(x,(int,float)): n.inputs[i].default_value=x
            else: K(x,n.inputs[i])
        return n.outputs[0]
    def dot(v):
        n=N('ShaderNodeVectorMath'); n.operation='DOT_PRODUCT'; K(g.outputs['Normal'],n.inputs[0])
        if isinstance(v,(tuple,list,Vector)): n.inputs[1].default_value=V(v).normalized()
        else: K(v,n.inputs[1])
        return n.outputs['Value']
    def mix(f,a,b):
        n=N('ShaderNodeMix'); n.data_type='RGBA'; K(f,n.inputs[0])
        for i,x in ((6,a),(7,b)):
            if isinstance(x,str): n.inputs[i].default_value=lin(x)
            else: K(x,n.inputs[i])
        return n.outputs[2]
    if P:
        s=N('ShaderNodeVectorMath'); s.operation='SUBTRACT'; s.inputs[0].default_value=P; K(g.outputs['Position'],s.inputs[1])
        ln=N('ShaderNodeVectorMath'); ln.operation='LENGTH'; K(s.outputs[0],ln.inputs[0])
        nn=N('ShaderNodeVectorMath'); nn.operation='NORMALIZE'; K(s.outputs[0],nn.inputs[0])
        val=M('MULTIPLY',dot(nn.outputs[0]),M('MAXIMUM',M('SUBTRACT',1,M('DIVIDE',ln.outputs['Value'],R)),0))
    else: val=dot(L)
    val=M('ADD',val,lift)
    if nz:
        n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=ns; n.inputs['Detail'].default_value=3
        K(g.outputs['Position'],n.inputs['Vector'])
        val=M('ADD',val,M('MULTIPLY',M('SUBTRACT',n.outputs[0],.5),nz*2))
    sc=None
    if scales:
        uv=N('ShaderNodeUVMap'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scales[0],scales[1],1)
        K(uv.outputs[0],mp.inputs[0]); im=N('ShaderNodeTexImage'); im.image=scale_img(); K(mp.outputs[0],im.inputs[0])
        sc=im.outputs[0]; val=M('ADD',val,M('MULTIPLY',M('SUBTRACT',sc,.6),.35))
    r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'
    e=r.color_ramp.elements
    st=[((a+1)/2,c) for a,c in stops]
    while len(e)<len(st): e.new(.5)
    for q,(a,c) in zip(e,st): q.position=max(0,min(1,a)); q.color=lin(c)
    K(M('DIVIDE',M('ADD',val,1),2),r.inputs[0]); col=r.outputs[0]
    for d,th,h in (rim or []): col=mix(M('GREATER_THAN',dot(d),th),col,h)
    if sc: col=mix(M('LESS_THAN',sc,.2),col,line)
    if fade:
        s=N('ShaderNodeSeparateXYZ'); K(g.outputs['Position'],s.inputs[0])
        ax=fade[3] if len(fade)>3 else 1
        f=N('ShaderNodeMapRange'); K(s.outputs[ax],f.inputs[0]); f.inputs[1].default_value=fade[0]; f.inputs[2].default_value=fade[1]
        col=mix(f.outputs[0],col,fade[2])
    em=N('ShaderNodeEmission'); K(col,em.inputs[0]); o=N('ShaderNodeOutputMaterial'); K(em.outputs[0],o.inputs[0]); return m
def flat(name,h,a=1,st=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    em=t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=lin(h); em.inputs[1].default_value=st
    o=t.nodes.new('ShaderNodeOutputMaterial'); s=em
    if a<1:
        tr=t.nodes.new('ShaderNodeBsdfTransparent'); s=t.nodes.new('ShaderNodeMixShader'); s.inputs[0].default_value=a
        t.links.new(tr.outputs[0],s.inputs[1]); t.links.new(em.outputs[0],s.inputs[2])
    t.links.new(s.outputs[0],o.inputs[0]); return m
_ink={}
def ink(h='#120a16'):
    if h in _ink:
        return _ink[h]
    m=bpy.data.materials.new('ink'); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    g=t.nodes.new('ShaderNodeNewGeometry'); em=t.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=lin(h)
    tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader'); o=t.nodes.new('ShaderNodeOutputMaterial')
    t.links.new(g.outputs['Backfacing'],mx.inputs[0]); t.links.new(em.outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0])
    _ink[h]=m; return m
def obj(vs,fs,m,ol=0,smooth=True,uv=None,inkc='#120a16'):
    me=bpy.data.meshes.new('m'); me.from_pydata([tuple(v) for v in vs],[],fs); me.update()
    o=bpy.data.objects.new('o',me); bpy.context.collection.objects.link(o); me.materials.append(m)
    if uv:
        l=me.uv_layers.new()
        for p in me.polygons:
            for k,li in enumerate(p.loop_indices): l.data[li].uv=uv[p.index][k]
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if ol:
        me.materials.append(ink(inkc)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=ol; s.offset=1
        s.use_flip_normals=True; s.use_rim=False; s.material_offset=1
    return o
def cr(pts,n):
    P=[V(p) for p in pts]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]
    for i in range(1,len(P)-2):
        for k in range(n):
            t=k/n;a,b,c,d=P[i-1:i+3]
            out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return out+[P[-2]]
def tube(path,rad,m,ol=0,seg=28,ends=True,flatz=1,up=(0,0,1),inkc='#120a16'):
    """rad: number, list or f(t). u=0.. around from 'up', v by length/radius"""
    P=[V(p) for p in path]; n=len(P); f=rad if callable(rad) else ((lambda t:rad) if isinstance(rad,(int,float)) else (lambda t:rad[min(n-1,int(round(t*(n-1))))]))
    vs=[];vv=[];acc=0;fr=[]
    for i,p in enumerate(P):
        T=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized(); S=T.cross(V(up))
        if S.length<1e-3: S=T.cross(V((0,1,0)))
        S.normalize(); U=S.cross(T).normalized(); r=max(f(i/(n-1)),1e-4)
        if i: acc+=(p-P[i-1]).length/max(r,.01)
        vv.append(acc); fr.append((p,T,S,U,r))
        for k in range(seg):
            a=2*math.pi*k/seg; vs.append(p+(U*math.cos(a)*flatz+S*math.sin(a))*r)
    fs=[];uv=[]
    for i in range(n-1):
        for k in range(seg):
            k2=(k+1)%seg; fs.append((i*seg+k,i*seg+k2,(i+1)*seg+k2,(i+1)*seg+k)[::-1])
            uv.append([(k/seg,vv[i]),((k+1)/seg,vv[i]),((k+1)/seg,vv[i+1]),(k/seg,vv[i+1])][::-1])
    if ends:
        fs.append(tuple(range(seg))); uv.append([(0,0)]*seg); fs.append(tuple((n-1)*seg+k for k in range(seg))[::-1]); uv.append([(0,0)]*seg)
    o=obj(vs,fs,m,ol,True,uv,inkc); o['n']=0; return o,fr
def ball(c,r,m,ol=0,seg=32,fn=None,rot=None,inkc='#120a16'):
    c=V(c); r=(r,r,r) if isinstance(r,(int,float)) else r; vs=[];fs=[];h=seg//2
    for i in range(h+1):
        for k in range(seg):
            a=math.pi*i/h;b=2*math.pi*k/seg
            p=V((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)))
            if fn: p=p*fn(p)
            p=V((p.x*r[0],p.y*r[1],p.z*r[2]))
            if rot: p.rotate(rot)
            vs.append(c+p)
    for i in range(h):
        for k in range(seg):
            k2=(k+1)%seg; fs.append((i*seg+k,(i+1)*seg+k,(i+1)*seg+k2,i*seg+k2))
    o=obj(vs,fs,m,ol,True,None,inkc); return o
def cone(a,b,r,m,ol=0,seg=8): return tube([a,V(a).lerp(V(b),.5),b],[r,r*.55,.002],m,ol,seg)[0]
def box(c,s,m,ol=0,rz=0):
    c=V(c);x,y,z=s;vs=[]
    for a in(-1,1):
        for b in(-1,1):
            for d in(-1,1):
                p=V((a*x/2,b*y/2,d*z/2)); ca,sa=math.cos(rz),math.sin(rz); vs.append(c+V((p.x*ca-p.y*sa,p.x*sa+p.y*ca,p.z)))
    return obj(vs,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,ol,False)
def poly(pts,y,m):  # flat card facing camera at depth y
    return obj([(x,y,z) for x,z in pts],[tuple(range(len(pts)))],m,0,False)
class Skin:
    """conform flat drawing onto a mesh seen from -y"""
    def __init__(s,o):
        me=o.data; s.b=BVHTree.FromPolygons([v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons])
    def at(s,x,z,off=.01):
        h=s.b.ray_cast(V((x,-50,z)),V((0,1,0)))
        if h[0] is None:
            h=s.b.find_nearest(V((x,-.3,z))); 
        n=h[1] if h[1].y<0 else -h[1]; return h[0]+V((0,-1,0))*off*.5+n*off*.5
    def blob(s,c,rf,m,off=.01,rings=10,seg=64):
        vs=[s.at(c[0],c[1],off)];fs=[]
        for i in range(1,rings+1):
            for k in range(seg):
                a=2*math.pi*k/seg; q=rf(a); q=(q,q) if isinstance(q,(int,float)) else q
                vs.append(s.at(c[0]+q[0]*math.cos(a)*i/rings,c[1]+q[1]*math.sin(a)*i/rings,off))
        for k in range(seg): fs.append((0,1+k,1+(k+1)%seg))
        for i in range(rings-1):
            for k in range(seg):
                k2=(k+1)%seg; fs.append((1+i*seg+k,1+(i+1)*seg+k,1+(i+1)*seg+k2,1+i*seg+k2))
        return obj(vs,fs,m,0,True)
    def line(s,pts,w,m,off=.012,taper=True):
        P=cr([(x,0,z) for x,z in pts],12); Q=[s.at(p.x,p.z,off) for p in P]
        return tube(Q,(lambda t:w*(math.sin(math.pi*min(max(t,.02),.98))**.5)) if taper else w,m,0,10)
def sky(stops,z0,z1,y,w=60,arcs=None):
    m=mat('sky',[(-1,'#000000')],nz=0); t=m.node_tree; N=t.nodes.new;K=t.links.new
    g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); K(g.outputs['Position'],s.inputs[0])
    f=N('ShaderNodeMapRange'); f.inputs[1].default_value=z0; f.inputs[2].default_value=z1; K(s.outputs[2],f.inputs[0])
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.35; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35,1,2.2); K(g.outputs['Position'],mp.inputs[0]); K(mp.outputs[0],n.inputs['Vector'])
    a=N('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; K(n.outputs[0],a.inputs[0]); a.inputs[1].default_value=.3; a.inputs[2].default_value=-.15
    b=N('ShaderNodeMath'); K(a.outputs[0],b.inputs[0]); K(f.outputs[0],b.inputs[1])
    r=N('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for q,(p,c) in zip(e,stops): q.position=p;q.color=lin(c)
    K(b.outputs[0],r.inputs[0]); em=[x for x in t.nodes if x.type=='EMISSION'][0]; K(r.outputs[0],em.inputs[0])
    return obj([(-w,y,z0-20),(w,y,z0-20),(w,y,z1+30),(-w,y,z1+30)],[(0,1,2,3)],m,0,False)
def cloud(c,w,m,ol=.03,seed=0,h=.35,n=9,line=None):
    r=random.Random(seed)
    for i in range(n):
        t=(i+.5)/n*2-1; rr=w*(.16+.17*(1-t*t))*r.uniform(.8,1.25)
        ball((c[0]+t*w,c[1]+r.uniform(-.1,.1),c[2]+rr*h*.6*r.uniform(.4,1.6)),(rr,rr*.5,rr*(h+.45)),m,ol,24)
        if line and i%2==0: spiral((c[0]+t*w,c[1]-rr*.56,c[2]+rr*.35),rr*.5,line,w*.008)
def spiral(c,r,m,w,turn=1.6):
    P=[(c[0]+r*(1-t)*math.cos(t*turn*6.283),c[1],c[2]+r*(1-t)*math.sin(t*turn*6.283)) for t in [i/50*.9 for i in range(51)]]
    return tube(P,w,m,0,6)[0]
def ring(c,r,w,m,a0=0,a1=360,n=120):
    vs=[];fs=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n)
        for q in(r-w/2,r+w/2): vs.append((c[0]+q*math.cos(a),c[1],c[2]+q*math.sin(a)))
    for i in range(n): fs.append((2*i,2*i+1,2*i+3,2*i+2))
    return obj(vs,fs,m,0,False)
def ridge(y,base,amp,seed,m,w=16,n=70,bot=-6,f=.5):
    r=random.Random(seed);pts=[]
    for i in range(n+1):
        x=-w+2*w*i/n; h=base+amp*(noise.ridged_multi_fractal(V((x*f*.5,seed*7.3,0)),.9,2,4,1,2)-.9); pts.append((x,y,h))
    vs=pts+[(p[0],y,bot) for p in pts]; k=n+1
    return obj(vs,[(i,i+1,k+i+1,k+i) for i in range(n)],m,0,False)
def rock(c,r,m,ol=.02,seed=0,amp=.35,seg=14):
    def fn(p): return 1+amp*noise.noise(p*1.6+V((seed*3.1,0,seed)))*2
    o=ball(c,r,m,ol,seg,fn); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons)); return o
def figure(c,h,m,ol=0,lean=0,face=None,hat=True,arms=None,bow=0):
    """robed figure; bow 0..1 bends forward toward +x*sign(lean)"""
    c=V(c); top=c+V((lean*h,0,h*(1-.45*abs(bow))+0)); mid=c+V((lean*h*.25,0,h*.55))
    tube([c,c.lerp(mid,.5),mid,mid.lerp(top,.55)],[h*.24,h*.2,h*.15,h*.08],m,ol,10)
    hd=mid.lerp(top,.78); ball(hd,h*.14,face or m,ol,12)
    for s in(-1,1): ball(hd+V((s*h*.1,0,h*.12)),h*.05,m,0,8)
    if arms:
        for a in arms: tube([mid.lerp(top,.35),mid+V((a[0]*h*.5,0,a[1]*h*.5)),mid+V((a[0]*h,0,a[1]*h))],h*.05,m,0,6)
def render(path,cam,look,hv,w=1380,h=824,samples=12):
    """hv: vertical half extent at look distance"""
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o)
    o.location=cam; d=V(look)-V(cam); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    c.sensor_fit='VERTICAL'; c.angle=2*math.atan(hv/d.length); c.clip_end=500; s.camera=o
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=samples; s.cycles.use_denoising=False; s.cycles.use_adaptive_sampling=False
    s.cycles.max_bounces=0; s.cycles.transparent_max_bounces=40; s.cycles.pixel_filter_type='BLACKMAN_HARRIS'
    s.render.resolution_x=w; s.render.resolution_y=h; s.view_settings.view_transform='Standard'
    s.render.filepath=path; s.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
