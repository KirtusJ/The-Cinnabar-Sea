"""Read-only checks on the Blender model, render, native plate and companion PNG.
Run with Python 3.11, bpy 4.5, numpy and Pillow in the art package directory.
"""
from pathlib import Path
from hashlib import sha256
from PIL import Image
import numpy as np
import bpy, json

def check():
    bpy.ops.wm.open_mainfile(filepath=str(Path('LastCensus.blend').resolve()))
    s=bpy.context.scene
    assert s.name=='The Last Census'
    assert (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage)==(1380,824,100)
    assert s.camera.name=='Ferry' and s.camera.data.type=='ORTHO'
    assert s.render.engine=='CYCLES'
    assert len(bpy.data.meshes)==19 and len(bpy.data.cameras)==1
    assert not bpy.data.libraries and not [i for i in bpy.data.images if i.filepath]
    nfaces=0
    for m in bpy.data.meshes:
        assert len(m.polygons)>0 and m.materials
        xyz=np.empty(len(m.vertices)*3,dtype=np.float32)
        m.vertices.foreach_get('co',xyz)
        assert np.isfinite(xyz).all()
        nfaces+=len(m.polygons)
    assert nfaces==340890
    with Image.open('LastCensus.png') as im:
        assert im.mode=='RGB' and im.size==(1380,824)
        n=np.asarray(im,dtype=np.uint16)
        channels=(n.reshape(412,2,690,2,3).sum(axis=(1,3))+2)//4
    with Image.open('ash.png') as im:
        assert im.mode=='RGB' and im.size==(690,412)
        rgb=np.asarray(im)
    assert np.array_equal(channels,rgb)
    data=Path('ash.bgra').read_bytes()
    assert len(data)==1137120
    pixels=np.frombuffer(data,dtype=np.uint8).reshape(412,690,4)
    assert np.all(pixels[:,:,3]==255)
    assert np.array_equal(pixels[:,:,2::-1],rgb)
    report=dict(name=s.name,blender=bpy.app.version_string,engine=s.render.engine,samples=s.cycles.samples,meshes=len(bpy.data.meshes),lights=len(bpy.data.lights),materials=len(bpy.data.materials),polygons=nfaces,verifiedPixels=int(pixels.shape[0]*pixels.shape[1]),format='690x412 top-down opaque BGRA',sha256={p:sha256(Path(p).read_bytes()).hexdigest() for p in ['ash.bgra','ash.png','LastCensus.png','LastCensus.blend','last_census.py']})
    return report
if __name__=='__main__':print(json.dumps(check(),indent=2))
