"""The Night Kitchen | The Cinnabar Sea. A miniature neighbourhood after dark.
Run in an empty directory under Python with bpy 4.5 or Blender 4.5 in background mode.
Geometry, materials and lighting are self-contained. Some utility routines adapted
from the counting locks scene in the first edition. No external art.
"""
import os, sys, math, random
from math import pi, cos, sin, sqrt
from pathlib import Path
import bpy
from mathutils import Vector as V
rng=random.Random(1523)
pick=rng.choice
rand=rng.uniform
root=Path.cwd()
preview=int(os.environ.get('PREVIEW','0'))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name='The Night Kitchen'
sc.render.engine='CYCLES'
sc.cycles.samples=3 if preview else 9
sc.cycles.use_adaptive_sampling=True
sc.cycles.adaptive_threshold=.05
sc.cycles.adaptive_min_samples=4 if not preview else 1
sc.cycles.use_denoising=True
sc.cycles.max_bounces=3
sc.cycles.diffuse_bounces=1
sc.cycles.glossy_bounces=2
sc.cycles.seed=707
sc.render.threads_mode='FIXED'
sc.render.threads=3
sc.render.resolution_percentage=100
sc.render.resolution_x,sc.render.resolution_y=(630,420) if preview else (1200,800)
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=.32
world=bpy.data.worlds.new('Below the street')
sc.world=world
world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.045,.078,.175,1)
world.node_tree.nodes['Background'].inputs[1].default_value=.78
def rgba(txt):
    return (*(pow(int(txt[i:i+2],16)/255,2.2) for i in (0,2,4)),1)
mats={}
def mat(key,hex,rough=.74,metal=0,lit=0):
    m=bpy.data.materials.new(key)
    m.diffuse_color=rgba(hex)
    m.use_nodes=True
    node=m.node_tree.nodes.get('Principled BSDF')
    node.inputs['Base Color'].default_value=m.diffuse_color
    node.inputs['Roughness'].default_value=rough
    node.inputs['Metallic'].default_value=metal
    if lit:
        node.inputs['Emission Color'].default_value=m.diffuse_color
        node.inputs['Emission Strength'].default_value=lit
        node.inputs['Emission Color'].default_value=rgba(hex)
        if lit>1:
            m.cycles.emission_sampling='NONE'
    mats[key]=m
for k,c in dict(ink='0d1824',black='101923',stone='354052',blue='3a5567',lead='293652',grout='192436',brick='735557',pave='798895',rock='222c34',ash='62798d',ivory='facd8d',rice='ffe7c0',beam='412033',cedar='593132',plank='89533d',wine='812231',red='c63329',rust='a1422d',cherry='ed4e3e',hat='e59247',swamp='16343f',teal='185661',jade='226b6b',ridge='367976',bottle='39c2a7',lilac='99577c',plum='63235a',orchid='d87892',green='468160',leaf='8bb065',bark='331b23',wax='d10a26',coal='101a1c').items():mat(k,c)
mat('gold','f29637',.32,.5,.25)
mat('enamel','ffd26d',.31,.46,.42)
mat('fire','ff981c',.51,0,5.96)
mat('lamp','ff4d12',.45,0,4.2)
mat('silk','ff8c29',.71,0,1.78)
mat('whitehot','ffe293',.56,0,5)
mat('amber','ff6016',.42,0,1.4)
mat('neon','56ffdd',.42,0,2.2)
mat('poppy','ff3d75',.54,0,1)
mat('pearl','f4ecbc',.5,0,.665)
mat('water','073748',.18,.32,.15)
mat('water2','074e58',.15,.3,.1)
mat('foam','40b8bc',.33,.33,.78)
mat('mist','2d9baf',.33,0,1.6)
group=None
def section(title):
    global group
    group=bpy.data.collections.new(title)
    sc.collection.children.link(group)
section('01  |  The well of stars')
verts=[];faces=[];ids=[]
def poly(vs,fs,k):
    n=len(verts);verts.extend(vs)
    faces.extend(tuple(i+n for i in f) for f in fs)
    ids.extend([k]*len(fs))
def plane(v,k):
    poly(v,[range(len(v))],k)
def finish(label):
    if not faces:return
    mesh=bpy.data.meshes.new(label)
    mesh.from_pydata(verts,[],faces)
    idx={k:i for i,k in enumerate(dict.fromkeys(ids))}
    for k in idx:mesh.materials.append(mats[k])
    mesh.polygons.foreach_set('material_index',[idx[i] for i in ids])
    mesh.update()
    o=bpy.data.objects.new(label,mesh)
    group.objects.link(o)
    faces.clear();verts.clear();ids.clear()
    return o
def box(x,y,z,a,b,c,k,r=0):
    cr=cos(r);sr=sin(r)
    v=[(x+i*a*cr/2-j*b*sr/2,y+i*a*sr/2+j*b*cr/2,z+l*c/2) for l in (-1,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    solid(v,k)
def solid(v,k):
    poly(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],k)
def rod(p,q,r,k,n=8,end=None):
    d=V(q)-V(p)
    if d.length<1e-5:return
    a=d.orthogonal().normalized(); b=d.normalized().cross(a)
    v=[V(origin)+rad*(cos(i*2*pi/n)*a+sin(i*2*pi/n)*b) for origin,rad in ((p,r),(q,r if end is None else end)) for i in range(n)]
    fs=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    poly(v,fs+[tuple(reversed(range(n))),tuple(range(n,2*n))],k)
def zrod(x,y,z,r,h,k,t=None,n=10):rod((x,y,z),(x,y,z+h),r,k,n,t)
def chain(p,q,sag,k='ink',th=.017,lamps=0):
    a=V(p);b=V(q)
    def path(t):return a+(b-a)*t - V((0,0,4*sag*t*(1-t)))
    for i in range(23):rod(path(i/23),path((i+1)/23),th,k,5)
    for i in range(1,lamps+1):
        u=path(i/(lamps+1))
        lantern(*u,.14 if i%3 else .18,i%2)
def lamp(pos,power,col='ff9546',size=.55,name='Lantern spill',kind='POINT',aim=None):
    l=bpy.data.lights.new(name,kind)
    l.color=rgba(col)[:3];l.energy=power
    ob=bpy.data.objects.new(name,l);ob.location=pos;group.objects.link(ob)
    if kind=='POINT':l.shadow_soft_size=size
    if kind=='AREA':l.shape='DISK';l.size=size
    if aim is not None:ob.rotation_euler=(V(aim)-V(pos)).to_track_quat('-Z','Y').to_euler()
    return ob
def lantern(x,y,z,r=.24,style=0):
    z-=r*.25
    hot=['fire','lamp','neon','whitehot'][style]
    rim=['lamp','amber','jade','fire'][style]
    zrod(x,y,z,r*.18,r*.50,'black')
    zrod(x,y,z-r*.16,r*.56,r*.16,'gold')
    zrod(x,y,z-r*.65,r,r*.5,rim,r*.60)
    zrod(x,y,z-r*1.55,r,r*.91,hot)
    zrod(x,y,z-r*2.05,r*.58,r*.51,rim,r)
    zrod(x,y,z-r*2.21,r*.54,r*.16,'gold')
    zrod(x,y,z-r*2.96,r*.09,r*.75,'cherry')
    for j in (.64,1.1,1.55):zrod(x,y,z-r*j,r*1.02,r*.05,'red')
def arch(x,y,z,ra,rb,depth,n,palette,lo=0,hi=pi):
    for i in range(n):
        t=lo+(hi-lo)*i/n+.001
        u=lo+(hi-lo)*(i+1)/n-.001
        v=[(x+r*cos(a),s,z+r*sin(a)) for s in (y+depth/2,y-depth/2) for r,a in ((ra,t),(rb,t),(rb,u),(ra,u))]
        solid(v,pick(palette))
def stairs(x,y,z,dx,dy,w,h,count,k='pave'):
    for i in range(count):
        dz=z+i*h
        box(x+dx*i,y+dy*i,dz*.5,w if dy else abs(dx),w if dx else abs(dy),dz,k)
        box(x+dx*i,y+dy*i,dz-.02,w+.06 if dy else abs(dx)+.04,w+.06 if dx else abs(dy)+.04,.05,'ash')
def roof(x,y,z,w,d,h,colors=('teal','swamp','teal','jade'),edges='ridge',trim='gold'):
    # Each tile course rises at the ridge, and each corner curves up at its tail.
    a=w/2;b=d/2;ridge=max(.02,a-.94*b)
    for side in range(4):
        n=round((w if side%2==0 else d)/.205)
        def pt(t,u):
            line=(1-u)**1.66
            A=(1-u)*ridge+a*u;B=u*b
            X,Y=((t*A,-B),(A,t*B),(-t*A,B),(-A,-t*B))[side]
            up=.165*abs(t)**4*u+.23*u**3*abs(t)**4
            Z=z+line*h+up
            return V((x+X,y+Y,Z))
        for i in range(n):
            ta=-1+2*i/n;tb=ta+2/n
            tile=pick(colors)
            for j in range(6):
                u=j/6;v=(j+1)/6
                points=[pt(ta,u),pt(tb,u),pt(tb,v),pt(ta,v)]
                plane(points[::-1],tile)
                rod(points[0],points[3],.041,edges,6)
                if j==5:
                    rod(points[3],points[2],.084,edges,6)
                    rod(points[3]-(V((0,0,.127))),points[2]-V((0,0,.127)),.063,trim,6)
                    rod(points[3]-V((0,0,.25)),points[2]-V((0,0,.25)),.082,'red',6)
                    if not i%2:rod(points[3]-(V((0,0,.3))),pt(ta,.58),.066,'cedar',5)
        for j in range(6):
            rod(pt(1,j/6),pt(1,(j+1)/6),.106,trim,7)
        corner=pt(1,1)
        end=corner+V((corner.x-x,corner.y-y,0))*.11+V((0,0,.3))
        rod(corner,end,.11,trim,7,.03)
        lantern(*corner,.145,1)
    rod((x-ridge-.14,y,z+h),(x+ridge+.14,y,z+h),.16,edges,8)
    for s in (-1,1):
        zrod(x+s*ridge,y,z+h,.115,.3,trim,.035)
def letter(x,y,z,w,side='front',cloth='rice',flap='red'):
    d=w*.315
    if side=='front':
        box(x,y,z,w,.05,d*2,cloth)
        for k in (-1,1):rod((x,y-.04,z-d*.34),(x+k*w*.5,y-.04,z+d*.94),.032*w,flap)
        rod((x,y-.05,z-d*.34),(x,y-.1,z-d*.34),w*.072,'wax')
    else:
        box(x,y,z,.05,w,d*2,cloth)
        for k in (-1,1):rod((x+.04,y,z-d*.34),(x+.04,y+k*w*.5,z+d*.94),.032*w,flap)
        rod((x+.05,y,z-d*.34),(x+.1,y,z-d*.34),w*.072,'wax')
def fen(x,y,z,w,h,right=False,no=3,shade='silk'):
    box(x,y,z,.081 if right else w,w if right else .081,h,'cedar')
    for i in range(no):
        d=w/no*(i+.5)-w/2
        c=pick([shade,shade,'amber','silk']) if shade!='neon' else shade
        box(x+(.05 if right else d),y+(d if right else -.05),z,.055 if right else w/no-.055,w/no-.055 if right else .055,h-.12,c)
    for i in range(2):
        box(x+(.1 if right else 0),y+(0 if right else -.1),z+h*(.21+i*.10),.026 if right else w,w if right else .026,.034,'cedar')
def building(label,x,y,z,w,d,h,n=2,posting=False,alt=False):
    for l in range(n):
        H=h*(1-.06*l)
        box(x,y,z+.5*H,w,d,H,'wine' if posting else 'beam')
        box(x,y,z+.07,w+.35,d+.35,.155,'ink')
        pw=max(2,round(w/1.48));pd=max(2,round(d/1.32))
        for i in range(pw):
            bx=x-w/2+w/pw*(i+.5)
            fen(bx,y-d/2-.04,z+.57*H,w/pw*.83,H*.58,no=4)
            if l==0 and i%2:
                lantern(bx,y-d/2-.43,z+H-.04,.23,i%3==0)
        for i in range(pd):
            by=y-d/2+d/pd*(i+.5)
            fen(x+w/2+.04,by,z+.57*H,d/pd*.80,H*.58,True)
        for i in range(pw+pd+1):
            xx=x-w/2+w/min(pw,999)*min(pw,i)
            yy=y-d/2+d/pd*max(0,i-pw)
            zrod(xx,yy,z,.123,H,'red' if posting else 'rust')
            for zz in (z+.25,z+H-.33):zrod(xx,yy,zz,.129,.088,'gold')
        for p in (z+.25,z+H-.2):
            box(x,y,p,w+.17,d+.17,.14,'red')
            box(x,y,p+.084,w+.17,d+.175,.035,'gold')
        rt=1.15 if l<n-1 else 1.5
        if alt:
            roof(x,y,z+H,w+1.36,d+1.3,rt,['rust','wine','brick','red'],'rust','gold')
        else:
            roof(x,y,z+H,w+1.36,d+1.3,rt)
        if posting and l==1:
            box(x,y-d*.5-.21,z+H*.57,1.65,.15,1.19,'red')
            box(x,y-d*.5-.31,z+H*.57,1.52,.09,1.02,'wine')
            letter(x,y-d*.5-.39,z+H*.57,1.16,cloth='enamel',flap='wine')
            box(x+w*.5+.21,y,z+H*.57,.14,1.48,1.08,'red')
            letter(x+w*.5+.32,y,z+H*.57,1.05,'side',cloth='enamel',flap='wine')
        z+=H+.49;w*=.8;d*=.84
        finish(label+' / storey '+str(l+1))
def ell(x,y,z,a,b,c,k,r=0,n=9,rows=6):
    v=[];fs=[]
    for j in range(rows+1):
        p=(j/rows-.5)*pi
        for i in range(n):
            u=2*pi*i/n
            X=cos(u)*cos(p)*a;Y=sin(u)*cos(p)*b
            v.append((x+X*cos(r)-Y*sin(r),y+Y*cos(r)+X*sin(r),z+c*sin(p)))
            if j==rows:continue
            ix=j*n+i;nxt=j*n+(i+1)%n
            fs.append((ix,nxt,nxt+n,ix+n))
    poly(v,fs,k)
def pots(x,y,z,c='teal',h=.54,cork='hat',label=True):
    for lower,upper,rb,rt in ((0,.15,.286,.365),(.15,.625,.365,.365),(.625,.783,.365,.215),(.783,.866,.215,.234),(.866,.915,.27,.26)):
        zrod(x,y,z+h*lower,h*rb,h*(upper-lower),c,h*rt)
    zrod(x,y,z+h*.898,h*.224,h*.097,cork)
    if label:
        box(x,y-h*.358,z+h*.441,h*.325,.016,h*.33,'ivory',0)
        box(x,y-h*.383,z+h*.433,h*.154,.016,h*.148,'wax',0)
def scales(x,y,z,s=1):
    zrod(x,y,z,.173*s,.083*s,'gold',.118*s)
    zrod(x,y,z,.033*s,.665*s,'gold')
    rod((x-.36*s,y,z+.55*s),(x+.36*s,y,z+.61*s),.031*s,'enamel')
    for t in (-1,1):
        bx=x+t*.326*s
        for i in range(3):
            a=i*2*pi/3
            rod((bx,y,z+(.58+t*.027)*s),(bx+.173*s*cos(a),y+.173*s*sin(a),z+(.211+t*.029)*s),.009*s,'hat')
        zrod(bx,y,z+(.137+t*.029)*s,.123*s,.078*s,'gold',.199*s)
def basket(x,y,z,r=.43,col='cherry',sealed=False):
    zrod(x,y,z,.81*r,.866*r,'plank',r)
    for f in (.11,.639,.819):zrod(x,y,z+f*r,(.86+.2*f)*r,.09*r,'hat')
    if sealed:
        zrod(x,y,z+.91*r,.955*r,.044*r,'cedar')
    else:
        for i in range(18):
            t=i*2.4;dist=r*.18*sqrt(i)
            ell(x+cos(t)*dist,y+sin(t)*dist,z+1.29*r-.57*dist,.242*r,.231*r,.235*r,col,0,6,4)
def greenery(x,y,z,h):
    pots(x,y,z,'rust',h*.64,label=False)
    for i in range(19):
        t=i*pi*.755
        a=rand(.19,.62)*h;b=rand(.20,.71)*h
        p=V((x,y,z+h*.55));m=p+V((a*cos(t)*.38,a*sin(t)*.38,b*.86))
        tip=p+V((a*cos(t),a*sin(t),b))
        w=V((-.078*h*sin(t),.078*h*cos(t),0))
        plane([p,m-w,tip,m+w],pick(['jade','leaf','green','teal']))
def photo(name,point,focus,focal,aperture):
    c=bpy.data.cameras.new(name)
    o=bpy.data.objects.new(name,c)
    group.objects.link(o)
    o.location=V(point)
    o.rotation_euler=(V(focus)-o.location).to_track_quat('-Z','Y').to_euler()
    c.lens=focal
    c.dof.use_dof=True
    c.dof.focus_distance=(V(focus)-o.location).length
    c.dof.aperture_fstop=aperture
    return o


from mathutils import Matrix as M
from math import radians
from contextlib import contextmanager
@contextmanager
def move(center,yaw=0,s=1,tilt=0,nod=0):
    base=len(verts)
    yield
    A=M.Rotation(yaw,3,'Z') @ M.Rotation(tilt,3,'Y') @ M.Rotation(nod,3,'X')
    verts[base:]=[V(center)+(A@V(v))*s for v in verts[base:]]
def ball(pos,r,color,n=12):
    ell(*pos,r,r,r,color,0,n,max(4,n//2))
def path(points,r,color,n=7,cap=False):
    for p,q in zip(points,points[1:]):rod(p,q,r,color,n)
    if cap:
        for p in points:ball(p,r,color,n)
def hoop(x,y,z,r,w,k,vertical=False,n=24):
    path([(x+r*cos(i*2*pi/n),y if vertical else y+r*sin(i*2*pi/n),z+r*sin(i*2*pi/n) if vertical else z) for i in range(n+1)],w,k,7)
def disk(x,y,z,r,t,k,n=18):
    rod((x,y,z),(x,y-t,z),r,k,n)
def spark(x,y,z,w,k='enamel',a=0):
    for i in range(4):
        ang=pi*i/2+a
        s=w*(.93 if i%2 else .56)
        pt=lambda u,v:(x+u*cos(ang)-v*sin(ang),y,z+u*sin(ang)+v*cos(ang))
        plane([pt(0,0),pt(.16*w,-.16*w),pt(s,0),pt(.16*w,.16*w)],k)
def bud(x,y,z,r,c='flame',core='marigold'):
    for i in range(5):
        a=i*math.tau/5
        ell(x+.55*r*cos(a),y,z+.55*r*sin(a),.47*r,.23*r,.47*r,c,0,7,4)
    ball((x,y-.23*r,z),r*.36,core,7)
def grain(x,y,z,w,d,t,k='oak'):
    box(x,y,z,w,d,t,k)
    for i in range(round(4*w)):
        box(x+rand(-.43,.43)*w,y+rand(-.43,.43)*d,z+t*.501,rand(.019,.098)*w,rand(.01,.022)*d,.004,pick(['walnut','plank']))
for k,c,r,m,e in [('fur','fff4d9',.82,0,0),('char','0f121d',.7,0,0),('bean','140e13',.23,0,0),('pupil','1c0e17',.06,0,0),('lash','231316',.61,0,0),('iris','a6511b',.25,0,.27),('cider','f8ae4d',.45,0,.08),('coral','ff9789',.79,0,.04),('butter','ffd486',.8,0,0),('ear','77454b',.74,0,.065),('speck','fffde9',.42,0,2.8),('sherry','910f2d',.72,0,0),('firework','fc3916',.61,0,.082),('marigold','ffb02c',.75,0,.08),('linen','f9e2b4',.73,0,0),('sea','0b8f9a',.73,0,0),('turq','68daca',.74,0,.12),('indigo','214068',.73,0,0),('rose','e85180',.65,0,.07),('flame','ff5b4f',.7,0,.16),('dyer','233557',.61,0,0),('cobalt','26549e',.64,0,0),('walnut','592a24',.77,0,0),('oak','ba6941',.66,0,0),('bamboo','e69753',.69,0,0),('caramel','9b4821',.68,0,0),('brass','ffb73d',.33,.61,.18),('saffron','fcb03a',.31,.32,.25),('broth','b65818',.16,0,.031),('bone','ebefe8',.19,0,0),('bright','fff8e5',.65,0,.37),('tiger','fe8429',.61,0,.15),('crimson','df1722',.64,0,.08),('tealglass','146753',.18,.17,0),('lapis','0d4c7f',.29,.07,.05),('scales','ffbe28',.54,0,.69),('orange','ed5812',.65,0,.11),('paper','ffc455',.73,0,1.39),('star','ffd664',.42,0,2.42),('lilac2','a56ac2',.8,0,.08),('night','112842',.8,0,0),('duck','50a998',.8,0,0),('sunflower','efbb29',.74,0,0),('silkred','f73b22',.8,0,.18),('leaf2','7ea657',.75,0,0),('puddle','205268',.16,.22,0),('redlight','f82123',.61,0,1.89)]:
    mat(k,c,r,m,e)
def paper_steam(x,y,z,h):
    # Narrow tapering strips cut from lit translucent material.
    if 'steam' not in mats:
        m=bpy.data.materials.new('Rice steam')
        m.use_nodes=True
        t=m.node_tree
        t.nodes.clear()
        trans=t.nodes.new('ShaderNodeBsdfTransparent')
        em=t.nodes.new('ShaderNodeEmission')
        em.inputs['Color'].default_value=(1,.82,.63,1)
        em.inputs['Strength'].default_value=1.9
        mix=t.nodes.new('ShaderNodeMixShader')
        mix.inputs[0].default_value=.172
        t.links.new(trans.outputs[0],mix.inputs[1]);t.links.new(em.outputs[0],mix.inputs[2])
        out=t.nodes.new('ShaderNodeOutputMaterial')
        t.links.new(mix.outputs[0],out.inputs[0])
        mats['steam']=m
    a=rand(-1,1)
    for i in range(26):
        def point(t,s):return (x+h*(.16*t+.064*sin(a+t*2*pi)+s*.042*sin(t*pi)**.7),y+h*t*.13,z+h*t)
        plane([point(i/26,-1),point(i/26,1),point((i+1)/26,1),point((i+1)/26,-1)],'steam')


def head(role,cloth,trim,look):
    # All measurements are local to the center of the skull.
    dark='char'
    for sign in (-1,1):
        ell(.402*sign,-.005,.342,.202,.138,.204,dark,0,16,10)
        ell(.408*sign,-.091,.35,.136,.057,.136,'ear',0,14,10)
        ell(.41*sign,-.128,.318,.093,.026,.09,'coral',0,14,10)
    ell(0,0,0,.56,.497,.492,'fur',0,28,18)
    for s in (-1,1):
        # Cheeks and dark patches.
        ell(.247*s,-.288,-.126,.26,.157,.194,'fur',0,16,10)
        with move((.244*s,-.39,-.012),s*.29,1,-s*.5):
            ell(0,0,0,.164,.124,.224,dark,0,17,12)
        ell(.367*s,-.419,-.157,.074,.024,.036,'coral',s*.32,13,6)
        if role=='cook':
            pts=[(s*(.205+.085*t),-.526+.018*t,.014-.029*t*t) for t in [i/4 for i in range(-4,5)]]
            path(pts,.015,'cider',8)
        else:
            eye=.207*s
            ell(eye,-.498,.002,.101,.046,.112,'lash',0,16,12)
            ell(eye,-.515,.004,.091,.042,.102,'iris',0,17,11)
            ell(eye+.015*look,-.535,.013,.073,.032,.085,'pupil',0,17,11)
            ell(eye-.022+.015*look,-.566,.056,.029,.009,.03,'speck',0,10,7)
            ell(eye+.044+.014*look,-.564,.016,.011,.005,.011,'bright',0,9,6)
            ell(eye-.035,-.552,-.065,.024,.006,.009,'cider',0,10,5)
        path([(s*.118,-.437,.21),(s*.171,-.406,.245),(s*.211,-.394,.238)],.014,'walnut',7)
    ell(0,-.465,-.135,.203,.119,.138,'linen',0,20,12)
    if role in ('cook','child'):
        ell(0,-.578,-.19,.063,.016,.051 if role=='cook' else .064,'lash',0,16,10)
        ell(0,-.59,-.211,.044,.007,.018,'flame',0,14,9)
    else:
        for s in (-1,1):
            path([(0,-.581,-.149),(s*.029,-.58,-.174),(s*.059,-.575,-.17),(s*.081,-.571,-.146)],.007,'walnut')
    ell(0,-.582,-.091,.089,.056,.063,'bean',0,17,11)
    ell(0,-.636,-.083,.047,.003,.021,'ear',0,13,7)
    ell(-.033,-.631,-.064,.012,.004,.008,'bright',0,10,5)
    if role=='cook':
        # A streak of flour, festive forehead cloth.
        for t in range(5):
            ball((.386-.011*t,-.455-.009*t,-.131-.011*t),.015,'bright',7)
        zrod(0,0,.242,.492,.113,'sherry',.413,24)
        zrod(0,0,.254,.489,.087,'silkred',.434,24)
        for a in range(-5,6):
            t=a*.24
            with move((.465*sin(t),-.465*cos(t),.298),t,1,.76):
                box(0,0,0,.046,.013,.046,'enamel')
        ball((-.417,.175,.34),.087,'red')
        for pt in [(-.71,.16,.265),(-.678,.31,.136)]:
            rod((-.442,.169,.314),pt,.042,'red',5,.087)
        # Small white pleated cook's cap.
        zrod(0,.059,.368,.288,.114,'linen',.309,20)
        for j in range(7):
            t=math.tau*j/7
            ell(.182*sin(t),.182*cos(t)+.059,.493,.144,.144,.132,'fur',0,14,8)
        ell(0,.056,.503,.185,.186,.14,'fur',0,16,9)
    if role=='tailor':
        for s in (-1,1):
            hoop(.212*s,-.584,-.023,.158,.014,'brass',True,25)
            path([(.357*s,-.583,.006),(.445*s,-.472,.04),(.494*s,-.09,.162)],.012,'brass')
            rod((s*.119,-.579,.09),(s*.17,-.597,.112),.012,'speck')
            for j in range(3):
                rod((s*.384,-.455,-.101-j*.03),(s*.428,-.41,-.119-j*.024),.005,'ear')
        path([(-.051,-.588,-.019),(0,-.603,.01),(.051,-.588,-.019)],.013,'gold')
        # Two jade hairpins through a high bun.
        ell(.12,.214,.412,.204,.191,.211,'ink',0,16,9)
        for i in range(2):
            rod((-.168,.15,.318+i*.062),(.446-.094*i,.16,.538+i*.103),.019,'brass')
            ball((.446-.094*i,.16,.538+i*.103),.042,'turq')
        for i in range(3):bud(-.385-.043*i,-.245,.34-.071*i,.068,'rose' if i else 'coral')
        path([(-.44,-.215,.295),(-.455,-.22,.202),(-.473,-.273,.131),(-.479,-.281,.061)],.009,'brass')
        ball((-.479,-.281,.052),.026,'enamel')
    if role=='child':
        # A paper festival crown, with the two horns of the dragon.
        zrod(0,.02,.355,.344,.099,'firework',.31,20)
        zrod(0,.02,.422,.332,.031,'brass',.31,20)
        for s in (-1,1):
            with move((s*.19,-.08,.415),0,1,s*.34):
                rod((0,0,0),(0,0,.173),.048,'marigold',6,.012)
                rod((0,0,.087),(s*.064,0,.166),.024,'marigold',6,.009)
                ball((0,0,.175),.027,'enamel',8)
        bud(0,-.321,.382,.093,'gold','flame')
    if role=='friend':
        zrod(0,0,.326,.45,.07,'teal',.397,20)
        zrod(0,0,.39,.381,.179,'sea',.053,16)
        ball((0,0,.569),.044,'gold')
def panda(pos,role='friend',col='sea',trim='enamel',yaw=0,scale=1,hn=0,ht=0,hy=0,look=0,palms=None):
    palms=palms or [(-.448,-.199,.616),(.448,-.199,.616)]
    with move(pos,yaw,scale):
        for s in (-1,1):
            rod((s*.157,0,.053),(s*.175,0,.552),.13,'char',10)
            ell(s*.17,-.066,.11,.151,.224,.105,'char',-.10*s,13,8)
            ell(s*.17,-.07,.06,.152,.225,.056,'oak',-.10*s,13,7)
        zrod(0,0,.335,.388,.654,col,.27,16)
        zrod(0,0,.358,.39,.066,trim,.382,16)
        zrod(0,0,.404,.389,.025,'brass',.38,16)
        ell(0,.01,.884,.334,.305,.363,col,0,16,10)
        zrod(0,0,.637,.35,.095,'walnut',.338,16)
        zrod(0,0,.638,.352,.023,'brass',.351,16)
        rod((-.24,-.195,1.065),(.153,-.289,.742),.042,trim)
        rod((.183,-.189,1.13),(-.098,-.288,.929),.038,trim)
        zrod(0,0,1.053,.326,.108,trim,.261,14)
        if role=='cook':
            plane([(-.29,-.357,.417),(.29,-.357,.417),(.23,-.351,1.018),(-.23,-.351,1.018)],'linen')
            for s in (-1,1):
                rod((s*.22,-.362,.989),(s*.244,-.157,1.13),.022,'linen')
            box(0,-.365,.638,.45,.023,.16,'fur')
            bud(0,-.38,.894,.089,'firework')
        if role=='child':
            for j in range(2):
                hoop(0,0,1.04+.085*j,.31,.091,'red')
            for j in range(4):rod((-.243+.024*j,-.303,1.01),(-.237+.023*j,-.353,.667),.025,'firework')
            bud(.137,-.313,.853,.073,'marigold','firework')
        for s,p in zip((-1,1),palms):
            shoulder=(s*.258,-.029,.973)
            elbow=(s*max(.504,abs(p[0])*.79),p[1]*.431,.8+(p[2]-.8)*.47)
            rod(shoulder,elbow,.159,col,11,.195)
            ball(elbow,.177,col)
            rod(elbow,p,.192,col,12,.138)
            a=V(elbow).lerp(V(p),.683)
            b=V(elbow).lerp(V(p),.845)
            rod(a,b,.17,trim,12,.161)
            rod(b,V(elbow).lerp(V(p),.88),.165,'brass',12,.156)
            ell(*p,.132,.16,.136,'char',0,13,8)
            ball((p[0]-.089*s,p[1]-.075,p[2]+.053),.061,'char')
        if role=='tailor':
            for i in range(8):
                t=math.pi*(i/7-.5)
                ball((.344*sin(t),-.344*cos(t),1.098-.129*cos(t)),.039,'turq')
        with move((0,-.038,1.533),hy,1,ht,hn):head(role,col,trim,look)


def counter(x,y,z,w,d):
    box(x,y,z*.44,w-.034,d-.034,z*.9,'walnut')
    for i in range(round(w/.18)):
        u=x-w*.5+.09+i*.18
        box(u,y-d*.5,z*.46,.174,.053,z*.9,pick(['caramel','plank','walnut']))
    for s in (-1,1):
        box(x+s*w*.44,y-d*.524,z*.46,.102,.093,z*.89,'sherry')
        disk(x+s*w*.44,y-d*.58,z*.65,.031,.026,'brass')
        box(x,y-d*.55,z*(.43+.32*s),w+.055,.08,.062,'sherry')
        box(x,y-d*.57,z*(.43+.32*s)+.01,w+.066,.08,.018,'saffron')
    for i in range(5):
        grain(x,y+d*(-.5+(i+.5)/5),z-.066,w+.082,d*.2-.006,.12,pick(['oak','oak','plank']))
    box(x,y-d*.51,z-.09,w+.095,.034,.076,'walnut')
    box(x,y-d*.541,z-.049,w+.085,.021,.018,'brass')
def bowl(x,y,z,r,col='lapis',contents='broth'):
    zrod(x,y,z,r*.51,r*.096,'bone',n=19)
    zrod(x,y,z+r*.084,r*.51,r*.485,col,r,19)
    zrod(x,y,z+r*.37,r*.81,r*.076,'bone',r*.9,19)
    zrod(x,y,z+r*.57,r,r*.06,'bright',n=19)
    zrod(x,y,z+r*.623,r*.954,r*.011,contents,n=19)
    if contents=='broth':
        for i in range(17):
            a=i*.412;u=r*rand(.15,.778)
            zrod(x+u*cos(a),y+u*sin(a),z+r*.637,r*rand(.046,.116),r*.012,pick(['leaf2','scales','turq','bone','flame']),n=6)
        for i in range(2):
            rod((x+r*.36,y,z+r*.6),(x+r*(1.2+.283*i),y+r*.14,z+r*1.89),.013,'oak')
def bao(x,y,z,r):
    # Nested petals of dough gather at the pinched seam.
    ell(x,y,z+.52*r,r,r,.662*r,'fur',0,14,8)
    for j in range(7):
        t=j*math.tau/7
        with move((x+r*.377*sin(t),y-r*.377*cos(t),z+r*.858),t,r,.13,.37):
            ell(0,0,0,.293,.429,.369,'fur',0,9,6)
    ell(x,y,z+r*1.32,.243*r,.243*r,.047*r,'butter',0,9,4)
    for j in range(3):
        ell(x+r*(.163*j-.128),y-.119*r,z+r*1.346,r*.047,r*.092,r*.036,'walnut',rand(-1,1),6,4)
def steamtray(x,y,z,r,tiers=2):
    st=r*.421
    for j in range(tiers):
        u=z+j*st
        zrod(x,y,u,r,st,'bamboo',n=24)
        for dz in [0,.098,.815]:
            zrod(x,y,u+st*dz,r*1.007,st*.075,'caramel',n=24)
        for s in (-1,1):
            with move((x+s*.39*r,y-.914*r,u+st*.46),s*.405):
                box(0,0,0,.179*r,.038,.324*st,'walnut')
                box(0,-.016,0,.11*r,.027,.205*st,'brass')
    u=z+st*tiers
    zrod(x,y,u-.016,r*.925,.02,'walnut',n=24)
    for j in range(7):
        a=j*math.tau/6
        d=r*.59 if j<6 else 0
        bao(x+d*sin(a),y+d*cos(a),u+.014,r*.286)
    for i in range(3):paper_steam(x+r*(i-1)*.56,y+r*.11,u+r*.25,rand(.52,.876))
def stackplate(x,y,z,r,n=6):
    for i in range(n):
        s=r*(1-.013*i)
        zrod(x,y,z+.037*i,s*.78,.041,'bone' if i%2 else 'teal',s,17)
        zrod(x,y,z+.037*i+.034,s,.013,'bone',n=17)
def awning(x,y,z,w,d,color,edge='linen',garland=True):
    # Scalloped half-drops with geometric emblems.
    for s in (-1,1):
        x0=x+s*(w*.5-.09)
        box(x0,y+.145,z*.515,.103,.12,z*1.012,'walnut')
        box(x0,y+.145,.213,.17,.17,.427,'stone')
        for h in [.432,z-.61,z-.156]:
            box(x0,y+.145,h,.149,.159,.047,'gold')
        rod((x0,y+.14,z-.523),(x0,y+.594,z+.063),.041,'red')
        lantern(x0-s*.178,y-.047,z-.085,.167,1)
    box(x,y+.12,z-.135,w,.16,.17,'red')
    box(x,y+.024,z-.149,w+.21,.061,.039,'gold')
    n=9
    for i in range(n):
        x0=x-w*.5+i*w/n;a=w/n
        k=edge if i%2 else color
        for j in range(4):
            def roofpt(t):return (y+d*t,z+.436*t*t+.163*t)
            ya,za=roofpt(j/4);yb,zb=roofpt((j+1)/4)
            plane([(x0,ya,za),(x0+a,ya,za),(x0+a,yb,zb),(x0,yb,zb)],k)
            rod((x0,ya,za),(x0,yb,zb),.014,'gold',6)
        u=x0+a*.5
        v=[(x0,y,z),(x0,y-.058,z-.183)]
        for j in range(9):
            v.append((u-a*.5*cos(j*pi/8),y-.065,z-.18-a*.32*sin(j*pi/8)))
        v.extend([(x0+a,y-.058,z-.183),(x0+a,y,z)])
        plane(v,k)
        path(v[1:-1],.014,'brass')
        if i%2==0:
            spark(u,y-.081,z-.119,.069)
        elif garland:
            rod((u,y-.09,z-.281),(u,y-.09,z-.39),.011,'wine')
            ball((u,y-.09,z-.393),.034,'brass')
            rod((u,y-.09,z-.422),(u,y-.09,z-.535),.026,'firework',6,.041)
    for s in (-1,1):ball((x+s*(w*.5+.058),y,z-.15),.072,'brass')
def shopback(x,col):
    box(x,2.05,1.71,3.66,.223,3.42,col)
    for s in (-1,1):
        box(x+1.796*s,1.788,1.755,.185,.212,3.51,'sherry')
        box(x+1.796*s,1.721,.286,.24,.235,.572,'stone')
        box(x+1.796*s,1.715,.605,.245,.235,.047,'brass')
    for i in range(3):
        box(x,1.89,.78+i*.66,3.53,.238,.095,'walnut')
        box(x,1.744,.807+i*.66,3.55,.064,.036,'caramel')
    for i in range(7):
        box(x-1.611+.531*i,1.944,1.655,.045,.061,3.31,'caramel')
    for s in (-1,1):fen(x+s*.956,1.871,2.597,1.362,.762,no=4)
    box(x,1.917,3.018,3.7,.194,.097,'red')
section('02  |  The last dumpling')
shopback(-3.3,'beam')
for j in range(2):
    for i in range(10):
        x=-4.794+.337*i;z=.846+j*.66
        if i in (1,5,6) and j==0:
            stackplate(x,1.623,z,.192,7+i%4)
        else:
            pots(x,1.651,z,pick(['tealglass','rust','crimson','bone','teal','lapis']),rand(.31,.479),'hat',i%4!=1)
for j in range(5):
    x=-4.788+.116*j
    path([(x,1.446,2.41),(x-.022,1.416,2.083),(x-.037,1.38,1.923)],.009,'gold')
    for i in range(4):
        u=V((x,1.41,2.179-.061*i))
        rod(u,u+V((.038*(-1)**i,-.042,-.141)),.044,'firework',7,.012)
        ball(u,.028,'leaf2',7)
awning(-3.3,-.72,2.86,3.76,2.72,'crimson','linen')
counter(-3.3,-.53,.735,3.57,.814)
finish('Soup shop and pepper strings')
panda((-3.233,.311,.025),'cook','sea','marigold',.09,1.028,.121,-.047,.063,0,[(-.469,-.488,1.045),(.423,-.617,.914)])
# The bamboo tongs and one last bun for a waiting customer.
rod((-3.622,-.199,1.071),(-3.997,-.403,1.531),.02,'bamboo',9,.011)
rod((-3.638,-.204,1.061),(-4.151,-.406,1.531),.018,'bamboo',9,.012)
bao(-4.073,-.394,1.418,.125)
bowl(-2.655,-.431,.998,.215,'lapis')
paper_steam(-2.638,-.41,1.179,.442)
finish('Last bun held in bamboo tongs')
steamtray(-4.247,-.508,.733,.428,2)
steamtray(-4.841,-.631,.733,.282,4)
bowl(-3.597,-.673,.739,.22,'crimson')
zrod(-3.195,-.61,.733,.151,.055,'bone',.21)
bao(-3.174,-.62,.824,.142)
bowl(-2.921,-.726,.733,.099,'tealglass','broth')
bowl(-2.361,-.784,.733,.132,'tealglass','broth')
stackplate(-2.099,-.443,.731,.244)
pots(-1.797,-.582,.733,'rust',.473)
zrod(-1.813,-.694,.743,.091,.271,'bamboo',.106)
for i in range(13):
    x=-1.809+rand(-.066,.063)
    rod((x,-.694,.934),(x+rand(-.089,.089),-.69+rand(-.091,.091),rand(1.17,1.359)),.011,pick(['oak','red','brass']))
finish('Seven buns to a tray')


section('03  |  The little dragon')
def cutout(xz,y,t,k):
    # Extruded silhouettes in the driver's plane.
    n=len(xz)
    v=[(x,y+s*t,z)for s in (-.5,.5)for x,z in xz]
    poly(v,[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n)for i in range(n)],k)
def puppet(p,s,flip=False):
    with move(p,pi if flip else 0,s):
        # Tail, belly and painted scales. Thick cut card with little bevel strips.
        segments=[]
        for j in range(29):
            u=j/28
            x=-.15-1.257*u+.178*sin(u*pi*3.4)
            z=-.029-.498*u+.227*sin(u*2.48*pi+.2)
            segments.append((x-.05,0,z))
        x,y,z=segments[-1]
        cutout([(x+.105,z-.045),(x-.324,z-.157),(x-.223,z-.018),(x-.351,z+.102),(x-.242,z+.111),(x-.249,z+.335),(x-.128,z+.205),(x-.014,z+.276)],-.02,.049,'firework')
        cutout([(x+.025,z-.025),(x-.226,z+.061),(x-.117,z+.09),(x-.146,z+.204)],-.052,.01,'scales')
        for j,(x,y,z) in enumerate(segments):
            if j%3:continue
            cutout([(x-.202,z+.037),(x+.16,z+.069),(x+.09,z+.229),(x-.017,z+.177),(x-.14,z+.297)],.054,.027,'crimson')
        for j in reversed(range(len(segments))):
            x,y,z=segments[j];q=.169-.051*j/28
            disk(x,-.032-.002*(28-j),z,q,.021,'orange')
            disk(x,-.056-.002*(28-j),z+.008,q*.869,.012,'scales')
            if j%2==1:
                disk(x,-.096-.002*(28-j),z+.039,q*.245,.012,'firework',8)
                disk(x,-.11-.002*(28-j),z+.039,q*.11,.011,'enamel',8)
        for j in [3,16]:
            x,y,z=segments[j]
            path([(x-.072,-.138,z-.025),(x-.13,-.138,z-.129),(x,-.138,z-.255)],.047,'orange',7)
            for i in range(3):rod((x,-.138,z-.241),(x+.116,-.145,z-.304+.062*i),.033,'scales',7,.013)
        cutout([(-.16,.221),(-.539,.411),(-.417,.212),(-.682,.22),(-.496,.069),(-.646,-.028),(-.42,-.04),(-.524,-.233),(-.271,-.145),(-.309,-.37),(-.023,-.223),(.13,.245)],-.136,.056,'crimson')
        cutout([(-.143,.203),(-.43,.304),(-.336,.132),(-.537,.129),(-.366,.061),(-.449,-.052),(-.281,-.037),(-.339,-.214),(-.142,-.145),(.057,-.152)],-.187,.013,'firework')
        for i in range(2):
            a=-.226+i*.166;b=.225-i*.027
            cutout([(a,b),(a-.182,b+.21),(a-.218,b+.38),(a-.145,b+.281),(a-.019,b+.44),(a-.035,b+.154),(a+.107,b+.17),(a+.004,b+.042)],-.167,.052,'caramel' if i else 'orange')
        cutout([(-.32,.046),(-.25,.244),(-.081,.305),(.108,.361),(.13,.2),(.311,.124),(.473,.162),(.507,.006),(.316,-.072),(.178,-.041),(.104,-.071),(.128,-.137),(.371,-.182),(.362,-.276),(.12,-.27),(-.14,-.142)],-.214,.085,'orange')
        cutout([(-.287,.047),(-.215,.232),(-.036,.242),(.057,.268),(.133,.144),(.267,.111),(.469,.134),(.461,.022),(.317,-.039),(.154,-.016),(.019,-.158),(-.125,-.116)],-.259,.019,'scales')
        cutout([(.058,-.139),(.369,-.2),(.361,-.245),(.093,-.228),(-.042,-.119)],-.258,.028,'scales')
        cutout([(.04,-.104),(.293,-.123),(.442,-.213),(.257,-.175),(.068,-.163)],-.242,.019,'rose')
        for j in range(3):
            a=.138+.111*j
            cutout([(a,-.004),(a+.069,-.01),(a+.044,-.092-(j==2)*.071)],-.26,.01,'bright')
        disk(.382,-.285,.079,.033,.019,'crimson',9)
        disk(-.018,-.306,.111,.123,.022,'bright',17)
        disk(.008,-.33,.102,.085,.018,'ink',16)
        disk(.031,-.361,.135,.028,.019,'speck')
        path([(-.19,-.29,.155),(-.095,-.304,.223),(.064,-.304,.238),(.147,-.304,.297)],.03,'sherry')
        disk(-.132,-.294,-.017,.034,.023,'flame')
        path([(.338,-.307,.031),(.597,-.322,-.045),(.74,-.318,-.038),(.842,-.311,.029),(.834,-.311,.141),(.754,-.31,.162),(.705,-.31,.119)],.013,'enamel')
        path([(.326,-.302,.048),(.596,-.318,.057),(.684,-.319,.141),(.664,-.319,.205)],.013,'orange')
        for a,b in [(-.346,.012),(-.099,-.183)]:disk(a,-.295,b,.022,.021,'brass',8)
def player():
    # Folded theatre on trestles. The paper screen is cobalt with a rising moon.
    counter(0,3.08,.593,3.638,1.213)
    box(0,3.574,1.721,3.433,.231,2.432,'night')
    for s in (-1,1):
        box(1.79*s,3.065,1.564,.177,1.15,3.108,'sherry')
        zrod(1.67*s,2.544,.011,.077,3.093,'sherry')
        for h in [.199,.446,.677,2.567,2.864]:zrod(1.67*s,2.544,h,.094,.046,'brass')
    disk(-.637,3.398,1.904,.846,.03,'brass',64)
    disk(-.637,3.365,1.904,.802,.024,'paper',64)
    disk(-.637,3.333,1.904,.72,.031,'paper',64)
    for _ in range(63):
        x=rand(-1.435,1.465);z=rand(1.,2.83)
        if (x+.637)**2+(z-1.911)**2<.855**2:continue
        if rng.random()<.35:spark(x,3.22,z,rand(.032,.085),'star')
        else:disk(x,3.265,z,rand(.007,.021),.022,'star',7)
    # Three layers of folded mountains.
    for j in range(3):
        p=-1.651
        while p<1.611:
            q=p+rand(.224,.651)
            h=1.123+(2-j)*rand(.175,.352)
            cutout([(p-.25,.61),((p+q)*.5,h),(q+.13,.61)],3.208-j*.088,.042,['jade','sea','lapis'][j])
            cutout([((p+q)*.5,h),(q+.13,.61),(q-.14,.61)],3.174-j*.088,.021,['teal','jade','dyer'][j])
            p=q
    for j in range(4):
        x=rand(.054,1.086);z=rand(1.216,1.545)
        for n in range(3):
            disk(x+.111*n,3.012,z+.034*(n%2),.079+.033*(n%2),.025,'linen',12)
        box(x+.125,2.989,z-.044,.607,.021,.076,'linen')
    for s in (-1,1):
        for j in range(5):
            # Rich pleated cloth tied with a sash.
            def edge(i,w):
                t=i/21
                a=1.47+.146*math.sin(pi*(1.-t)**1.8)
                off=(.385*(1-t)**4+.296*t**5+.221)*w
                return (s*(a-off),2.582+.061*math.sin(10*pi*w+.07),2.994-2.34*t)
            for i in range(21):
                a=j/5;b=a+.10;c=a+.2
                plane([edge(i,a),edge(i,b),edge(i+1,b),edge(i+1,a)],'sherry')
                plane([edge(i,b),edge(i,c),edge(i+1,c),edge(i+1,b)],'red')
                tiny=edge(i,1.015)
                if j==4:rod(tiny,edge(i+1,1.015),.015,'enamel',6)
        zrod(1.42*s,2.595,1.605,.177,.093,'brass')
        rod((1.405*s,2.386,1.676),(1.384*s,2.319,1.381),.013,'enamel')
        zrod(1.384*s,2.319,1.324,.059,.102,'orange',.013)
        lantern(1.552*s,2.39,2.787,.163,1)
        lantern(1.55*s,2.378,1.058,.138,0)
    for i in range(9):
        x=-1.704+.379*(i+.5)
        disk(x,2.591,2.866,.263,.135,'sherry',16)
        disk(x,2.448,2.876,.229,.023,'crimson',16)
        disk(x,2.421,2.842,.034,.039,'brass')
    box(0,2.488,3.026,3.611,.295,.29,'red')
    box(0,2.289,2.956,3.664,.117,.097,'brass')
    roof(0,3.041,3.271,4.045,1.87,.736)
    finish('A folding theatre, moon and paper hills')
    # Puppet rods, sling and a tiny platform for the part of the hero.
    rod((-.695,2.913,.611),(-.428,2.834,1.865),.019,'walnut',8)
    rod((-1.264,2.913,.616),(-.979,2.839,1.785),.021,'walnut',8)
    puppet((-.385,2.848,1.898),.68)
    for x,z in [(-.215,2.363),(-.064,2.133),(-1.095,2.229),(-.386,1.323)]:
        spark(x,2.49,z,.089,'star')
    for j in range(3):
        p=-1.621
        while p<1.578:
            r=rand(.125,.248)
            disk(p+r,2.79-j*.111,1.027-j*.125,r,.083,('sea','lapis','indigo')[j])
            arch(p+r,2.696-j*.111,1.027-j*.125,r*.75,r*.881,.034,13,[('turq','duck','sea')[j]])
            box(p+r,2.778-j*.111,.786-j*.065,2*r,.051,.511-j*.125,('sea','lapis','indigo')[j])
            p+=r*1.87
    finish('A puppet of painted card')
    box(.647,1.855,.135,1.224,.915,.27,'ink')
    for i in range(5):grain(.647,1.493+.183*i,.267,1.275,.179,.054)
    # The child holds a miniature of the paper dragon above a bamboo pole.
    panda((.592,1.913,.31),'child','marigold','sherry',-.405,.798,-.134,-.123,-.249,-1,[(-.477,-.514,1.042),(-.086,-.502,.763)])
    rod((.479,1.529,.828),(-.165,1.746,1.337),.017,'bamboo',8)
    ball((.483,1.529,.816),.028,'brass')
    puppet((-.17,1.746,1.369),.219)
    for j in range(2):
        path([(-.472,1.762+j*.025,1.276),(-.516+j*.046,1.762,1.201),(-.491+j*.053,1.772,1.122),(-.57+j*.042,1.744,1.021)],.012,'crimson' if j else 'marigold')
    finish('The understudy and a dragon small enough to keep')
player()




section('04  |  The weather mender')
def thread(x,y,z,r,h,k,edge='bamboo'):
    for a in (.025,.921):zrod(x,y,z+a*h,r,h*.081,edge,n=14)
    zrod(x,y,z+.082*h,r*.837,h*.861,k,n=14)
    for i in range(8):
        u=z+h*(.173+i*.091)
        zrod(x,y,u,r*.872,h*.049,k,n=14)
    zrod(x,y,z+h,r*.251,h*.044,'cedar',n=9)
def bolt(x,y,z,col,trim='gold',w=.6,d=.41):
    box(x,y,z+.055,w,d,.103,col)
    rod((x-w*.5,y-d*.5,z+.055),(x+w*.5,y-d*.5,z+.055),.054,col,11)
    for s in (-1,1):
        xx=x+w*.387*s
        box(xx,y,z+.055,.036,d+.014,.115,trim)
        rod((xx-.018,y-d*.5,z+.055),(xx+.018,y-d*.5,z+.055),.059,trim,11)
def coat_form(x,y,z,tint,yaw=0):
    # Padded fronts on a wooden hanger. The lining is visible between the lapels.
    with move((x,y,z),yaw):
        path([(0,.04,.935),(0,.04,1.032),(.056,.04,1.1),(.019,.04,1.156),(-.049,.04,1.141),(-.064,.04,1.092)],.019,'brass')
        for s in (-1,1):
            rod((0,.016,.942),(.348*s,.012,.767),.034,'bamboo')
            cutout([(.021*s,.016),(.347*s,0),(.265*s,.626),(.419*s,.172),(.64*s,.266),(.374*s,.8),(.114*s,.88),(.04*s,.782)],0,.124,tint)
            path([(.288*s,-.071,.603),(.341*s,-.073,.008),(.025*s,-.072,.028)],.014,'saffron')
            rod((.427*s,0,.21),(.596*s,0,.277),.084,'linen')
            path([(.139*s,-.062,.888),(.201*s,-.082,.746),(.004*s,-.082,.506)],.036,'linen')
            cutout([(.087*s,.18),(.249*s,.205),(.21*s,.359),(.091*s,.348)],-.073,.025,'sherry')
        for i in range(3):
            rod((-.09,-.097,.208+.116*i),(.055,-.097,.205+.116*i),.011,'brass')
            ball((.061,-.095,.205+.116*i),.021,'enamel',6)
        box(0,.012,.371,.127,.06,.69,'walnut')
shopback(3.34,'night')
fabric=['turq','marigold','crimson','sea','rose','lilac2','teal','sunflower','flame','jade','lapis','coral','plum']
threadbox=['crimson','sea','marigold','linen','bottle','teal','crimson','lapis','turq','lilac2']
for j in range(2):
    for i in range(5):
        x=1.988+.672*i; z=.84+.67*j
        for k in range(5):
            bolt(x+rand(-.052,.052),1.818,z+.11*k,fabric[(j*5+i*3+k)%len(fabric)],'brass' if i%2 else 'linen',.594,.34)
# A brass rack and rolled dyes.
rod((2.872,1.27,2.461),(5.04,1.27,2.461),.021,'brass')
for j in range(3):coat_form(3.732+j*.463,1.314-.23*j,1.311,fabric[j],-.236)
for i in range(6):
    zrod(1.886+i*.104,1.097,0,.074,rand(1.461,2.293),pick(fabric),n=11)
awning(3.34,-.733,2.95,3.756,2.744,'lapis','sea')
counter(3.326,-.494,.78,3.491,.864)
finish('A rack of borrowed winter coats')
panda((3.193,.293,.012),'tailor','indigo','sea',-.156,1.006,.281,.052,-.126,1,[(-.47,-.531,1.129),(.315,-.623,.859)])
finish('The mender and her brass spectacles')
# A sleeve on the hoop. Almost done threading the needle.
zrod(3.419,-.46,.794,.337,.07,'brass',n=27)
zrod(3.419,-.46,.84,.295,.041,'silkred',n=29)
hoop(3.419,-.46,.88,.318,.024,'brass',False,34)
# Upholstered quilt draped off the weathered counter. Squares of scrap wool.
def fabricpoint(t,v):
    x=2.811+1.412*t+.042*sin(4*pi*v+1.4)
    folded=max(0.,v-.621)
    y=.105-min(v,.654)*1.667-.05*sin(folded*7)-.031*sin(6*pi*t)
    z=.812-1.492*folded**1.29+.03*sin(t*5*pi+.68*sin(11*v))+.018*sin(v*17-t*9)
    return (x,y,z)
for i in range(32):
    for j in range(24):
        quad=[fabricpoint((i+a)/32,(j+b)/24)for a,b in [(1,0),(0,0),(0,1),(1,1)]]
        plane(quad,'sherry' if j in (21,23) or i in (0,2,30,31) else 'silkred')
for i in range(32):
    for k in (21.66,23.73):
        rod(fabricpoint(i/32,k/24),fabricpoint((i+1)/32,k/24),.011,'brass')
for i in (1,29):
    path([fabricpoint((i+.5)/32,j/24)for j in range(25)],.012,'enamel')
for t,v in [(.234,.718),(.424,.79),(.774,.71)]:
    c='duck' if v<=.74 else 'sunflower'
    for a in range(5):
        for b in range(5):
            def f(a,b):return V(fabricpoint(t+(a-2)*.029,v+(b-2)*.039))+V((0,-.023,.029))
            plane([f(a,b),f(a,b+1),f(a+1,b+1),f(a+1,b)],c)
            if a%2==0 and b in (0,4):rod(f(a,b)-V((0,.011,-.012)),f(a+1,b)-V((0,.011,-.012)),.009,'linen')
            if b%2==0 and a in (0,4):rod(f(a,b)-V((0,.011,-.012)),f(a,b+1)-V((0,.011,-.012)),.009,'linen')
# A stitched blossom.
for j in range(5):
    t=j*math.tau/5
    ell(3.419+.081*cos(t),-.457+.081*sin(t),.889,.068,.042,.012,'marigold',t,11,4)
zrod(3.419,-.46,.89,.045,.013,'brass')
# A trailing silk thread swelling up from the pinched paw.
rod((2.647,-.216,1.183),(2.463,-.34,1.406),.007,'bone',8,.006)
p0=V((2.476,-.334,1.397));p1=V((2.264,-.85,.886));p2=V((3.133,-.769,.984));p3=V((3.383,-.461,.895))
path([p0*(1-u)**3+p1*3*u*(1-u)**2+p2*3*u*u*(1-u)+p3*u**3 for u in [i/31 for i in range(32)]],.006,'enamel')
finish('One more stitch')
thread(2.377,-.227,.781,.119,.381,'marigold')
thread(2.086,-.578,.781,.11,.343,'sea')
thread(2.357,-.761,.781,.11,.205,'crimson')
thread(2.119,-.25,.781,.086,.231,'turq')
thread(1.826,-.681,.781,.094,.297,'lilac2')
# A tumble of pins with multicolored heads.
ell(2.601,-.521,.885,.17,.17,.11,'rose',0,15,10)
hoop(2.601,-.521,.865,.167,.014,'gold')
for i in range(9):
    t=i*math.tau/9
    tip=V((2.6+.136*sin(t),-.52+.136*cos(t),1.038+rand(-.008,.105)))
    rod((2.601,-.521,.89),tip,.005,'bone')
    ball(tip,.017,pick(['linen','turq','gold','firework','sunflower']),7)
for i in range(5):bolt(4.64+rand(-.086,.062),-.461,.789+i*.115,fabric[8-i],'brass',.624)
thread(4.643,-.389,1.368,.092,.309,'crimson')
thread(4.461,-.495,1.372,.077,.233,'turq')
for j in range(2):
    hoop(4.311,-.703+j*.103,.827,.051,.012,'brass')
    rod((4.289,-.709+j*.109,.824),(4.034,-.625-j*.05,.824+j*.015),.021,'brass',7,.001)
ball((4.191,-.664,.84),.018,'walnut',8)
finish('Dyed floss, long shears and pins')



section('05  |  The neighbours')
# Dark stones reflect the paper lamps in seams and shallow pools.
for k,c in [('slate','394961'),('tile','37516d'),('tile2','1f4051'),('onyx','253654'),('tile3','32415b')]:
    mat(k,c,.31,.118)
box(0,0,-.21,45,45,.324,'ink')
for j in range(-13,19):
    y=j*.526
    for i in range(-10,10):
        x=i*1.053+(j%2)*.526
        c=pick(['tile','tile3','tile3','tile2','onyx','slate'])
        z=rand(-.018,.004)
        box(x,y,z-.041,1.037,.506,.072,c)
        if rand(0,1)<.32:
            ell(x+rand(-.12,.12),y,z,.318,.111,.002,'puddle',rand(-.08,.08),10,4)
for j in range(135):
    x=rand(-5.6,5.82);y=rand(-4.152,2.731);t=rand(-pi,pi)
    if abs(x)<1.058 and rand(0,1)<.583:continue
    ell(x,y,.009,rand(.039,.097),rand(.016,.046),.009,pick(['marigold','red','cherry','rust','leaf2']),t,6,3)
for s in (-1,1):
    for j in range(27):
        box(s*1.29,j*.271-4.2,.01,.118,.254,.047,pick(['grout','stone','blue']))
        box(s*1.294,j*.271-4.2,.035,.132,.032,.009,'brass')
finish('Glazed cobbles, rain and fallen blossom')
for j in range(3):
    # Three diners and a small boy watching the puppets.
    if j!=1:
        tablex=-3.751 if not j else 3.624
        y=-2.775
        for h,r,k in [(0,.192,'walnut'),(.037,.083,'gold'),(.059,.111,'walnut'),(.497,.171,'brass')]:
            zrod(tablex,y,h,r,.442 if h==.059 else .057,k)
        zrod(tablex,y,.512,.596,.086,'caramel')
        hoop(tablex,y,.566,.593,.017,'brass',n=18)
        if not j:
            for w in (-1,1):
                bowl(tablex+.292*w,y,.608,.171,'lapis')
                paper_steam(tablex+.201*w,y,.731,.287)
            pots(tablex,y-.178,.606,'tealglass',.249,label=False)
            tao=(tablex-.79,y,.013)
            yang=(tablex+.745,y-.261,.012)
            panda(tao,'friend','marigold','sherry',1.383,.731,.161,-.041,-.432,1,[(-.429,-.422,.686),(.317,-.494,.852)])
            panda(yang,'tea','firework','turq',-1.853,.607,0,-.165,.269,-1)
        else:
            for u in range(3):bolt(tablex,y+.018*u,.60+.102*u,fabric[2+u],'brass',.601)
            pots(tablex+.426,y-.041,.608,'tealglass',.27,label=False)
            pots(tablex-.355,y-.186,.608,'bone',.21,label=False)
            panda((tablex+.819,y-.07,.02),'tea','rose','indigo',-1.291,.789,.131,.04,.294,-1)
            panda((tablex-.727,y+.141,.028),'friend','teal','sunflower',1.11,.641,-.031,-.154,.053,1)
        finish('Lent bowls' if not j else 'Waiting for the mending')
panda((-1.772,-1.397,.021),'visitor','dyer','turq',-2.046,.669,-.174,-.054,-.249,0,[(-.297,-.481,1.11),(.31,-.531,.919)])
panda((1.491,-1.175,.032),'friend','sea','orange',.649,.735,.081,.021,-.136,0,[(-.293,-.455,.867),(.289,-.431,.799)])
rod((1.034,-1.615,.639),(2.127,-.934,.655),.038,'bamboo')
lantern(1.002,-1.629,.635,.145,0)
lamp((.924,-1.624,.397),12,'ffad4d',.244,'Child with a lantern')
panda((-.814,-2.682,.018),'visitor','lilac2','sherry',2.237,.647,-.121,.064,.054,0)
panda((.097,-3.068,.016),'friend','lapis','sea',-2.97,.524,-.139,-.04,.161,0)
finish('Off to see the dragon')
# Flower pots and a cart where children pay for puppets with beans.
for x,y,h in [(-1.856,1.633,.81),(1.884,1.714,.799),(-1.601,.531,.677),(1.649,.309,.689),(-4.763,-1.231,.721),(4.97,-1.063,.693),(-5.693,.622,1.443),(5.962,.253,1.372)]:
    greenery(x,y,.014,h)
    for i in range(8):
        t=i*2.42
        u=V((x+h*.286*sin(t),y+h*.317*cos(t),h*rand(.843,1.412)))
        rod((x,y,h*.512),u,.014,'green',6)
        bud(*u,h*rand(.041,.094),pick(['flame','rose','marigold']))
for s in (-1,1):
    for j in range(3):
        basket(s*(5.19+.185*(j%2)),-1.751+.71*j,.016,.351,pick(['firework','marigold','coral']))
finish('Night blossoms')
# Signboards with brass pictograms replace lettering.
for s in (-1,1):
    a=s*4.562
    rod((a,.771,2.22),(a,-1.269,2.263),.043,'walnut')
    for d in (-1,1):
        rod((a+.147*d,-1.152,2.269),(a+.147*d,-1.152,2.05),.015,'brass')
    disk(a,-1.083,1.721,.362,.104,'brass',10)
    disk(a,-1.191,1.721,.331,.025,'sherry' if s<0 else 'jade',10)
    if s<0:
        arch(a,-1.237,1.721,0,.197,.033,16,['linen'],pi,2*pi)
        for j in range(3):
            path([(a+.105*(j-1)+.011*sin(t*pi/3),-1.254,1.742+.017*t)for t in range(9)],.012,'enamel')
    else:
        for d in (-1,1):
            hoop(a+.097*d,-1.271,1.592,.072,.018,'enamel',True)
            rod((a+.049*d,-1.269,1.631),(a-.124*d,-1.263,1.917),.027,'linen',6,.006)
    lantern(a+s*.707,-1.054,2.635,.214,1)
finish('The two signs')
section('06  |  A district of lanterns')
for j in range(3):
    x=(j-1)*4.653
    building('The rooms over the stage',x,6.362,.04,4.506,3.481,2.003,3,j==0,j%2==0)
for s in (-1,1):
    x=s*3.459
    building('The rooms above the shops',x,1.658,3.021,3.491,2.447,1.668,2,False,s==1)
    roof(x,1.891,3.013,3.91,3.347,.988,['teal','teal','swamp','jade'])
    finish('Stepped tiles above the awning')
    building('Rooms by the drain',s*6.773,.188,0,2.03,7.588,2.003,3,s==-1,s==1)
    for j in range(6):
        y=-2.862+1.22*j
        for k in range(2):
            # Side windows on the inward-facing wall.
            with move((s*5.695,y,1.066+2.408*k),-s*pi/2):
                fen(0,0,0,1.023,1.136,no=3,shade='silk' if j%2 else 'amber')
        if j%2==1:lantern(s*5.041,y,2.316,.184,1)
    finish('Light from the upstairs rooms')
    # Street-sized apertures with a gridded blind beyond the little stalls.
    box(5.226*s,1.87,1.351,.381,.199,2.671,'walnut')
    for u in [.412,1.298,2.176]:
        box(5.226*s,1.734,u,.39,.172,.734,'indigo')
        spark(5.223*s,1.611,u,.131,'brass')
    for j in range(2):
        x0=1.828*s
        rod((x0,1.843,2.08+j*.4),(1.307*s,2.241,2.187+j*.4),.035,'caramel')
        lantern(1.346*s,2.145,2.122+j*.422,.11,1)
    finish('A lit cut between shops')
# Laundry on two clotheslines. Little sleeves and aprons are patched with scraps.
def washing(p,q,h,n):
    chain(p,q,h,'ink',.017,0)
    def cable(u):return V(p).lerp(V(q),u)-V((0,0,h*4*u*(1-u)))
    for j in range(1,n):
        c=pick(fabric)
        p0=cable(j/n)
        if j%3==0:
            lantern(*p0,.168,1)
            continue
        with move(p0,rand(-.163,.157),rand(.84,1.09),rand(-.093,.071)):
            w=rand(.195,.267);u=rand(.573,.714)
            for s in (-1,1):
                box(s*.137,0,.012,.031,.062,.126,'bamboo')
                if j%2==0:
                    cutout([(s*w*.691,-.032),(s*w*1.681,-.158),(s*w*1.281,-.371),(s*w*.618,-.289)],.009,.037,c)
            for a in range(7):
                for b in range(9):
                    def xy(i,t):
                        return (w*(2*i/7-1)+.055*sin(.491*t),.032*sin(i*1.91+.386*t)-.092*sin(t*.286),-u*t/9)
                    plane([xy(a,b),xy(a+1,b),xy(a+1,b+1),xy(a,b+1)],c if b!=7 else 'linen')
washing((-5.106,-.312,4.604),(5.074,.458,4.728),.697,15)
chain((-5.371,-1.291,4.41),(5.471,-1.283,4.831),.663,'ink',.02,11)
chain((-4.774,3.66,5.059),(4.694,3.579,5.214),1.248,'walnut',.015,16)
finish('Everything on the line')
def plum(pos,sign):
    x,y,z=pos
    c=V(pos)
    stem=c
    for i in range(3):
        end=stem+V((sign*rand(.06,.244),rand(-.031,.141),.731))
        rod(stem,end,.187-i*.029,'bark',7,.16-i*.022)
        stem=end
    for i in range(12):
        t=i*math.tau/12
        elbow=stem+V((.95*cos(t),.61*sin(t),rand(.43,1.22)))
        end=elbow+V((.77*cos(t),.54*sin(t),rand(.072,.644)))
        rod(stem,elbow,.086,'bark',7,.064)
        rod(elbow,end,.064,'bark',6,.028)
        for j in range(16):
            p=elbow.lerp(end,rand(.07,1.103))+V((rand(-.175,.175),rand(-.187,.187),rand(-.159,.188)))
            k=pick(['red','firework','orange','marigold','rust','flame','coral'])
            ell(*p,rand(.094,.231),rand(.112,.222),rand(.066,.17),k,0,6,4)
    finish('Vermilion foliage')
plum((-5.172,-3.054,.04),1)
plum((5.234,-3.155,.04),-1)
for s in (-1,1):
    lamp((s*4.145,-2.736,2.45),107,'fb852e',1.48,'Reflected lanterns')
    lamp((s*4.695,-1.528,4.916),81,'ef7c31',.816,'Above the laundry')
    lamp((s*2.097,3.529,4.15),126,'ff9746',.959,'Light in the gap')
lamp((-.041,-1.854,3.92),104,'ff782e',1.552,'Lamp suspended from the line')



section('07  |  A sky full of broth')
lamp((-1,-6,7),730,'abdcff',7,'Night air','AREA',(0,.4,1))
lamp((1.1,3.5,8),1350,'6ecaff',5,'Silver on the roof','AREA',(0,0,.25))
lamp((-3.9,-1.77,2.65),68,'ffaf60',1.04,'Soup counter','AREA',(-3.4,.2,1.21))
lamp((-2.21,.733,2.16),41,'ff8b32',.41,'Copper kettle')
lamp((-4.282,.926,2.066),31,'ffc45b',.481,'Clay stove')
lamp((-.163,.1,2.472),46,'ffbd6a',1.438,'No admission fee','AREA',(.2,1.99,1.12))
lamp((1.381,2.32,1.951),26,'ff7322',.371,'Hot amber')
lamp((-.953,2.442,2.586),11,'fbbf68',.44,'Footlights')
lamp((2.454,-2.031,2.575),65,'ffb970',1.421,'A winter sunset','AREA',(3.2,-.21,1.42))
lamp((3.871,.694,2.242),54,'f77835',.467,'Heat behind the satins')
lamp((2.241,.694,1.649),40,'29efed',.46,'Dyed light')
cook=photo('The last dumpling',(-2.296,-4.362,2.019),(-3.216,-.126,1.332),46,.91)
child=photo('The little dragon',(-.632,-2.343,1.64),(0,2.346,1.479),47,1.032)
coat=photo('Winter coat',(1.717,-3.737,2.413),(3.215,-.141,1.295),45,.88)
yard=photo('Court of aprons',(1.728,-10.161,5.327),(0,.371,1.412),29.7,2.03)
shots=[cook,child,coat,yard]
names=['LastDumpling','TheLittleDragon','WinterCoat','CourtOfAprons']
sc.camera=cook







sc.use_nodes=True
tree=sc.node_tree
tree.nodes.clear()
layers=tree.nodes.new('CompositorNodeRLayers')
glow=tree.nodes.new('CompositorNodeGlare')
glow.glare_type='FOG_GLOW';glow.quality='HIGH'
for name,val in [('Threshold',1.17),('Size',.65),('Strength',.76)]:
    if name in glow.inputs:glow.inputs[name].default_value=val
composite=tree.nodes.new('CompositorNodeComposite')
layers.location=(-540,0);glow.location=(-230,0);composite.location=(70,0)
tree.links.new(layers.outputs['Image'],glow.inputs['Image'])
tree.links.new(glow.outputs['Image'],composite.inputs['Image'])
for workspace in bpy.data.screens:
    for ar in workspace.areas:
        if ar.type=='VIEW_3D':
            area=ar.spaces.active
            area.region_3d.view_perspective='CAMERA'
            area.region_3d.view_camera_zoom=15
            area.shading.color_type='MATERIAL'
            area.overlay.show_overlays=False

def plate(path,stem):
    """Create native RGB PNG and little-endian 32-bit game records from one render."""
    import numpy as np
    import struct,zlib
    img=bpy.data.images.load(str(path),check_existing=False)
    img.colorspace_settings.name='Non-Color'
    if tuple(img.size)!=(1200,800):
        raise ValueError('Expected a full plate of 1200 by 800 pixels')
    img.scale(600,400)
    buf=np.empty(400*600*4,dtype=np.float32)
    img.pixels.foreach_get(buf)
    bpy.data.images.remove(img)
    rgba=np.rint(np.clip(buf.reshape(400,600,4)[::-1],0,1)*255).astype(np.uint8)
    rgba[:,:,3]=255
    assert rgba[:,:,:3].max() > 128
    raw=rgba[:,:,[2,1,0,3]].tobytes()
    (root/(stem+'.bgra')).write_bytes(raw)
    def chunk(k,b):
        return struct.pack('>I',len(b))+k+b+struct.pack('>I',zlib.crc32(k+b))
    scan=b''.join(b'\0'+row[:,:3].tobytes() for row in rgba)
    encoded=(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',600,400,8,2,0,0,0))+
             chunk(b'IDAT',zlib.compress(scan,8))+chunk(b'IEND',b''))
    (root/(stem+'.png')).write_bytes(encoded)
    print('Plate',stem,len(raw),'bytes',flush=True)

# Keep the editor's default file browser and render stamps portable.
sc.render.use_stamp_date=False
sc.render.use_stamp_filename=False
for screen in bpy.data.screens:
    for area in screen.areas:
        for space in area.spaces:
            if space.type=='FILE_BROWSER' and space.params is not None:
                space.params.directory=b'//'+b'_'*512
                space.params.directory=b'//'
sc.frame_start=1;sc.frame_end=4
for num,camera in enumerate(shots,1):
    sc.timeline_markers.new(names[num-1],frame=num).camera=camera
sc.frame_set(1)
if not preview:
    bpy.context.preferences.filepaths.save_version=0
    sc.render.filepath='//NightKitchen.png'
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'NightKitchen.blend'),compress=True)
print(f'Scene generated with {sum(len(mesh.polygons) for mesh in bpy.data.meshes):,} polygons', flush=True)
for idx in map(int,os.environ.get('SHOTS','0123')):
    sc.frame_set(idx+1)
    sc.camera=shots[idx]
    sc.render.filepath=str(root/(f'draft{preview}{idx}.png' if preview else names[idx]+'.png'))
    bpy.ops.render.render(write_still=True)
    if not preview:
        plate(sc.render.filepath, ['cook','dragon','coat','yard'][idx])
