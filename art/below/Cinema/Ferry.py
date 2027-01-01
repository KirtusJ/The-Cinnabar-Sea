"""Under Red Stair / The last ferry.
Render from the stills model with Blender 4.5.18. The source blend stays intact.
Run in the directory containing UnderRedStair.blend. See Ferry.md for encoding.
"""
from math import pi, cos, sin
from pathlib import Path
import bpy
from mathutils import Vector as V, Euler
import os
import numpy as np

root=Path.cwd()
model=root/'UnderRedStair.blend'
if not model.exists():model=root.parent/'Art/UnderRedStair.blend'
bpy.ops.wm.open_mainfile(filepath=str(model),load_ui=True)
s=bpy.context.scene
s.timeline_markers.clear()
camera=bpy.data.objects['The last ferry']
s.camera=camera
frames=int(os.environ.get('TOTAL','96'))
s.frame_start=1
s.frame_end=frames
s.render.resolution_x=int(os.environ.get('WIDTH','704'))
s.render.resolution_y=s.render.resolution_x*9//16
s.render.fps=16
s.render.threads_mode='FIXED'
s.render.threads=3
s.render.use_persistent_data=True
s.render.use_stamp_filename=False
s.render.use_stamp_date=False
s.cycles.samples=int(os.environ.get('SAMPLES','2'))
s.cycles.use_adaptive_sampling=False
s.cycles.use_denoising=True
s.cycles.max_bounces=2
s.cycles.diffuse_bounces=1
s.cycles.glossy_bounces=1
s.cycles.use_animated_seed=False
s.view_settings.exposure=-.11
camera.data.dof.use_dof=True
camera.data.dof.aperture_fstop=2.04
# The bridge is lifted to the height of the flood gates for the passage.
def xyz(obj):
    p=np.zeros(len(obj.data.vertices)*3,dtype=np.float32)
    obj.data.vertices.foreach_get('co',p)
    return p.reshape(-1,3)
recording=None
def write(obj,p):
    if recording is not None:
        recording[obj.name]=p
        return
    obj.data.vertices.foreach_set('co',p.ravel())
    obj.data.update()
def lift(obj,walking=False):
    p=xyz(obj)
    if walking:
        p[(p[:,1]>1.6)&(p[:,1]<2.9),2]+=1.403
    else:p[:,2]+=np.clip((p[:,2]-.03)/1.033,0,1)*1.444*np.minimum(1,np.maximum(0,(3.859-np.abs(p[:,0]+.25))/2.659))
    write(obj,p)
def center(obj,p):
    q=xyz(obj)
    q-=np.asarray(p,dtype=np.float32)
    write(obj,q)
    obj.location=V(p)
O=bpy.data.objects
O['Shaft haze'].hide_render=True
O['Black freight'].hide_render=True
O['The next crossing'].hide_render=True
O['The red hump'].name='Red bridge at high water'
lift(O['Red bridge at high water'])
lift(O['Letter carriers'],True)
for i in (2,3,4,5):
    O['Lantern spill.%03d'%i].location.z+=.73
boat=O['Imperial post skiff']
bow=O['Bow light']
water=O['Blue holding water']
moths=O['Night moths']
water0=xyz(water)
water0[:61*185*4,2]=0 # Weld the shared tile edge heights before the wave pass.
moths0=xyz(moths)
bow_local=bow.location-V((.236,-4.08,0))
center(boat,(.236,-4.08,0))
boat.scale=(.914,.914,.914)
boat0=xyz(boat)
# Isolate the long cane and rotate it around the boatman's wrist.
mat=boat.data.materials
poles=[]
for p in boat.data.polygons:
    if mat[p.material_index].name not in ('hat','cedar'):continue
    v=boat0[list(p.vertices)]
    if np.ptp(v[:,2])>1.53:
        poles.extend(p.vertices)
poleinds=np.unique(poles)
assert len(poleinds)>1
# Include both caps and the submerged tip of the same cane.
j0=min(poleinds)
poleinds=np.arange(j0,j0+36)
q=boat0[poleinds]
wrist=q[np.argmax(q[:,2])]*.67+q[np.argmin(q[:,2])]*.33
# The bow lamp casts a wobbling reflection. The tile walls stay fixed.
def stage(frame):
    t=(frame-1)/(frames-1)
    beat=pi*2*t
    leg=t*t*(3-2*t)
    x=-.39+.677*leg
    y=2.879-7.237*t
    z=.017+sin(beat*2-.43)*.022
    boat.location=(x,y,z)
    boat.rotation_euler=Euler((.012*sin(beat*2),.027*sin(beat*1.5),.155-.092*leg+.028*cos(beat*1.6)))
    bow.location=boat.location+boat.rotation_euler.to_matrix()@(bow_local*.914)
    bow.data.energy=104+2.7*sin(beat*3.54)+1.15*sin(beat*11)
    new=boat0.copy()
    rot=np.array(Euler((.203*sin(beat*1.724),.035*cos(beat*1.724),.106*sin(beat*1.724))).to_matrix(),dtype=np.float32)
    new[poleinds]=wrist+(q-wrist)@rot.T
    write(boat,new)
    p=water0.copy()
    u=water0[:,0]
    v=water0[:,1]
    d=np.sqrt((u-x)**2+(v-y+1.9)**2)
    p[:,2]+=.021*np.sin(4.7*v-beat*3.1+np.sin(2*u))+.009*np.sin(8.1*u+3.2*v-beat*1.72)+.036*np.exp(-.82*d)*np.sin(d*14-beat*4.13)
    write(water,p)
    p=moths0.copy()
    p[:,0]+=.076*np.sin(beat*1.4+np.floor(p[:,2]))
    p[:,2]+=.039*np.sin(beat*2.27+np.floor(p[:,0]))
    write(moths,p)
    camera.location=(.966+1.09*sin(3.62*t),y-6.01-.777*cos(beat*.84),1.158+.985*leg+.28*sin(pi*t))
    focus=V((x-.087,y-.998,1.182+.277*leg))
    camera.rotation_euler=(focus-camera.location).to_track_quat('-Z','Y').to_euler()
    camera.data.lens=28.51+3.77*leg
    camera.data.dof.focus_distance=(V((x,y-1.324,z+1.30))-camera.location).length
def bake():
    # This path skips rendering and builds an editable self-contained timeline.
    # Absolute shape keys preserve the geometry at every one of the 96 frames.
    global recording
    elements=(boat,water,moths)
    for obj in elements:
        obj.shape_key_add(name='Basis',from_mix=False)
        obj.data.shape_keys.use_relative=False
    recording={}
    targets=((camera,'location'),(camera,'rotation_euler'),(camera.data,'lens'),
             (camera.data.dof,'focus_distance'),(boat,'location'),(boat,'rotation_euler'),
             (bow,'location'),(bow.data,'energy'))
    for frame in range(1,frames+1):
        stage(frame)
        for obj in elements:
            key=obj.shape_key_add(name='Passage %03d'%frame,from_mix=False)
            key.data.foreach_set('co',recording[obj.name].ravel())
            key.interpolation='KEY_LINEAR'
            db=obj.data.shape_keys
            db.eval_time=key.frame
            db.keyframe_insert(data_path='eval_time',frame=frame)
        for obj,prop in targets:obj.keyframe_insert(data_path=prop,frame=frame)
    for title,t in (('Under the lock',1),('The post',int(frames*.5)),('Open water',frames)):
        s.timeline_markers.new(title,frame=t)
    # Check actual evaluated geometry against the procedural motion at three stops.
    for frame in (1,frames//2,frames):
        stage(frame)
        s.frame_set(frame)
        bpy.context.view_layer.update()
        dep=bpy.context.evaluated_depsgraph_get()
        for obj in elements:
            rendered=xyz(obj.evaluated_get(dep))
            err=np.abs(rendered-recording[obj.name]).max()
            if err>.0001:raise RuntimeError((frame,obj.name,float(err)))
    s.frame_set(1)
    s.render.filepath='//Frames/'
    for screen in bpy.data.screens:
        for area in screen.areas:
            for space in area.spaces:
                if space.type=='FILE_BROWSER' and space.params is not None:
                    space.params.directory=b'//'+b'_'*512
                    space.params.directory=b'//'
            if area.type=='VIEW_3D':
                area.spaces.active.region_3d.view_perspective='CAMERA'
                area.spaces.active.region_3d.view_camera_zoom=12
                area.spaces.active.overlay.show_overlays=False
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'TheLastFerry.blend'),compress=True)
    print('Verified three geometry poses, saved',frames,'frames')


if os.environ.get('BAKE')=='1':
    bake()
else:
    directory=root/os.environ.get('FRAMEDIR','Frames')
    directory.mkdir(exist_ok=True)
    selected=os.environ.get('PICKS','')
    indices=map(int,selected.split(',')) if selected else range(int(os.environ.get('START','1')),frames+1)
    for frame in indices:
        output=directory/f'{frame:04}.png'
        s.frame_set(frame)
        stage(frame)
        s.render.filepath=str(output)
        bpy.ops.render.render(write_still=True)
