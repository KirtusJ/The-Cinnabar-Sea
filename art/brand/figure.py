# blender -b art/cities.blend --factory-startup -P art/brand/figure.py -- OUT SIZE SAMPLES YAW PITCH OBJECT[=RRGGBB]...  The color goes on the slot that the game dyes for each house.
import bpy,math,sys
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; out,size,smp,yaw,pitch=a[0],int(a[1]),int(a[2]),math.radians(float(a[3])),math.radians(float(a[4]))
s=bpy.context.scene
for o in list(bpy.data.objects):
    if o.type in('CAMERA','LIGHT'): bpy.data.objects.remove(o)
s.render.engine='CYCLES'; s.cycles.samples=smp; s.cycles.use_denoising=True
s.view_settings.view_transform='Standard'; s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
for m in bpy.data.materials:
    if m.node_tree:
        for n in m.node_tree.nodes:
            if n.type=='BSDF_PRINCIPLED': n.inputs['Roughness'].default_value=.75; n.inputs['Specular IOR Level'].default_value=.2
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.42,.55,.62,1); b.inputs[1].default_value=.6
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co; c.lens=100
d=Vector((math.sin(yaw)*math.cos(pitch),-math.cos(yaw)*math.cos(pitch),math.sin(pitch)))
co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); R=co.rotation_euler.to_matrix()
for col,e,v in(((1,.87,.68),4,(-.6,.55,.6)),((1,.36,.18),3,(.8,.3,-.4))):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=col; l.angle=.04; o=bpy.data.objects.new('s',l); s.collection.objects.link(o); o.rotation_euler=(-(R@Vector(v))).to_track_quat('-Z','Y').to_euler()
m=[o for o in bpy.data.objects if o.type=='MESH']
def lin(h): return tuple((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v in(int(h[i:i+2],16)/255 for i in(0,2,4)))+(1,)
for n in(a[5:] or [o.name for o in m]):
    n,_,dye=n.partition('=')
    if dye:
        for q in('M000','M030'):
            if q in bpy.data.materials:
                for k in bpy.data.materials[q].node_tree.nodes:
                    if k.type=='BSDF_PRINCIPLED': k.inputs['Base Color'].default_value=lin(dye)
    for o in m: o.hide_render=o.name!=n
    o=bpy.data.objects[n]; q=[o.matrix_world@Vector(v) for v in o.bound_box]; mid=sum(q,Vector())/8; r=max((v-mid).length for v in q)
    co.location=mid+d*r*6.1; s.render.resolution_x=s.render.resolution_y=size; s.render.filepath=f'{out}/{n}.png'; bpy.ops.render.render(write_still=True)
