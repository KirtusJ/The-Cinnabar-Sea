# blender -b art/earth.blend --factory-startup -P planet.py -- OUT SIZE SAMPLES name:lon:lat:dist:lens:roll:shiftx:shifty ...
import bpy,math,sys
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; out,size,smp=a[0],int(a[1]),int(a[2])
s=bpy.context.scene
for o in list(bpy.data.objects):
    if o.type in('CAMERA','LIGHT'): bpy.data.objects.remove(o)
s.render.engine='CYCLES'; s.cycles.samples=smp; s.cycles.use_denoising=True
p=bpy.context.preferences.addons['cycles'].preferences
for t in('OPTIX','CUDA','HIP','ONEAPI'):
    try:
        p.compute_device_type=t; p.get_devices()
        g=[d for d in p.devices if d.type==t]
        if g:
            for d in p.devices: d.use=d.type==t
            s.cycles.device='GPU'; print('DEVICE',t,g[0].name); break
    except Exception: pass
s.view_settings.view_transform='Standard'; s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
for m in bpy.data.materials:
    if m.node_tree:
        for n in m.node_tree.nodes:
            if n.type=='BSDF_PRINCIPLED': n.inputs['Roughness'].default_value=.9; n.inputs['Specular IOR Level'].default_value=.15
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.34,.52,.62,1); b.inputs[1].default_value=.55
def sun(col,e,ang):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=col; l.angle=ang; o=bpy.data.objects.new('s',l); s.collection.objects.link(o); return o
key=sun((1,.86,.66),4.2,.03); rim=sun((1,.33,.16),3.0,.05)
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co; c.clip_end=900
for spec in a[3:]:
    f=spec.split(':'); n=f[0]; lon,lat,dist,lens,roll,sx,sy=map(float,f[1:8]); W,H=(map(int,f[8].split('x')) if len(f)>8 else (size,size))
    lo,la=math.radians(lon),math.radians(lat)
    d=Vector((math.sin(lo)*math.cos(la),-math.cos(lo)*math.cos(la),math.sin(la)))
    co.location=d*dist; q=(-d).to_track_quat('-Z','Y'); co.rotation_euler=q.to_euler()
    if roll: co.rotation_euler.rotate_axis('Z',math.radians(roll))
    c.lens=lens; c.shift_x=sx; c.shift_y=sy
    R=co.rotation_euler.to_matrix()
    for o,v in((key,Vector((-.62,.55,.56))),(rim,Vector((.75,.28,-.45)))): o.rotation_euler=(-(R@v)).to_track_quat('-Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=W,H
    s.render.filepath=f'{out}/{n}.png'; bpy.ops.render.render(write_still=True)
