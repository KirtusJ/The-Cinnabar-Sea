"""Independent format check. Run with Python 3 and Pillow from the plate directory."""
from pathlib import Path
from PIL import Image, ImageStat
import hashlib, sys
images = [('UnderRedStair','stair'),('FerryLight','boat'),('TheReceipt','post'),('Mothmilk','market')]
sig=set()
for name,stem in images:
    if len(sys.argv)>1 and stem not in sys.argv[1:]:continue
    source=Path(name+'.png')
    if not source.exists() and name=='UnderRedStair':
        source=Path('../../../docs/plates/BelowStation.png')
    full=Image.open(source)
    plate=Image.open(Path(stem+'.png'))
    assert full.mode=='RGB' and full.size==(1200,800)
    assert plate.mode=='RGB' and plate.size==(600,400)
    raw=Path(stem+'.bgra')
    if not raw.exists():raw=Path('../../../catalog')/raw
    buf=raw.read_bytes()
    assert len(buf)==960000
    assert buf==plate.convert('RGBA').tobytes('raw','BGRA')
    digest=hashlib.sha256(buf).hexdigest()
    assert digest not in sig
    sig.add(digest)
    # Independent scanline and value check at four corners and every ninth sample.
    for y in [*range(0,400,9),399]:
        for x in [*range(0,600,9),599]:
            src=[full.getpixel((x*2+i,y*2+j)) for i in (0,1) for j in (0,1)]
            reconstruction=[sum(c)/4 for c in zip(*src)]
            actual=plate.getpixel((x,y))
            assert max(abs(a-b) for a,b in zip(reconstruction,actual))<2,(name,x,y,actual,reconstruction)
    print(stem,digest)
