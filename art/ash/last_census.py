"""The Ash Interregnum • The Last Census
Blender 4.5 LTS. Run in a clean directory with Blender's --python or bpy.
DRAFT=1 for a faster, smaller proof image. SAMPLES defaults to 10.
The finished native plate is ash.bgra. Its PNG proof is ash.png.
The full stage and double resolution render are LastCensus.blend and LastCensus.png.
Designed for this project. No external images, textures or fonts used.
"""
from pathlib import Path
import bpy as B
from math import sin,cos,tau,pi,exp
from mathutils import Vector as V,Matrix as M
from random import Random
import os,struct,zlib
draft=bool(int(os.getenv('DRAFT','0')))
B.ops.wm.read_factory_settings(use_empty=True)
sc=B.context.scene
sc.name="The Last Census"
rng=Random(5363)
rand=rng.uniform
def tint(s):
    return tuple((int(s[i:i+2],16)/255)**2.2 for i in (0,2,4))
def color(name,hex_,emit=.21,metal=.0,rough=.48):
    col=tint(hex_)+(1,)
    m=B.data.materials.new(name)
    m.diffuse_color=col
    m.use_nodes=True
    a=m.node_tree.nodes['Principled BSDF'].inputs
    a['Base Color'].default_value=col if emit<1 or name=='Canal' else (0,0,0,1)
    a['Roughness'].default_value=rough
    a['Metallic'].default_value=metal
    a['Emission Color'].default_value=col
    a['Emission Strength'].default_value=emit
    a['Specular IOR Level'].default_value=.27 if emit<1 else 0
    mats[name]=m
    return name
mats={}
ink=color('Obsidian','07141e',.36,.24)
deep=color('Dragon in shadow','051526',.5,.36,.28)
jade=color('Peacock','0d525d',.35,.24,.33)
teal=color('Aged bronze','238486',.25,.3,.36)
green=color('Celadon','6db99c',.36,.24)
gold=color('River gold','e89d4c',.32,.58,.32)
rim=color('Filigree','ffa847',1.7)
brass=color('Horn','a65b35',.47,.48)
fang=color('Ivory','ffe2aa',.7)
soot=color('Smoke','201825',.34)
mouth=color('Tongue','b72521',.46)
verm=color('Lacquer','b5311c',.35)
blood=color('Vermilion','5c141e',.31)
fire=color('Embers','ff3a09',2.4)
sun=color('Solar metal','ff8324',2.55)
candle=color('Rice paper','ffb343',4.7)
heart=color('Fire white','ffe1ac',7.2)
aqua=color('Phosphor','6dfbd7',2.2)
tile=color('Tiles','122134',.34,.22)
wash=color('Rain blue','335768',.45)
silt=color('Wet stone','273042',.18,.23)
wall=color('Old brick','81332e',.21)
canal=color('Canal','0d2836',.26,.82,.113)
points=[]; polys=[]; slots=[]; palette={}
def face(ids,c):
    polys.append(ids);slots.append(palette.setdefault(c,len(palette)))
def poly(v,c):
    k=len(points);points.extend(v);face(tuple(range(k,k+len(v))),c)
def done(name,smooth=False):
    geo=B.data.meshes.new(name)
    geo.from_pydata(points,[],polys)
    for c in palette:geo.materials.append(mats[c])
    geo.polygons.foreach_set('material_index',slots)
    if smooth:geo.polygons.foreach_set('use_smooth',[True]*len(slots))
    geo.update()
    ob=B.data.objects.new(name,geo)
    sc.collection.objects.link(ob)
    points.clear();polys.clear();slots.clear();palette.clear()
    return ob
def box(x,y,z,w,d,h,c):
    k=len(points)
    points.extend([(x+i*w*.5,y+j*d*.5,z+l*h*.5) for l in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
    for f in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
        face(tuple(k+a for a in f),c)
def band(n,k,c):
    for i in range(n):
        j=(i+1)%n
        face((k+i,k+j,k+n+j,k+n+i),c if isinstance(c,str) else c[i])
def egg(p,s,c,n=12,a=0,b=0):
    m=M.Rotation(b,3,'Z')@M.Rotation(a,3,'Y')
    for j in range(n//2+1):
        h=pi*(j/(n//2)-.5);k=len(points)
        for i in range(n):
            t=tau*i/n
            points.append(V(p)+m@V((s[0]*cos(h)*cos(t),s[1]*cos(h)*sin(t),s[2]*sin(h))))
        if j:band(n,k-n,c)
def ball(p,r,c,n=10):egg(p,(r,r,r),c,n)
def smooth(a,seg):
    if seg==1:return a
    b=[a[0]]+a+[a[-1]];res=[]
    for j in range(1,len(b)-2):
        u,v,w,x=b[j-1:j+3]
        for i in range(seg):
            t=i/seg
            res.append(v+.5*t*((w-u)+t*((2*u-5*v+4*w-x)+t*(-u+3*v-3*w+x))))
    return res+[a[-1]]
def tube(path,r,c,n=8,seg=1,ov=1,up=(0,1,0)):
    p=smooth(list(map(V,path)),seg)
    sizes=smooth(r,seg) if isinstance(r,list) else [r]*len(p)
    axis=V(up)
    rings=[]
    for j,v in enumerate(p):
        t=(p[min(len(p)-1,j+1)]-p[max(0,j-1)]).normalized()
        if abs(axis.dot(t))>.999:axis=V((1,0,0))
        side=t.cross(axis).normalized();axis=side.cross(t)
        R=max(.0005,sizes[j])
        k=len(points)
        rings.append((v,axis,side,t,R))
        for i in range(n):
            a=tau*i/n
            points.append(v+axis*(R*cos(a))+side*(R*ov*sin(a)))
        if j:band(n,k-n,c)
        else:face(tuple(range(k+n-1,k-1,-1)),c if isinstance(c,str) else c[0])
    face(tuple(range(k,k+n)),c if isinstance(c,str) else c[0])
    return rings
def stick(a,b,r,c,n=7):tube([a,b],r,c,n)
def hoop(x,y,z,r,w,c,n=90):
    tube([(x+r*cos(i*tau/n),y,z+r*sin(i*tau/n)) for i in range(n+1)],w,c,5)
def disc(x,y,z,r,c,n=128):poly([(x+r*cos(i*tau/n),y,z+r*sin(i*tau/n)) for i in range(n)],c)

# A sun pierced by the hours • bronze calendrical dial
def horizon():
    za=4.16
    for j in range(78):
        t=j/77;u=j*.2-5
        h=max(0,min(1,(u+1.6)/9))**.8
        val=''.join('%02x'%round(a+(b-a)*h) for a,b in zip((255,102,38),(43,20,47)))
        c=color('Evening %02d'%j,val,1.15)
        poly([(-15,20,u),(15,20,u),(15,20,u+.21),(-15,20,u+.21)],c)
    cx,cy,cz=-3.28,12,4.04
    disc(cx,cy,cz,3.52,sun)
    disc(cx,cy-.05,cz,3.35,color('Sun heart','ffb448',2.9))
    for i,r in enumerate((3.59,3.72,4.15,4.2,4.8,5.8,6.0)):
        hoop(cx,cy-.12,cz,r,.017 if i<4 else .008,rim if i%2 else fire,144)
    for i in range(120):
        a=pi*i/60
        t=V((cos(a),0,sin(a)))
        p=V((cx,cy-.12,cz))
        stick(p+t*3.79,p+t*(4.12 if i%5==0 else 3.94),.021 if i%5==0 else .009,rim)
        if not i%5:ball(p+t*4.37,.054,candle)
    for i in range(86):
        x=rand(-12,11);y=rand(9,10.5);z=rand(1,9.5)
        w=rand(.05,1.9)
        egg((x,y,z),(w,.03,rand(.009,.048)),rng.choice([rim,sun,fire]),8)
    done('01 • The celestial clock')
    for j,(y,c) in enumerate([(10,'a83d2b'),(8,'762833'),(6,'451e31')]):
        c=color('River haze '+str(j),c,1)
        h=2
        for i in range(-74,74):
            x=i*.19
            l=max(.12,abs(x)*.38+rand(-.5,.5)-.3)
            ny=h*.83+.17*l+rand(-.19,.16)
            poly([(x,y,-4),(x+.19,y,-4),(x+.19,y,ny),(x,y,h)],c)
            h=ny
            if i%6==0:
                for k in range(3):
                    box(x,y-.4,h+.22*k,.32-k*.06,.3,.34,c)
                    box(x,y-.4,h+.22*k+.16,.56-k*.075,.39,.054,c)
                stick((x,y-.4,h),(x,y-.4,h+1.09),.017,c)
    done('02 • A thousand rooftops')
horizon()

# One graduated serpentine body, with lamellar armor, finlets and tidal ribbons
def beast():
    sk=[(-1.24,-.85,6.96),(.05,.15,7.44),(2.4,1.78,7.85),(5.15,2.21,7.16),(7.02,1.83,5.39),(7.1,1,3.17),(5.99,-1.47,2.32),(3.23,-2.54,2.58),(.09,-2.03,3.71),(-3.45,-.57,3.29),(-5.68,.43,1.69),(-6.28,.72,.41),(-5.23,1.77,-.42),(-2.85,2.53,.54),(.5,2.68,1.03),(5.43,2.63,-.44),(8.26,1.66,.81),(9.32,.48,2.5)]
    sizes=[1.31,1.26,1.25,1.18,1.09,1.01,.95,.86,.82,.71,.62,.58,.54,.49,.42,.31,.21,.008]
    body=tube(sk,sizes,deep,32,12)
    done('03 • The old river',True)
    # Place the armor by arc length rather than by knuckle. Stagger alternate ranks.
    scale1=color('Oil black','10313c',.45,.3)
    scale2=color('Verdigris','155059',.59,.28)
    scale3=color('Tarnish','173946',.62,.29)
    scale4=color('High tide','137276',.47,.3)
    scale5=color('Salt edge','3b9991',.82,.24)
    count=18
    span=[0]
    for i in range(len(body)-1):
        span.append(span[-1]+(body[i+1][0]-body[i][0]).length/max(body[i][4],.21))
    def plate(s,a,k=1):
        from bisect import bisect_left
        i=max(1,min(len(body)-1,bisect_left(span,s)))
        z=(s-span[i-1])/(span[i]-span[i-1])
        p,u,v,t,r=tuple(body[i-1][j]*(1-z)+body[i][j]*z for j in range(5))
        return p+k*r*(u*cos(a)+v*sin(a)).normalized()
    cols=int(span[-1]/.32)
    for j in range(2,cols-3):
        s=j*.32
        for i in range(count):
            a=tau*(i+.5*(j%2))/count
            if i<2 or i>16:continue
            pa=lambda q,z,k:plate(s+q,a+z,k)
            spine=pa(.06,0,1.083)
            mat=rng.choice([scale1,scale2,scale2,scale3,scale2,scale2,scale3])
            if i in [4,5]:mat=rng.choice([scale2,scale4])
            if i in [12,13]:mat=brass
            edge=gold if i in [3,12,13] else scale5 if i in [5,6] else scale4
            outline=[pa(-.23,0,1),pa(-.125,-.181,1.017),pa(.14,-.176,1.063),pa(.29,-.109,1.083),pa(.363,0,1.103),pa(.29,.109,1.083),pa(.14,.176,1.063),pa(-.125,.181,1.017)]
            for h in range(8):
                poly((outline[(h+1)%8],outline[h],spine),mat)
            for h in range(2,6):
                u,v=outline[h:h+2]
                poly((u,v,v*.875+spine*.125,u*.875+spine*.125),edge)
    for j,(p,u,v,t,r) in enumerate(body):
        if j%4 or r<.07:continue
        side=v
        tube([p+side*r*.82,p+side*r*1.22+t*.15*r,p+side*r*1.45+t*.47*r,p+side*r*1.62+t*.78*r],[.22*r,.14*r,.081*r,.002],gold,8,3)
        tube([p+side*r*.9,p+side*r*1.22+t*.15*r,p+side*r*1.42+t*.44*r],[.19*r,.11*r,.002],fire,8,3)
    for a,c,w in [(2.35,gold,.031),(2.4,green,.016),(4.25,gold,.035),(4.18,rim,.014)]:
        tube([p+r*1.125*(u*cos(a)+v*sin(a)) for p,u,v,t,r in body],w,c,6)
    done('04 • Ten thousand scales')
beast()


# The abacus is also a bridal necklace. One shell for every winter without a human seal.
pearl=color('Nacre','81f9de',1.6,.3)
iris=color('Mother of pearl','e2ffdb',2.7)
def coin(p,r,material=pearl):
    x,y,z=p
    egg(p,(r,.044,r),gold,16)
    egg((x,y-.034,z),(r*.85,.022,r*.85),material,16)
    egg((x-.016,y-.051,z+.014),(r*.54,.012,r*.54),iris,14)
    egg((x,y-.073,z),(r*.17,.012,r*.17),deep,10)
def strand(path,r,n):
    curve=smooth(list(map(V,path)),n)
    tube(curve,.018,rim,5)
    for i,p in enumerate(curve):
        if i%2==0:coin(p,r*(1.33 if i%8==0 else 1))
        else:ball(p,.042,gold,8)
def crest(path,r,base,tip,w=1,up=(0,1,0)):
    seq=tube(path,r,base,10,5,w,up=up)
    for i in [-.7,.6]:
        tube([p+u*i*b+v*b*w*.75 for p,u,v,t,b in seq],[min(.027,b*.18) for p,u,v,t,b in seq],tip,5)
def head():
    # Face is built in the frame of the skull
    turn=M.Rotation(.29,3,'Z')@M.Rotation(-.23,3,'Y')
    center=V((-1.45,-1.03,7.07))
    def local(name,smooth=False):
        points[:]=[center+turn@V(p) for p in points]
        done(name,smooth)
    # Crown • one tine for each basin that failed the census
    for k in [-1,1]:
        for y0 in [.68]:
            y=y0*k
            skull=[(.32,y,.62),(.89,y*1.35,1.22),(1.25,y*1.4,1.65),(2.39,y*1.97,1.94),(3.03,y*2.27,2.28),(3.43,y*2.8,2.76)]
            radii=[.292,.232,.188,.109,.077,.001]
            crest(skull,radii,brass,rim)
            for j in [1,2,3]:
                x,y1,z=skull[j]
                crest([skull[j],(x-.068,y1*1.22,z+.38),(x+.08,y1*1.55,z+.73),(x+.46,y1*1.9,z+1.06)],[.13,.092,.053,0],brass,fang)
            for j in [1,2,3]:
                x,y1,z=skull[j]
                tube([(x-.053,y1,z-.05),(x+.05,y1,z+.05)],radii[j]+.041,gold,12)
            x,y1,z=skull[2]
            strand([(x,y1,z),(x+.45,y1*1.31,z-.47),(x+1.15,y1*1.65,z-.27),(x+1.73,y1*1.8,z+.62)],.081,5)
    local('05 • Antlers of the collector')
    # Swept fins behind the face
    for k in [1,-1]:
        for i in range(13):
            t=i/12
            x=rand(.31,.76)
            y=k*rand(.58,.97)
            z=1.04-t*2.22
            w=rand(1.2,1.9)
            h=.85-1.55*t
            a=[(x,y,z),(x+.42,k*1.25,z+.15*h),(x+.7*w,k*1.4,z+.64*h),(x+w,k*1.51,z+.72*h),(x+w+.24,k*1.6,z+.95*h+.43)]
            crest(a,[.17,.223,.19,.077,0],rng.choice([verm,blood,gold]),rim,1.35)
    local('06 • Autumn mane')
    # Backlight outlines
    egg((0,0,0),(1.28,1.08,1.04),deep,28)
    egg((-.64,0,.14),(.78,.93,.69),jade,24)
    egg((-.34,0,.73),(.9,.72,.44),deep,20)
    egg((-1.42,0,-.135),(1.23,.704,.407),jade,24,-.045)
    egg((-2.31,0,-.025),(.56,.72,.405),deep,20,-.16)
    egg((-2.51,0,.029),(.336,.666,.345),jade,16)
    egg((-1.22,0,-.58),(1.63,.575,.43),blood,20,-.13)
    egg((-1.43,0,-.865),(1.3,.593,.176),verm,20,-.17)
    egg((-1.35,0,-1.09),(1.45,.604,.213),jade,20,-.135)
    egg((-2.59,0,-1.17),(.29,.58,.19),teal,16)
    for k in [1,-1]:
        egg((-.13,k*.72,-.52),(.986,.445,.693),jade,22)
        egg((-.22,k*.78,-.2),(.56,.436,.382),deep,20)
        # Nose pad with raised nostril
        egg((-2.58,k*.55,.16),(.277,.163,.192),teal,16,.34)
        egg((-2.62,k*.654,.175),(.212,.095,.119),ink,16,.34)
        egg((-2.63,k*.726,.184),(.122,.026,.046),fire,14,.34)
        for j in range(4):
            egg((-1.14-.23*j,.53*k,.14),(.16,.16,.16-.015*j),deep,12)
    local('07 • The head of Nacre',True)
    # Jaw and teeth
    for k in [1,-1]:
        y=k*.64
        for j in range(9):
            x=-2.51+j*.172;z=-.377+.04*sin(2*j)
            a=.525 if j==1 or j==7 else .20+rand(.0,.115)
            tube([(x,y,z),(x+.05,y*1.025,z-a*.63),(x+.185,y,z-a)],[.104,.061,0],fang,10,4)
            if j%2==0:
                z=-1.04+j*.027
                tube([(x+.07,y,z),(x+.132,y,z+.31)],[.11,.005],fang,9)
        tube([(-2.72,y*.7,-.23),(-2.52,y,-.357),(-2.12,y,-.331),(-1.4,y,-.39),(-.94,y*1.12,-.493),(-.62,y*1.45,-.31)],[.036,.084,.072,.079,.073,.028],gold,9,5)
        tube([(-2.81,y*.74,-1.11),(-2.56,y,-1.108),(-2.25,y,-1.065),(-1.22,y,-.98),(-.76,y,-.74)],[.024,.107,.08,.06,.022],gold,9,5)
        # Ear flanges
        crest([(.35,k*.72,.1),(.74,k*1.02,.2),(1.32,k*1.37,.46),(1.73,k*1.67,.77)],[.29,.27,.18,.0],deep,rim)
        crest([(.48,k*.745,.1),(.78,k*1.27,.19),(1.3,k*1.54,.41),(1.63,k*1.66,.64)],[.12,.15,.076,.0],teal,green)
        # Ember rim around each eye with vertical pupil
        x=-.714;y=k*1.038
        egg((x,y*.905,.156),(.602,.183,.39),ink,24,.34)
        egg((x,y*1.046,.164),(.471,.132,.269),fire,20,.35)
        egg((x-.062,y*1.119,.167),(.29,.10,.249),candle,22,.35)
        egg((x-.111,y*1.214,.164),(.075,.081,.229),ink,16,-.12)
        ball((x-.189,y*1.26,.249),.036,heart)
        # Brow and jaw plates
        crest([(-1.36,y*.7,.29),(-1.095,y*1.04,.31),(-.69,y*1.12,.506),(-.26,y*1.19,.708),(.23,y*1.26,.84),(.685,y*1.28,1.348)],[.038,.139,.18,.19,.148,0],teal,green)
        crest([(-1.02,y*1.06,.088),(-.84,y*1.12,-.13),(-.48,y*1.14,-.115),(.14,y*1.24,.146),(.63,y*1.41,.61)],[.03,.083,.124,.15,0],teal,green)
        tube([(-1.16,y*1.13,.18),(-.875,y*1.23,.289),(-.59,y*1.245,.378),(-.36,y*1.32,.516),(.18,y*1.37,.732)],[.016,.036,.049,.043,0],rim,7,5)
        for j in range(4):
            a=j*.215
            crest([(-.74+a*.46,y*.98,-.37-a),(-.25,y*1.19,-.32-a),(.24,y*1.25,-.185-a),(.98-a*.42,y*1.46,.132-a)],[.04,.158,.115,.0],teal if j%2==0 else jade,gold)
        # A pearl on the forehead 
        egg((-.81,.209*k,1.015),(.117,.084,.126),gold,14,-.9)
        egg((-.867,.23*k,1.061),(.074,.08,.101),iris,14,-.9)
        # A wind-bent chin ruff
        for j in range(5):
            x=-2.68+.177*j
            crest([(x,.43*k,-1.25),(x+.127,.556*k,-1.58),(x+.41,.62*k,-1.79),(x+.64,.58*k,-1.82),(x+.85,.55*k,-2.058)],[.113,.136,.093,.051,0],gold if j%2==0 else verm,rim)
    local('08 • The price of air')
    # Whiskers, chiseled out of the sun
    for side,s in enumerate([1,-1]):
        origin=center+turn@V((-2.52,s*.62,-.15))
        a=[origin,(-4.7,-1.7,6.54),(-5.4,-1.6,7.32),(-6.4,-1.54,7.56),(-7.35,-1.34,7.18),(-7.81,-1.47,7.63),(-7.16,-1.4,8.35)] if side==0 else [origin,(-4.51,-2.82,6.06),(-5.34,-3.11,5.266),(-6.55,-2.91,5.36),(-7.56,-2.85,6.21),(-8.49,-2.68,6.52),(-9.59,-2.61,6.21)]
        radii=[.144,.124,.105,.086,.068,.04,.0]
        seq=tube(a,radii,deep,12,8)
        tube([p+V((0,-.97*r,.08*r)) for p,u,v,t,r in seq],[r*.34 for p,u,v,t,r in seq],rim,6)
        strand([a[1],V(a[1])+V((.07,-.04,-.47)),V(a[1])+V((.45,-.09,-1.15))],.088,4)
    done('09 • Abacus whiskers',True)
head()
strand([(.04,-2.28,6.8),(.83,-2.15,6.15),(1.37,-1.66,5.86),(1.89,-1.27,6.23),(2.26,-.26,7.29)],.138,7)
strand([(.88,-2.31,7.13),(1.71,-1.83,6.33),(2.46,-1.35,6.25),(3.1,-.46,6.93)],.09,7)
for j in range(6):coin((1.37,-1.7,5.78-j*.27),.123 if j<5 else .19)
done('10 • What is owed',True)


# Red Stair. Eaves are curved in both directions. Seven rafters for each ministry.
def eaves(x,y,z,w,d,h,c=tile,finials=True,complete=False):
    def point(s,t,a):
        b=1-.78*t
        l=w*(s if a<2 else (-1 if a==2 else 1))
        v=d*(s if a>=2 else (-1 if a==0 else 1))
        return V((x+l*b,y+v*b,z+h*(.91*t**1.85+.39*(1-t)**2*abs(s)**3+.09*(1-abs(s))*t)))
    panels=20 if not draft else 12
    for a in range(4):
        if a==1 and not complete:continue
        for i in range(panels):
            s=-1+2*i/panels
            for j in range(5):
                t=j*.2
                pl=(point(s,t,a),point(s+2/panels,t,a),point(s+2/panels,t+.2,a),point(s,t+.2,a))
                poly(pl if a in [0,3] else pl[::-1],c)
            if i%2==0 or w>1.74:
                b=point(s,0,a)
                tube([point(s,j*.2,a) for j in range(6)],.015 if w<1 else .021,wash,5)
                ball(b,.025,gold,6)
                tube([b-V((0,0,h*.17)),b-V((0,0,.028))],.023,verm,5)
        line=[point(-1+2*i/panels,0,a) for i in range(panels+1)]
        tube([p-V((0,0,h*.15)) for p in line],.053,verm,6)
        tube(line,.027,gold,7)
        tube([p+V((0,-.021,.023)) for p in line],.011,rim,4)
        if a<2:
            for s in (-1,1):
                p=point(s,0,a)
                tube([point(s,j*.2,a) for j in range(6)],.043,brass,7)
                if finials:
                    f=[p-V((.24*s,0,.13)),p,p+V((.13*s,-.07,.16)),p+V((.15*s,-.09,.33))]
                    tube(f,[.085,.072,.05,.001],gold,8,3)
                    ball(p+V((.10*s,-.08,.1)),.044,candle)
                    tube([p+V((0,0,-.05)),p+V((0,0,-.42))],.012,brass)
                    egg(p+V((0,0,-.28)),(.068,.068,.115),fire,10)
                    ball(p+V((0,-.043,-.26)),.047,candle,6)
    box(x,y,z+h*.83,w*.34,d*.34,h*.18,c)
    for s in [-1,1]:
        tube([(x,y+s*.21*d,z+.88*h),(x+w*.26,y+s*.21*d,z+.9*h)],.036,brass)
def temple(x,y,z,w,h,levels,style):
    for k in range(levels):
        a=w*(1-k*.115)
        d=.69*a
        c=z+h*k
        t=c+h*.34
        s=h*.6
        box(x,y,t,a*1.28,d*1.31,s,wall)
        box(x,y,c,a*1.68,d*1.68,h*.19,blood)
        box(x,y,c+.06,a*1.70,d*1.73,.052,gold)
        for u in (-1,1):
            box(x,y+.662*d*u,t,1.02*a,.058,s*.78,candle if k%2==0 else sun)
            box(x,y+.706*d*u,t+s*.08,1.11*a,.044,s*.08,wall)
            for f in range(-6,7):
                p=x+f*a*.1
                box(p,y+.692*d*u,t,.032 if f%3 else .074,.079,s,verm if f%3==0 else blood)
            for j in (-1,1):
                box(x+.57*a*j,y+.64*d*u,t,.092,.119,s*1.31,verm)
            for j in range(-4,5):
                p=x+j*a*.148
                box(p,y+.85*d*u,c+h*.145,.037,.032,h*.26,verm)
            box(x,y+.85*d*u,c+h*.273,1.34*a,.038,.029,gold)
        box(x,y,c+h*.58,1.49*a,d*1.55,h*.16,verm)
        eaves(x,y,c+h*.59,a,d,h*(.79 if k==levels-1 else .60),tile,style>0,True)
    cap=z+(levels+.29)*h
    stick((x,y,cap-.46),(x,y,cap+.68),.045,brass)
    for j in range(4):
        egg((x,y,cap+.079*j),(.193-.033*j,.19-.033*j,.056),gold,10)
    ball((x,y,cap+.39),.069,candle)
    if style==2:hoop(x,y-.07,cap+.39,.26,.02,rim,36)
def lantern(x,y,z,r=.13):
    egg((x,y,z),(r,.83*r,r*1.33),fire)
    egg((x,y-r*.57,z+.009),(r*.74,.39*r,r*.96),candle)
    for s in [-1,1]:
        tube([(x,y,z+s*1.23*r),(x,y,z+s*1.43*r)],r*.57,brass)
    stick((x,y,z-1.4*r),(x,y,z-2.18*r),r*.079,gold)
def stair(x,y,z,w,n,rise,run):
    for j in range(n):
        p=y+j*run;h=z+j*rise
        box(x,p,h*.5,w,run*1.01,h,verm if j%4 else wall)
        box(x,p-run*.37,h,w,.04,.035,brass if j%4 else rim)
        for s in [-1,1]:
            l=x+s*w*.54
            box(l,p,h*.5,.23,run*1.01,h+.18,silt)
            if j%3==0:
                box(l,p,h+.25,.139,.14,.47,verm)
                ball((l,p,h+.5),.081,gold)
                if j%6==0:lantern(l,p,h+.66,.117)
    for s in (-1,1):
        l=x+s*w*.54
        stick((l,y,z+.412),(l,y+run*(n-1),z+rise*(n-1)+.41),.049,brass)
def palace():
    # The palace of sluices
    x=3.59;y=.19
    box(x,y,.97,4.40,2.65,2.42,wall)
    box(x,y,2.11,4.54,2.81,.24,verm)
    box(x,y,2.3,4.82,2.96,.17,gold)
    for s in (-1,1):
        box(x+2.19*s,y,1.13,.32,2.86,2.37,blood)
        for j in range(7):
            box(x+2.18*s,y-1.41,j*.331,.44,.22,.19,verm)
    temple(x,y,2.4,1.87,1.037,3,2)
    # Small shrines & lit riverfront
    for p,q,sz in [(-8.34,.3,1.085),(-10.18,1.97,.69),(-6.61,2.17,.66),(9.42,.41,1.05)]:
        box(p,q,.16,sz*3,.97,.76,silt)
        box(p,q,.57,sz*3.1,1.1,.167,verm)
        temple(p,q,.57,sz*1.59,.95*sz,2,1)
    done('11 • The ministry of sluices')
    # Three roads leading up to a shut gate
    for x,y,z,w,n,rise,run in [(3.59,-7.03,.061,2.27,16,.077,.23),(-8.36,-4.11,.071,1.47,9,.062,.32)]:
        stair(x,y,z,w,n,rise,run)
    done('12 • Steps dyed with vermilion')
    # The threshold abacus
    x=3.59;y=-3.47
    box(x,y,.61,3.86,.88,1.45,silt)
    for s in (-1,1):
        for j in range(5):box(x+s*1.574,y-.448,.138+j*.258,.615,.041,.175,wall if j%2 else blood)
    box(x,y,1.265,3.66,.97,.13,verm)
    for i in [-1,1]:
        box(x+.84*i,y,1.857,.14,.22,1.32,verm)
        box(x+.84*i,y,1.42,.24,.27,.21,brass)
        box(x+.84*i,y,2.253,.29,.32,.101,gold)
        lantern(x+1.13*i,y-.2,1.967,.16)
    box(x,y,2.38,2.52,.43,.21,verm)
    eaves(x,y,2.43,1.61,.58,.43,tile,True)
    strand([(x-.81,y-.21,2.25),(x,y-.22,2.068),(x+.81,y-.21,2.25)],.052,8)
    done('13 • The threshold abacus')
palace()


# One household unsurrendered. The pilot puts their child on the stern rail to ring the ferry bell.
def ferry(x,y):
    # Three planks of lacquer rise above the water
    length=1.83
    for s in [-1,1]:
        rimpath=[]
        for k in range(19):
            t=(k-9)/9
            p=V((x+t*length,y+s*(1-abs(t)**1.5)*.447,.274+abs(t)**4*.344))
            rimpath.append(p)
            bot=V((x+t*length*.86,y+s*(1-abs(t)**1.5)*.367,-.031))
            if k:
                poly((bot,last,top,p) if s>0 else (p,top,last,bot),blood)
            top=p;last=bot
        tube(rimpath,.061,ink)
        tube([p+V((0,s*.021,.031)) for p in rimpath],.028,rim,6)
        tube([V((x+(p.x-x)*.91,p.y+s*.054,p.z*.44)) for p in rimpath],.033,verm)
        tube([V((x+(p.x-x)*.954,p.y+s*.035,p.z*.73)) for p in rimpath],.017,gold)
    for i in range(13):
        box(x+.214*(i-6),y,.222,.205,.704-.031*abs(i-6),.058,wall)
    # A ferry pennant that once belonged to the old emperor
    pole=(x+1.07,y,.28)
    tip=(x+.92,y,1.84)
    tube([pole,tip],.038,brass)
    tube([(tip[0]-.38,y,1.75),(tip[0]+.38,y,1.75)],.027,gold)
    ball(tip,.073,candle)
    lantern(x+1.25,y,1.362,.214)
    tube([(x+1.25,y,1.75),(x+1.25,y,1.53)],.014,brass)
    for z in [1.756,1.648]:
        tube([(x+.91,y,z),(x+.57,y+.05,z-.02),(x+.39,y,z+.04),(x+.123,y,z-.019)],[.033,.038,.02,0],verm,6,5)
    # The billhooks and the last impossible sack of rice
    egg((x+.77,y,.377),(.29,.263,.19),brass,12)
    tube([(x+.72,y,.471),(x+.675,y,.675)],[.114,.079],gold)
    for j in range(3):
        tube([(x-.98+.1*j,y,.26),(x-1.24+.081*j,y,.86+j*.05)],.023,gold)
    def ferryman(x,y,z,s):
        def p(a,b,h):return (x+a*s,y+b*s,z+h*s)
        for i in (-1,1):
            egg(p(.115*i,0,.115),(.104*s,.14*s,.14*s),deep,10)
        tube([p(0,0,.17),p(0,0,.45),p(0,0,.68)],[.263*s,.177*s,.216*s],verm,14)
        tube([p(0,0,.21),p(0,0,.238)],.263*s,gold,14)
        egg(p(.035,0,.868),(.256*s,.202*s,.239*s),fang,18)
        for i in [-1,1]:
            ball(p(.188*i,0,1.026),.096*s,ink,10)
            egg(p(.123*i+.045,-.176,.88),(.076*s,.072*s,.096*s),ink,12,-.3*i)
            ball(p(.107*i+.067,-.234,.911),.017*s,fang,8)
        egg(p(.061,-.192,.808),(.122*s,.072*s,.074*s),fang,12)
        ball(p(.089,-.246,.84),.036*s,ink,8)
        tube([p(0,0,.637),p(0,0,.71)],.231*s,fire,16)
        tube([p(-.061,0,.648),p(-.23,0,.65),p(-.46,.093,.57),p(-.84,.11,.794)],[.086*s,.072*s,.074*s,0],verm,10,5)
        for i in (-1,1):
            tube([p(i*.159,0,.54),p(i*.227,-.051,.427),p(i*.302,-.121,.54)],[.106*s,.124*s,.087*s],ink,10)
        if s<1:
            tube([p(.313,-.168,.52),p(.456,-.206,1.14)],.016,rim)
            egg(p(.456,-.206,1.16),(.066,.066,.095),candle,10)
        else:
            stick(p(-.196,0,1.036),p(.27,0,1.088),.037,brass)
            tube([p(.048,0,1.054),p(.065,0,1.196)],[.36,.024],brass,14)
    ferryman(x+.129,y-.126,.25,1)
    ferryman(x-.65,y-.145,.249,.704)
    tube([(x-2.1,y-.72,-.16),(x+1.77,y-.46,1.174)],.026,brass)
    tube([(x-2.11,y-.72,-.139),(x-1.53,y-.68,.07)],[.091,.043],brass,6)
    done('14 • Pilot, apprentice and one sack of rice')
ferry(-2.01,-6.97)


# Ruyi vapor and suspended ashes
def currents():
    fog0=color('Vapour','3d1b32',1.36)
    fog1=color('Vapour outside','7c3131',1.11)
    fog2=color('Vapour gilded','e06b38',1.19)
    def cloud(cx,cy,cz,r,side):
        def loc(x,z,layer=0):
            return (cx+side*x*r,cy-.016*layer,cz+z*r)
        for ix,(x,z,w) in enumerate([(2.15,.27,.31),(.91,.46,.62),(1.59,.27,.429),(-1.,.27,.51),(-.029,.45,.86)]):
            disc(*loc(x,z,ix),w,fog0,40)
            line=[]
            for j in range(58):
                a=-.02+tau*1.42*j/57;u=w*(1-j/61)
                line.append(loc(x+u*cos(a),z+u*sin(a),ix+1))
            tube(line,.018*r,fog1,6)
            line2=[loc(x+w*cos(j*pi/32),z+w*sin(j*pi/32),ix+1) for j in range(32)]
            tube(line2,.012*r,fog2,6)
        for i in range(3):
            w=3.29-i*.55
            egg(loc(.24,.09-.106*i,14),(.71*w*r,.068*r,.126*r),fog0,16)
            stick(loc(.27-w*.67,-.13*i,19),loc(.28+w*.77,-.13*i,19),.014*r,fog1,5)
    for p in [(-10.25,5.41,7.28,1.15,1),(-9.23,3.29,3.71,.84,1),(9.87,4.42,7.88,1.42,-1),(10.75,3.2,4.27,.87,-1)]:
        cloud(*p)
    done('15 • Hot mountain breath')
    for i in range(320):
        x=rand(-11,11);y=rand(-4.6,.39);z=rand(.28,11.69)
        if abs(x)<6 and z>2.8 and rng.random()<.82:continue
        s=rand(.008,.027)
        egg((x,y,z),(s*.68,s*.68,s*rand(1.05,3.3)),rng.choice([sun,fire,fire,rim,candle]),6,.37)
    for j in range(5):
        x=rand(-8.03,-6.86);z=rand(6.92,8.9)
        tube([(x-.32,6.1,z+.24),(x-.154,6.1,z+.16),(x,6.1,z),(x+.137,6.1,z+.09),(x+.35,6.1,z+.192)],[0,.041,.049,.024,0],soot,6,4)
    done('16 • All that rises')
currents()

# Claw over the capital
def talons():
    # Shoulder and forearm
    a=[(3.63,1.08,7.37),(4.42,.17,7.24),(4.83,-.76,6.79),(4.61,-1.45,6.54),(3.65,-1.91,6.04),(2.57,-2.54,5.56),(2.08,-2.74,5.09),(1.63,-2.87,4.52)]
    a=[(x-1.147*max(0,z-5.81),y,z) for x,y,z in a]
    chain=tube(a,[.49,.569,.456,.419,.324,.294,.316,.398],jade,18,5)
    for j,(p,u,v,t,r) in enumerate(chain):
        if j%2==0:continue
        for k in range(6):
            n=-.9+.36*k
            c=-u*cos(n)+v*sin(n)
            egg(p+c*r*.94,(.137,.103,.176),teal if j%4==1 else jade,10,-.65)
        if j%6==1:
            tube([p+(v*cos(h*tau/17)+u*sin(h*tau/17))*r*1.069 for h in range(18)],.025,gold)
    egg((1.55,-2.86,4.27),(.59,.48,.41),jade,16)
    for j in range(4):
        x=.716+j*.475;y=-3.028-j*.134;z=3.82-.123*j
        path=[(1.683,-2.79,4.532),(.532*x+.694,y,4.33),(x,y-.159,z+.35),(x-.056,y-.295,z)]
        tube(path,[.183,.187,.139,.105],teal,12,4)
        crest([path[-1],(x-.165,y-.316,z-.39),(x-.125,y-.39,z-.626),(x+.05,y-.346,z-.748)],[.158,.127,.072,.008],fang,gold)
        tube([(x-.032,y-.224,z+.11),(x-.074,y-.312,z-.042)],.157,gold,12)
    # The six pledges of the high dragons
    for j in range(6):
        p,u,v,t,r=chain[11+j*4]
        coin(p-V((0,.602,.021)),.154)
    points[:]=[V((x+4.594,y,z-.561)) for x,y,z in points]
    done('17 • Six mountain pledges')
talons()


# Water. Every tile of the surface is physically present in the scene.
def flood():
    nx=151 if draft else 304
    for j in range(nx):
        y=7-21*j/nx
        for i in range(nx):
            x=-13+26*i/nx
            z=.022*sin(5*y+.67*x)+.021*sin(7*y-1.5*x)+rand(-.017,.017)
            points.append((x,y,z))
            if i and j:
                m=j*nx+i
                face((m,m-nx,m-nx-1,m-1),canal)
    done('21 • Water at the first step',True)
    for j in range(373):
        x=rand(-12.7,12.7);y=rand(-13,.32)
        r=rand(.03,.4)
        col=rng.choice([verm,rim,fire,candle]) if (abs(x+4)<2.0 or abs(x-4.5)<1.3) else rng.choice([teal,jade,green])
        egg((x,y,rand(.035,.12)),(r,.027,.01),col,6)
    done('22 • Lanterns on the water')
flood()
def lamp(typ,name,loc,power,c,size=1,target=(0,0,0)):
    l=B.data.lights.new(name,typ)
    ob=B.data.objects.new(name,l)
    sc.collection.objects.link(ob)
    ob.location=loc
    l.energy=power
    l.color=tint(c)
    if typ=='AREA':
        ob.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
        l.shape='DISK';l.size=size
    else:l.shadow_soft_size=size
lamp('AREA','Cinder crown',(-5,3,11),2550,'ff7122',5,(0,0,5))
lamp('AREA','Jade light',(-8,-7,11),840,'80ddf1',7,(0,0,5))
lamp('AREA','Headwaters',(5,-1,10),455,'73bee0',3.6,(5,.5,6))
lamp('AREA','Cradle',(6,-6,7),550,'ffa452',4,(2,-1,4))
lamp('AREA','The belly of the god',(0,-5,.65),470,'4ce6eb',5,(0,0,4))
lamp('POINT','The last unclaimed boat',(-.76,-7.62,1.5),23,'ff7a34',.3)
lamp('POINT','Eye of the storm',(-2.58,-2.96,6.98),34,'ff4a0a',.4)
world=B.data.worlds.new('The evening of the count')
world.color=(.04,.046,.084)
sc.world=world
cam=B.data.cameras.new('Ferry')
camera=B.data.objects.new('Ferry',cam)
sc.collection.objects.link(camera)
camera.location=(0,-28,10.94)
camera.rotation_euler=(V((0,0,4.58))-V(camera.location)).to_track_quat('-Z','Y').to_euler()
cam.type='ORTHO'
cam.ortho_scale=22.31
sc.camera=camera
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - High Contrast'
sc.view_settings.exposure=-.24
sc.render.engine='CYCLES'
sc.cycles.samples=2 if draft else int(os.getenv('SAMPLES','10'))
sc.cycles.use_denoising=True
sc.cycles.max_bounces=2
sc.cycles.diffuse_bounces=1
sc.cycles.glossy_bounces=2
sc.render.threads_mode='FIXED'
sc.render.threads=3
sc.render.resolution_x=1380
sc.render.resolution_y=824
sc.render.resolution_percentage=50 if draft else 100
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.render.filepath='//Proof.png' if draft else '//LastCensus.png'
sc.use_nodes=True
tree=sc.node_tree
tree.nodes.clear()
root=tree.nodes.new('CompositorNodeRLayers')
glow=tree.nodes.new('CompositorNodeGlare')
glow.glare_type='FOG_GLOW'
glow.quality='HIGH'
glow.inputs['Threshold'].default_value=1.8
glow.inputs['Strength'].default_value=.25
glow.inputs['Size'].default_value=.41
glow.location=(260,0)
output=tree.nodes.new('CompositorNodeComposite')
output.location=(610,0)
tree.links.new(root.outputs['Image'],glow.inputs['Image'])
tree.links.new(glow.outputs['Image'],output.inputs['Image'])
sc.render.use_persistent_data=False
print('Scene assembled. %d meshes, %d faces.'%(len(B.data.meshes),sum(len(x.polygons) for x in B.data.meshes)),flush=True)
if not draft:B.ops.wm.save_as_mainfile(filepath=str(Path.cwd()/'LastCensus.blend'),compress=True)
sc.render.filepath=str(Path.cwd()/('Proof.png' if draft else 'LastCensus.png'))
B.ops.render.render(write_still=True)


# The runtime consumes opaque, headerless BGRA in display order, from the top.
# Read the rendered sRGB PNG as raw channel values and resolve 2x2 groups.
def native():
    from array import array
    pic=B.data.images.load(sc.render.filepath,check_existing=False)
    pic.colorspace_settings.name='Non-Color'
    w,h=pic.size
    assert (w,h)==(1380,824)
    pix=array('f',[0.])*(w*h*4)
    pic.pixels.foreach_get(pix)
    B.data.images.remove(pic)
    rgb=bytearray()
    bgra=bytearray()
    for y in range(h-2,-1,-2):
        rgb.append(0)
        for x in range(0,w,2):
            k=4*(y*w+x)
            r,g,b=[(sum(round(255*pix[k+j+d]) for d in (0,4,w*4,w*4+4))+2)//4 for j in (0,1,2)]
            rgb.extend((r,g,b));bgra.extend((b,g,r,255))
    def chunk(k,b):
        return struct.pack('>I',len(b))+k+b+struct.pack('>I',zlib.crc32(k+b))
    info=struct.pack('>IIBBBBB',690,412,8,2,0,0,0)
    Path('ash.png').write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',info)+chunk(b'IDAT',zlib.compress(rgb,9))+chunk(b'IEND',b''))
    assert len(bgra)==1137120
    Path('ash.bgra').write_bytes(bgra)
if not draft:native()

