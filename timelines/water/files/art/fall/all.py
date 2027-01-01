"""every plate and both emblems in one go, and the scenes kept together in fall.blend"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import fall0,fall1,fall2,fall3,fall4,fall5,fallmap
first=bpy.data.scenes[0]
for m in(fall0,fall1,fall2,fall3,fall4,fall5,fallmap): m.go()
bpy.data.scenes.remove(first); bpy.context.window.scene=bpy.data.scenes['fall1']
for i in list(bpy.data.images): bpy.data.images.remove(i)
for b in(bpy.data.meshes,bpy.data.materials): [b.remove(x) for x in list(b) if not x.users]
p=os.path.join(HERE,'fall.blend'); bpy.ops.wm.save_as_mainfile(filepath=p,compress=True,relative_remap=True,check_existing=False); print('SAVED',os.path.getsize(p))
