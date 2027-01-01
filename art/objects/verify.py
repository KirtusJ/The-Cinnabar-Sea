"""Reopen both packed catalogs and compare with the fifteen standalone assets."""
from pathlib import Path
from PIL import Image
files=sorted(Path('icons').glob('*.png'))
assert len(files)==15
assert len(list(Path('source').glob('*.svg')))==15
for name,size in (('relics',256),('mini',128)):
 data=Path(f'catalog/{name}.bgra').read_bytes()
 assert len(data)==size*size*4*15
 packed=Image.frombytes('RGBA',(size,size*15),data,'raw','BGRA',0,1)
 sheet=Image.new('RGB',(size*5,size*3))
 assert packed.getchannel('A').getextrema()==(255,255)
 for slot,path in enumerate(files):
  assert path.stem.startswith(f'{slot:02}-')
  png=Image.open(path)
  assert png.mode=='RGB' and png.size==(256,256)
  icon=packed.crop((0,size*slot,size,size*(slot+1)))
  assert icon.tobytes()==png.convert('RGBA').resize((size,size),Image.Resampling.LANCZOS).tobytes()
  sheet.paste(icon,((slot%5)*size,(slot//5)*size))
 print(name,len(data),'bytes | matched all 15 opaque icons')
 if size==128:sheet.save('preview.jpg',quality=97,subsampling=0)
