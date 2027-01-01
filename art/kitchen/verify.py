"""Verify the four render pairs and their native BGRA rows. Python 3, standard library."""
from pathlib import Path
from struct import unpack
from hashlib import sha256
import zlib, sys
folder = Path(__file__).resolve().parent
pairs=[('LastDumpling','cook'),('TheLittleDragon','dragon'),('WinterCoat','coat'),('CourtOfAprons','yard')]
def require(ok, reason):
    if not ok: raise ValueError(reason)
def png(stem,w,h):
    """Decode a non-interlaced 24-bit RGB PNG from a Blender render or native export."""
    blob=(folder/(stem+'.png')).read_bytes()
    require(blob[:8]==b'\x89PNG\r\n\x1a\n',stem)
    i=8
    packets=[]
    header=end=False
    while i+12<=len(blob):
        n,tag=unpack('>I4s',blob[i:i+8])
        data=blob[i+8:i+8+n]
        crc,=unpack('>I',blob[i+8+n:i+12+n])
        require(zlib.crc32(tag+data)==crc,stem+' chunk checksum')
        if tag==b'IHDR':
            require(unpack('>IIBBBBB',data)==(w,h,8,2,0,0,0),stem+' format')
            header=True
        elif tag==b'IDAT':packets.append(data)
        elif tag==b'IEND':end=True
        elif tag in (b'tEXt',b'iTXt'):
            require(b':\\' not in data and b':/' not in data and b'/Users/' not in data,stem+' absolute paths')
        i+=12+n
    require(i==len(blob) and end and header,stem+' framing')
    data=zlib.decompress(b''.join(packets))
    pitch=3*w
    require(len(data)==h*(pitch+1),stem+' raster size')
    prev=bytearray(pitch)
    lines=[]
    for j in range(h):
        p=j*(pitch+1)
        mode=data[p]
        cur=bytearray(data[p+1:p+1+pitch])
        require(mode<=4,stem+' unknown filter')
        if mode:
            for t in range(pitch):
                a=cur[t-3] if t>=3 else 0
                b=prev[t]
                if mode==1:k=a
                elif mode==2:k=b
                elif mode==3:k=(a+b)//2
                else:
                    c=prev[t-3] if t>=3 else 0
                    pa,pb,pc=abs(b-c),abs(a-c),abs(a+b-2*c)
                    k=a if pa<=pb and pa<=pc else (b if pb<=pc else c)
                cur[t]=(cur[t]+k)&255
        lines.append(cur)
        prev=cur
    return lines
def verify(name,stem):
    full=png(name,1200,800)
    image=png(stem,600,400)
    record=folder/(stem+'.bgra')
    if not record.exists():
        candidates=(base/'catalog'/(stem+'.bgra') for base in folder.parents[:3])
        record=next((p for p in candidates if p.exists()),record)
    payload=record.read_bytes()
    require(len(payload)==960000,stem+' record size')
    rgb=b''.join(image)
    for c in range(3):
        require(rgb[c::3]==payload[2-c::4],stem+' channel order')
    require(payload[3::4]==b'\xff'*240000,stem+' alpha')
    difference=0
    for y,row in enumerate(image):
        a,b=full[2*y:2*y+2]
        for x,value in enumerate(row):
            i=x+x//3*3
            d=abs(4*value-a[i]-a[i+3]-b[i]-b[i+3])
            if d>difference:difference=d
    require(difference<8,stem+' failed reduction check')
    print(stem,sha256(payload).hexdigest(),'maximum difference',difference/4,flush=True)
    return sha256(payload).hexdigest()
if __name__=='__main__':
    requested=set(sys.argv[1:]) or {b for a,b in pairs}
    require(requested<={b for a,b in pairs},'Choose cook, dragon, coat or yard')
    seen={verify(a,b) for a,b in pairs if b in requested}
    require(len(seen)==len(requested),'A duplicated frame was found')
