"""Run with Blender's Python or the matching bpy module."""
from pathlib import Path
import bpy
scene=Path(__file__).resolve().parent/'NightKitchen.blend'
bpy.ops.wm.open_mainfile(filepath=str(scene),load_ui=False)
sc=bpy.context.scene
from collections import Counter
assert not bpy.data.libraries and not bpy.data.texts
assert not [i for i in bpy.data.images if i.source=='FILE' and i.filepath]
assert sc.render.resolution_x==1200 and sc.render.resolution_y==800
assert sc.frame_start==1 and sc.frame_end==4
assert sc.render.threads==3 and sc.render.threads_mode=='FIXED'
assert sc.cycles.samples==9
assert sorted(m.frame for m in sc.timeline_markers)==[1,2,3,4]
for n in range(1,5):
    sc.frame_set(n)
    mark=next(m for m in sc.timeline_markers if m.frame==n)
    assert sc.camera==mark.camera
    print(n,sc.camera.name,round(sc.camera.data.lens,1),flush=True)
print(Counter(o.type for o in sc.objects),len(bpy.data.collections),'collections',len(bpy.data.materials),'materials')
print('Polygons',sum(len(m.polygons) for m in bpy.data.meshes))
print('PASS self-contained scene with four keyed cameras')
