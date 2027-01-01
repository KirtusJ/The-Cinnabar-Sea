"""Under Red Stair, the counting locks
A self-contained, editable Blender 4.5 LTS scene for The Cinnabar Sea.
Run in an empty directory via blender -b -t 4 --python canal.py or python canal.py
with bpy 4.5 installed. PREVIEW=1 creates a draft without writing a .blend.
All geometry, illumination, decals and glints originate here.
"""
import os, sys, math, random
from math import pi, cos, sin, sqrt
from pathlib import Path
import bpy
from mathutils import Vector as V
rng=random.Random(684)
pick=rng.choice
rand=rng.uniform
root=Path.cwd()
preview=int(os.environ.get('PREVIEW','0'))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name='Under Red Stair'
sc.render.engine='CYCLES'
sc.cycles.samples=3 if preview else 11
sc.cycles.use_adaptive_sampling=True
sc.cycles.adaptive_threshold=.05
sc.cycles.adaptive_min_samples=4 if not preview else 1
sc.cycles.use_denoising=True
sc.cycles.max_bounces=3
sc.cycles.diffuse_bounces=1
sc.cycles.glossy_bounces=2
sc.cycles.seed=707
sc.render.threads_mode='FIXED'
sc.render.threads=4
sc.render.resolution_percentage=100
sc.render.resolution_x,sc.render.resolution_y=(630,420) if preview else (1200,800)
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=.15
world=bpy.data.worlds.new('Below the street')
sc.world=world
world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.032,.078,.14,1)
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
section('01  |  The street above the street')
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
# Canal walls, vault and first receding sluice.
for j in range(4):
    y=6.2+j*3.2;x=-.5-1.24*j
    r=4.3-.35*j
    for s in (-1,1):
        box(x+s*(r+6),y,3.6,12,1.22,9,'grout')
        for zz in range(12):
            for xx in range(7):
                dx=r+.76+xx*1.5-(zz%2)*.52
                if xx==0:dx=r+.62
                box(x+s*dx,y-.63,zz*.7+.35,1.45,.24,.67,pick(['stone','lead','grout','blue']))
    box(x,y,10.6,2*r,1.21,9.02,'rock')
    arch(x,y,1.88,r-.05,r+.89,1.5,25,['ash','blue','stone'])
    arch(x,y-.81,1.88,r-.18,r,.23,24,['gold','plank'])
    arch(x,y-.81,1.88,r+.68,r+.85,.21,24,['ash'])
    for s in (-1,1):
        box(x+s*(r+.28),y-.25,.87,.84,1.85,2.2,'stone')
        box(x+s*(r+.28),y-.25,1.83,1.06,2.03,.28,'ash')
    if j==0:
        for s in (-1,1):
            for i in range(3):
                box(x+s*(r+.3),y-.88,2.46+i*.41,.56,.27,.24,'enamel')
        for i in range(1,17):
            t=pi*i/17
            if i%2:lantern(x+(r-.3)*cos(t),y-.93,1.8+(r-.3)*sin(t),.16,0)
    finish('Corbelled gate %02d'%(j+1))
box(-3.5,18,2,30,1,19,'mist')
lamp((-2.5,11,2.5),1050,'2ccbf4',2,'Tunnel')
lamp((-.55,5.2,1.34),350,'34efe5',1.8,'Jade eddies')
for s in (-1,1):
    xx=8*s-.26
    box(xx,-5.5,.03,10,24,1.54,'grout')
    for i in range(18):
        y=5.9-i*1.32
        for j in range(7):
            x=xx+s*(j*1.46-4.25)
            box(x,y,.80,1.445,1.30,.17,pick(['ash','ash','pave','blue']))
        for h in range(2):
            box(xx-5*s,y,.2+h*.42,.35,1.287,.4,pick(['brick','stone','blue','lead']))
        box(xx-5*s,y,.823,.46,1.312,.17,'pave')
        if i%2==0:
            box(xx-5*s,y,.62,.32,.32,1.87,'cedar')
            box(xx-5*s,y,1.50,.35,.35,.13,'gold')
    finish(('Cash quay','Salt quay')[s==1])
for x in (-15,30):
    box(x,-3,4.6,2,24,15,'ink')
# Water cut into hundreds of shallow facets, plus graphic highlights.
for i in range(61):
    for j in range(185):
        x=-10+i*.43;y=-19+j*.215
        pts=[(x+p*.43,y+q*.215,rand(-.018,.018)) for p,q in ((0,0),(1,0),(1,1),(0,1))]
        plane(pts,pick(['water','water','water2']))
for i in range(430):
    x=rand(-3.3,2.8);y=rand(-14,8)
    w=rand(.04,.40)
    plane([(x-w/2,y,.022),(x,y-.025,.022),(x+w/2,y,.022),(x,y+.023,.022)],pick(['foam','water2','foam','water','jade']))
finish('Blue holding water')


section('02  |  Post of the nine runners')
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
building('The lantern post',-5.90,.18,.94,4.30,3.72,2.03,2,True)
building('Quarters of the displaced',-10.13,3.3,.95,3.14,2.92,1.65,3,False,True)
building('House of tax',6.13,3.74,.915,3.63,3.1,1.96,2,False,True)
building('House of ash',10.12,1.85,.915,3.85,3.40,2.02,3)
building('House of the listener',-10.25,-1.26,.925,3.82,3.87,1.93,2)
building('Poppy jars',10.48,-2.82,.893,3.38,3.04,1.92,2,False,True)
lamp((-3.26,.37,3.82),240,'ff8529',.7,'Light on the customs table')
lamp((-5.74,-2.56,2.31),185,'ff7029',1.1)
lamp((5,1.61,2.24),370,'ff7633',.7)
# A narrow projecting kiosk balcony for handing parcels down to boats.
def stand(x,y,z,w,d):
    for i in range(round(w/.22)):
        n=round(w/.22)
        box(x-w/2+(i+.5)*w/n,y,z,w/n-.011,d,.15,pick(['cedar','plank','plank']))
    for s in (-1,1):
        for t in (-1,1):
            px=x+s*(w/2-.12);py=y+t*(d/2-.12)
            zrod(px,py,-.26,.12,z+.64,'cedar')
            zrod(px,py,z+.19,.14,.112,'hat')
        box(x,y+s*(d/2-.18),z-.15,w,.165,.181,'ink')
def chest(x,y,z,k=.7,mail=False):
    box(x,y,z+k*.44,k,k*.74,k*.88,'plank')
    for f in (.09,.8):box(x,y,z+k*f,k*1.08,k*.81,k*.11,'cedar')
    for t in (-.32,.32):box(x+k*t,y,z+k*.44,k*.081,k*.80,k*.91,'hat')
    if mail:letter(x,y-k*.425,z+k*.43,k*.58)
def bundle(x,y,z,n=3):
    for i in range(n):
        box(x,y,z+.055+.115*i,.56,.43,.104,'ivory',.03*sin(i))
    box(x,y,z+.056*n,.058,.458,.114*n,'red')
    box(x,y,z+.058*n,.58,.041,.12*n,'red')
    zrod(x,y,z+.119*n,.061,.034,'wax')
    zrod(x,y,z+.119*n+.034,.026,.007,'gold')
def banner(x,y,z,h=2.3,w=.94,form='post'):
    rod((x-.66*w,y,z),(x+.66*w,y,z),.057,'gold')
    for t in (-1,1):
        lantern(x+t*.59*w,y,z,.122,1)
    c='red' if form=='post' else 'plum'
    box(x,y,z-h*.45,w,.072,h*.88,c)
    for t in (-1,1):
        plane([(x+t*w/2,y-.013,z-h*.89),(x+t*w/2,y-.01,z-h),(x,y-.01,z-h*.84)],c)
        box(x+t*w*.448,y-.049,z-h*.45,.025,.021,h*.8,'gold')
    for a in (.11,.745,.80):box(x,y-.052,z-h*a,w*.82,.036,.049,'enamel')
    if form=='post':letter(x,y-.10,z-h*.365,w*.76,cloth='enamel',flap='wine')
    else:
        for i in range(5):
            q=2*pi*i/5
            rod((x+.22*w*cos(q),y-.048,z-h*.359+.22*w*sin(q)),(x+.22*w*cos(q),y-.12,z-h*.359+.22*w*sin(q)),.164*w,'orchid')
        rod((x,y-.04,z-h*.359),(x,y-.13,z-h*.359),.16*w,'enamel')
    for i in range(3):
        box(x,y-.054,z-h*.60+.113*i,.31*w-.045*i,.035,.041,'enamel')
stand(-2.9,-2.58,.85,2.55,2.16)
stairs(-2.79,-5.98,.13,0,.327,1.65,.102,8)
chest(-3.64,-3.1,.947,.83,True)
chest(-3.65,-2.42,.941,.69,True)
bundle(-3.65,-3.09,1.67,3)
bundle(-2.16,-3.11,.939,3)
zrod(-3.54,-1.86,.87,.089,4.93,'red')
banner(-3.56,-1.942,5.68,2.79,1.13)
rod((-3.46,-1.88,3.29),(-1.93,-1.88,3.29),.073,'gold')
rod((-3.28,-1.88,2.64),(-2.47,-1.88,3.26),.074,'red')
lantern(-2.14,-1.88,3.24,.36,0)
lamp((-2.06,-2,2.18),136,'ff9a35',.53,'Fire on the letter sacks')
finish('The crane and the post banner')
section('03  |  Bridge of sealed correspondence')
# The red bridge spans the cut. Posts stand on the stone steps in the water.
x0=-.25;yc=2.25
def level(t):return .965+1.39*(1-t*t)
for i in range(32):
    t=-1+(i+.5)/16
    box(x0+3.7*t,yc,level(t)-.093,.237,1.47,.172,pick(['red','rust','wine']))
    a=t-1/32;b=t+1/32
    for s in (-1,1):
        y=yc+s*.675
        for dz,r,k in ((-.235,.141,'red'),(.215,.054,'rust'),(.68,.085,'red'),(.766,.03,'enamel')):
            rod((x0+3.7*a,y,level(a)+dz),(x0+3.7*b,y,level(b)+dz),r,k)
        if i%2==0:
            box(x0+3.7*a,y,level(a)+.19,.099,.099,1.07,'red')
            if i%8==0:
                zrod(x0+3.7*a,y,level(a)+.73,.095,.17,'enamel')
for s in (-1,1):
    for t in (-1,1):
        x=x0+2.33*s;y=yc+.647*t
        zrod(x,y,-.24,.19,2.09,'cedar')
        zrod(x,y,-.18,.264,.89,'blue')
        rod((x,y,.37),(x-s*1.03,y,1.93),.125,'red')
        zrod(x,y,1.68,.117,1.97,'red')
        zrod(x,y,3.48,.12,.2,'enamel')
        lantern(x,y,3.82,.24,0)
        lamp((x,y-.34,3.46),44,'fc631c',.55)
    arch(x0,yc+.45*s,.39,1.43,1.654,.25,28,['red','wine'])
    arch(x0,yc+.55*s,.39,1.31,1.46,.15,28,['gold'])
finish('The red hump')
chain((-3.64,-.31,5.75),(5.32,1.24,5.86),1.71,'ink',.027,11)
chain((-.41,4.84,6.58),(-2.39,.56,3.46),.34,'gold',.014,5)
chain((-2.39,.56,3.46),(-2.42,-1.81,3.34),.38,'ink',.022)
lamp((1.21,.20,3.5),157,'ff8839',.68)
finish('Bell cables and lanterns')


section('04  |  Passage and passengers')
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
def keeper(x,y,z,col,r=0,h=1,role=''):
    def pt(a,b,c):return (x+h*(a*cos(r)-b*sin(r)),y+h*(b*cos(r)+a*sin(r)),z+c*h)
    def el(a,b,c,d,e,f,k):ell(*pt(a,b,c),h*d,h*e,h*f,k,r)
    def line(a,b,rad,k,end=None):rod(pt(*a),pt(*b),rad*h,k,9,end*h if end!=None else end)
    for s in (-1,1):
        line((s*.105,0,.05),(s*.115,0,.36),.085,'ink')
        el(s*.116,-.038,.074,.10,.146,.072,'ink')
    line((0,0,.219),(0,0,.525),.244,col,.166)
    line((0,0,.242),(0,0,.281),.249,'gold',.238)
    line((0,0,.42),(0,0,.713),.203,col,.235)
    line((0,0,.454),(0,0,.545),.214,'beam')
    line((-.159,-.168,.741),(.125,-.199,.491),.036,'gold')
    for s in (-1,1):
        el(s*.22,0,1.147,.115,.088,.123,'ink')
        elbow=(s*.325,-.09,.55)
        palm=(s*.25,-.25,.416)
        if role=='pole' and s==1:elbow=(.32,-.195,.724);palm=(.429,-.335,.875)
        if role=='mail':elbow=(s*.34,-.09,.57);palm=(s*.16,-.31,.616)
        if role=='buyer' and s==-1:elbow=(-.34,-.185,.62);palm=(-.28,-.39,.72)
        line((s*.175,0,.67),elbow,.112,col,.136)
        line(elbow,palm,.14,col,.091)
        el(*palm,.088,.106,.092,'ink')
    el(0,0,.968,.292,.263,.267,'rice')
    for s in (-1,1):
        el(s*.129,-.205,.958,.095,.069,.117,'ink')
        el(s*.112,-.265,.989,.038,.017,.041,'plank')
        el(s*.112,-.271,.994,.034,.016,.036,'ink')
        el(s*.112-.006,-.288,1.004,.014,.007,.015,'pearl')
    el(0,-.248,.887,.113,.081,.081,'ivory')
    el(0,-.321,.913,.051,.029,.035,'black')
    for s in (-1,1):line((0,-.328,.879),(.039*s,-.321,.893),.006,'cedar')
    if role in ('pole','buyer','mail'):
        line((0,0,1.175),(0,0,1.395),.394,'hat' if role!='mail' else 'red',.035)
        line((0,0,1.159),(0,0,1.202),.399,'gold' if role!='mail' else 'enamel',.372)
        line((0,0,1.395),(0,0,1.456),.057,'red',.017)
    if role=='pole':
        line((.962,-.916,-.64),(.188,-.07,1.562),.033,'hat')
        line((.963,-.916,-.64),(.873,-.824,-.41),.064,'cedar',.044)
    if role=='mail':
        box(*pt(0,-.389,.615),h*.425,h*.055,h*.291,'rice',r)
        for s in (-1,1):line((s*.21,-.421,.757),(0,-.425,.615),.013,'red')
        el(0,-.443,.594,.048,.018,.048,'wax')
        line((-.211,-.421,.469),(-.061,-.421,.581),.005,'hat')
        line((.211,-.421,.469),(.061,-.421,.581),.005,'hat')
        for j in (0,1,2):
            line((.091,-.421,.704+.018*j),(.164,-.421,.704+.018*j),.004,'wine')
        for q in (-1,1):
            el(.185*q,-.402,.59,.067,.035,.061,'ink')
            line((.183*q,-.289,.727),(.218*q,-.261,.621),.035,'gold')
        line((0,-.324,1.221),(0,-.174,1.317),.034,'enamel',.023)
        for s in (-1,1):line((0,-.29,1.25),(.069*s,-.213,1.282),.022,'enamel')
        box(*pt(0,.225,.521),.377*h,.23*h,.479*h,'cedar',r)
        box(*pt(0,.225,.668),.412*h,.244*h,.055*h,'gold',r)
def cutter(name,x,y,z,h,r,roofed=True):
    def pt(a,b,c):return (x+h*(a*cos(r)-b*sin(r)),y+h*(b*cos(r)+a*sin(r)),z+c*h)
    def line(p,q,a,k,end=None):rod(pt(*p),pt(*q),h*a,k,7,None if end is None else end*h)
    def panel(a,b,c,d,e,f,k):box(*pt(a,b,c),h*d,h*e,h*f,k,r)
    def edge(t):return .686*(1-.63*t**4)
    def rim(t):return .50+.42*t**6
    for i in range(22):
        a=-1+i/11;b=-1+(i+1)/11
        for s in (-1,1):
            plane([pt(edge(t)*s*m,t*2.38,u) for t,m,u in ((a,.72,-.126),(b,.72,-.126),(b,1,rim(b)),(a,1,rim(a)))],'ink')
            for off,th,k in ((0,.058,'red'),(-.07,.026,'enamel'),(-.32,.03,'gold')):
                line((s*edge(a),a*2.38,rim(a)+off),(s*edge(b),b*2.38,rim(b)+off),th,k)
        panel(0,2.38*(a+b)/2,.354+.283*a**6,edge(a)*1.92,.209,.075,pick(['cedar','plank','plank']))
    for s in (-1,1):
        panel(0,s*2.38,.45,.54,.06,.917,'beam')
        panel(0,s*2.38,.947,.62,.087,.096,'gold')
        panel(0,s*1.64,.49,.99,.146,.118,'red')
    if roofed:
        for u in (-.54,0,.54):
            for k in range(11):
                a=k/11*pi;b=(k+1)/11*pi
                def curve(t,Y):return pt(.714*cos(t),Y,.739+.708*sin(t))
                plane([curve(a,u-.268),curve(a,u+.268),curve(b,u+.268),curve(b,u-.268)],'teal' if k%2 else 'jade')
                if u:
                    rod(curve(a,u*1.5),curve(b,u*1.5),.048*h,'gold')
            for s in (-1,1):
                line((s*.635,u,.476),(s*.635,u,1.11),.05,'cedar')
                panel(.523*s,u,.708,.05,.537,.371,'silk')
        panel(0,0,1.436,.074,1.662,.093,'gold')
        line((-.364,-2.07,.54),(-.364,-2.07,1.91),.048,'red')
        line((-.364,-2.07,.715),(-.364,-2.07,.833),.062,'gold')
        line((-.364,-2.07,1.654),(-.364,-2.07,1.727),.062,'gold')
        line((-.843,-2.07,1.857),(-.253,-2.07,1.857),.046,'gold')
        lantern(*pt(-.785,-2.07,1.851),.219*h,0)
        lamp(pt(-.75,-2.13,1.25),105*h,'ff8d27',.34,'Bow light')
        panel(0,-.889,.833,.771,.447,.66,'plank')
        letter(*pt(.04,-1.154,.84),h*.615)
        keeper(*pt(.025,1.304,.402),'rust',r+.67,1.16*h,'pole')
        keeper(*pt(-.038,-1.51,.421),'teal',r+.484,1.014*h,'mail')
    else:
        for k in range(4):
            panel(0,-1.37+.667*k,.696,1.03,.588,.56,'wine')
            for t in (-.32,.32):panel(t,-1.37+.667*k,.684,.06,.615,.594,'hat')
        keeper(*pt(.063,1.408,.43),'teal',r+.74,1.167*h,'pole')
        lantern(*pt(0,-2.13,1.367),.211*h,2)
        line((0,-2.13,.79),(0,-2.13,1.432),.057,'gold')
    for i in range(35):
        u=rand(-1.3,1.10)
        s=pick([-1,1]);a=edge(u)*s+rand(.021,.45)*s
        b=u*2.1
        line((a,b,.04),(a+s*.03,b+rand(.04,.27),.039),.014,pick(['foam','foam','water2']))
    finish(name)
cutter('Imperial post skiff',.236,-4.08,0,1.09,-.14)
cutter('Black freight',-1.225,-8.926,0,.878,.124,False)
cutter('The next crossing',-.75,7.56,0,.783,.15,False)
keeper(-2.63,-2.51,.953,'jade',.622,1.09,'mail')
keeper(-2.751,-4.489,.578,'cherry',.949,1.053,'buyer')
keeper(.03,2.14,2.339,'teal',-.58,1.053,'mail')
keeper(.96,2.34,2.21,'cherry',.37,.84)
keeper(-5.7,-2.63,.912,'rust',.651,.964)
keeper(-6.1,-3.59,.916,'wine',2.43,.84,'buyer')
finish('Letter carriers')


section('05  |  A black market, a bright awning')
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
def stall(x,y,z,w,d,h,post=False):
    col,color,edge=('red','rust','enamel') if post else ('plum','lilac','orchid')
    for s in (-1,1):
        for t in (-1,1):
            bx=x+s*(w/2-.13);by=y+t*(d/2-.14)
            zrod(bx,by,z,.064,h+.002,'cedar')
            for k in (.9,h-.22):zrod(bx,by,z+k,.071,.09,'gold')
        rod((x-w/2-.19,y+s*d/2,z+h),(x+w/2+.19,y+s*d/2,z+h),.079,'gold')
        lantern(x+s*w*.454,y-d/2,z+h-.246,.208,0 if post else 2)
    for i in range(11):
        a=(i/11-.5)*(w+.6);b=((i+1)/11-.5)*(w+.6)
        k=color if i%2 else col
        for j in range(8):
            def uv(q,v):
                return x+q,y+v*(d/2+.21),z+h+(.59*(1-abs(v))**2+.096*(q/w*2)**2)
            y1=-1+j/4;y2=y1+.25
            plane([uv(a,y1),uv(b,y1),uv(b,y2),uv(a,y2)],k)
            rod(uv(a,y1),uv(a,y2),.017,edge,5)
        pa=V(uv(a,-1));pb=V(uv(b,-1))
        pt=pa-V((0,0,.305));pu=pb-V((0,0,.305))
        pv=(pt+pu)*.5-V((0,0,.119))
        plane([pa,pt,pv,pu,pb],k)
        rod(pt,pv,.019,'gold',5);rod(pu,pv,.019,'gold',5)
    box(x,y-d*.325,z+.467,w-.14,d*.365,.943,'cedar')
    box(x,y-d*.332,z+.97,w+.15,d*.437,.115,'plank')
    for p in (.152,.81):box(x,y-d*.325,z+p,w-.09,d*.421,.12,'rust')
    box(x,y-d*.325,z+.744,w-.06,d*.447,.041,'gold')
    for i in (-1,0,1):
        box(x+w*i*.309,y-d*.5-.058,z+.478,.07,.069,.835,'gold')
    lamp((x,y-.87*d,z+h-.59),102,'ff803c' if post else '87ffe7',.62)
# Right bank. The herb shop with its scales faces the stairs.
stand(3.11,-1.98,.838,1.93,2.53)
stall(5.41,-1.051,.923,3.48,1.62,2.378)
keeper(5.198,-.918,1.271,'lilac',-.179,1.172,'buyer')
for i in range(4):
    for j in (0,1):
        pots(5.732+.304*i,-1.608+j*.339,1.951,pick(['teal','lilac','orchid']),.355+.157*j,'poppy')
scales(4.409,-1.601,1.952,.881)
basket(5.006,-1.577,1.95,.236,'poppy')
for p in range(4):
    pots(3.99+p*.66,-2.267,.921,pick(['wine','plum','teal']),.789,'red')
basket(6.56,-2.59,.901,.563,'poppy')
basket(6.17,-3.26,.916,.383,'orchid')
greenery(7.29,-2.2,.912,1.236)
greenery(7.51,-2.98,.91,.934)
zrod(6.941,-2.272,.867,.068,3.26,'cedar')
banner(6.941,-2.38,4.01,1.566,.841,'poppy')
keeper(4.21,-3.17,.925,'wine',-2.67,.98,'buyer')
keeper(5.13,-3.54,.925,'plum',.785,1.015)
keeper(2.769,-1.648,.923,'teal',-.943,.976,'buyer')
keeper(3.5,-.37,.91,'plum',-.785,.842)
chest(2.39,-3.01,.916,.504)
chest(2.92,-3.02,.916,.529)
pots(2.45,-3.01,1.36,'bottle',.34,'poppy')
finish('The violet counter')
# Weighing-house, lacquered parcel trays, wicker sacks.
stall(-6.763,-5.531,.923,3.47,1.88,2.052,True)
keeper(-7.02,-5.33,1.354,'teal',.3,1.039)
bundle(-5.537,-6.121,1.952,4)
bundle(-6.153,-6.151,1.952,2)
bundle(-7.726,-6.066,1.952,3)
scales(-6.962,-6.163,1.95,.93)
chest(-5.573,-7.005,.923,.934,True)
bundle(-5.592,-7.012,1.743,2)
chest(-4.612,-6.77,.923,.757,True)
chest(-4.503,-5.939,.923,.841,True)
chest(-4.548,-6.089,1.673,.635,True)
keeper(-6.87,-7.32,.921,'red',-2.26,1.07,'buyer')
keeper(-4.559,-4.24,.927,'red',-.74,1.032,'mail')
greenery(-4.222,-2.28,.932,.873)
greenery(-4.539,-2.343,.932,.726)
greenery(-7.362,-2.645,.923,1.16)
finish('The parcel exchange')
# Houseboats use this ladder when the tide is out.
stand(2.85,-6.152,.635,1.33,3.05)
stairs(3.34,-7.136,.219,0,.317,1.04,.118,6)
chest(2.743,-4.967,.711,.78)
basket(2.79,-5.867,.702,.443,'orchid')
basket(2.643,-6.59,.707,.339,'red',True)
keeper(3.994,-5.885,.931,'jade',-.343,1.11,'mail')
for a in (0,1,2):
    chest(6.72,-6.06+a*.79,.937,.919)
    if a:chest(6.719,-6.068+a*.78,1.733,.842)
for a in range(6):
    pots(5.9-.863*(a%2),-6.81+.72*(a//2),.924,'plum',.974,'orchid')
keeper(6.73,-7.23,.927,'red',-.693,.936)
keeper(7.58,-6.64,.928,'jade',.14,.892,'buyer')
roof(6.06,-10.57,2.64,5.12,4.29,1.31)
box(6.06,-10.57,1.78,4.031,3.72,1.806,'wine')
roof(10.63,-8.66,3.058,4.58,5.46,1.127,['rust','red','wine'],'rust','gold')
box(10.63,-8.66,1.83,3.817,4.582,2.438,'ink')
finish('Dock of the narrow steps')
# Pier lanterns and reflections.
for sx,ys in ((3.94,-7.14),(-3.81,-7.11),(8.023,-3.69),(-8.36,-2.26)):
    zrod(sx,ys,.83,.094,2.773,'cedar')
    zrod(sx,ys,3.613,.12,.10,'gold')
    for t in (-1,1):
        bx=sx+t*.34
        rod((sx,ys,3.586),(bx,ys,3.586),.048,'gold')
        lantern(bx,ys,3.52,.208,1 if t==-1 else 0)
    lamp((sx-.095,ys-.11,2.709),95,'ff8336',.48)
chain((8.02,-3.69,3.41),(3.94,-7.14,3.65),.49,'grout',.021,5)
chain((-3.81,-7.11,3.60),(-8.36,-2.26,3.63),.52,'ink',.022,5)
finish('Lamp posts')


section('06  |  The lock that never sleeps')
# A raised grate and the two fallen chains under the steam gallery.
for x in (-3.71,1.746):
    box(x,7.804,1.95,.16,.26,4.04,'black')
    for z in (.58,1.93,3.24):
        box(x,7.758,z,.212,.359,.133,'gold')
    for j in range(10):
        xx=x+(.378 if x<0 else -.378)
        z=2.54+j*.189
        if j%2:
            rod((xx-.083,7.61,z-.082),(xx-.083,7.61,z+.082),.031,'gold')
            rod((xx+.083,7.61,z-.082),(xx+.083,7.61,z+.082),.031,'gold')
            rod((xx-.083,7.61,z-.082),(xx+.083,7.61,z-.082),.031,'gold')
            rod((xx-.083,7.61,z+.082),(xx+.083,7.61,z+.082),.031,'gold')
        else:
            rod((xx,7.61,z-.118),(xx,7.61,z+.118),.044,'hat')
for z in (3.987,4.336):
    box(-1.17,7.865,z,5.57,.21,.187,'cedar')
    box(-1.17,7.735,z+.037,5.61,.064,.07,'gold')
for i in range(15):
    x=-3.612+.344*i
    box(x,7.859,5.141,.107,.155,2.87,'ink')
    zrod(x,7.821,3.36,.018,.386,'hat',.121,5)
for x in (-3.26,1.81):
    y=8.871
    zrod(x,y,.11,.174,2.71,'ink')
    for z in (.62,1.526,2.619):zrod(x,y,z,.215,.092,'gold')
    lantern(x,y,2.633,.252,2)
    lamp((x,y-.298,2.013),65,'38e6ed',.542)
finish('Raised portcullis')
# Behind the blossom seller, a second red gate recedes into the dark.
box(-1.184,11.611,.794,6.44,1.02,.191,'red')
for i in range(17):
    x=-4.054+.351*i
    box(x,11.111,1.317,.076,.081,1.108,'red')
for z in (1.093,1.702):box(-1.184,11.111,z,6.362,.081,.084,'red')
for x in (-3.08,-2.16,-1.24,-.32,.60,1.52):
    lantern(x,11.117,1.629,.133,1)
finish('Beyond the bridge')
# A bank of blurred, moonlit windows where the cut disappears.
for i in range(15):
    fen(-8.412+.744*i,16.062,2.211,.664,1.416,False,3,'neon')
finish('Torch windows')
# Travellers come to buy passage.
for i in range(3):
    chest(-5.066-i*.87,-8.971,.923,.853,True)
    bundle(-5.11-i*.83,-8.99,1.678,2+i%2)
keeper(-4.101,-8.135,.906,'lilac',.812,1.08,'buyer')
keeper(-5.38,-8.021,.936,'jade',1.772,.849)
finish('Waiting for a boat')
# Gold dust and blue moths. Wing pairs use a folded paper cut.
for x,y,z in [(-1.976,-1.747,2.794),(5.431,-2.371,2.664),(3.964,-6.989,2.963),(-4.232,-6.63,3.712),(-4.035,-2.819,3.376),(.465,1.364,3.746)]:
    for j in range(5):
        px=x+rand(-.53,.53);py=y+rand(-.473,.473);pz=z+rand(-.423,.423)
        ell(px,py,pz,.011,.011,.016,'whitehot',n=5,rows=4)
for x,y,z in [(3.803,-2.986,2.699),(5.784,-2.221,2.313),(-3.179,-2.349,2.611),(-2.843,-2.092,2.819),(5.604,-3.414,2.452)]:
    for s in (-1,1):
        plane([(x,y,z),(x+s*.063,y+.029,z+.105),(x+s*.105,y-.02,z+.083),(x+s*.06,y-.066,z+.037)],'neon')
        plane([(x,y,z),(x+s*.049,y-.064,z+.041),(x+s*.037,y-.087,z-.034)],'pearl')
finish('Night moths')


section('07  |  The tunnel light')
cam=bpy.data.cameras.new('Canal orthographic')
co=bpy.data.objects.new('Lantern keeper',cam)
group.objects.link(co);sc.camera=co
cam.type='ORTHO';cam.ortho_scale=20.5
at=V((-.20,-1.24,2.99))
co.location=at+V((11,-23,13))
co.rotation_euler=(at-co.location).to_track_quat('-Z','Y').to_euler()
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
skiff=photo('The last ferry',(1.316,-10.83,1.701),(-.525,-4.827,1.419),33,1.36)
send=photo('Receipt of a letter',(-.401,-5.217,3.104),(-2.595,-2.562,1.709),43,.65)
market=photo('Mothmilk',(4.535,-6.823,3.558),(5.335,-1.619,2.353),36,1.49)
shots=[co,skiff,send,market]
names=['UnderRedStair','FerryLight','TheReceipt','Mothmilk']
lamp((-5,-3,14),1340,'74d5ff',10,'A shaft of blue','AREA',(-3,-1,1))
lamp((7,2,9),710,'5fe7ff',7,'The lower shaft','AREA',(5,-2,0))
lamp((3,-9,10),480,'9eafff',7,'Sky above the loading dock','AREA',(0,-1,0))
lamp((-1,5,4),220,'ffbd63',1.3,'Torch wall')
# A thin layer of air, collected only above the water.
v=bpy.data.materials.new('Canal night vapour');v.use_nodes=True
nodes=v.node_tree.nodes
fog=nodes.new('ShaderNodeVolumeScatter')
fog.inputs['Color'].default_value=(.22,.68,.9,1)
fog.inputs['Density'].default_value=.0120
v.node_tree.links.new(fog.outputs['Volume'],nodes['Material Output'].inputs['Volume'])
v.node_tree.links.remove(nodes['Material Output'].inputs['Surface'].links[0])
mats['fog']=v
box(0,4,4,31,30,10,'fog')
haze=finish('Shaft haze')
haze.display_type='WIRE'
sc.cycles.volume_bounces=0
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
    sc.render.filepath='//UnderRedStair.png'
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'UnderRedStair.blend'),compress=True)
print(f'Scene generated with {sum(len(mesh.polygons) for mesh in bpy.data.meshes):,} polygons', flush=True)
for idx in map(int,os.environ.get('SHOTS','0123')):
    sc.frame_set(idx+1)
    sc.camera=shots[idx]
    sc.render.filepath=str(root/(f'draft{preview}{idx}.png' if preview else names[idx]+'.png'))
    bpy.ops.render.render(write_still=True)
    if not preview:
        plate(sc.render.filepath, ['stair','boat','post','market'][idx])
