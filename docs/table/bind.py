"""Bind the Common Table into one self-contained offline document."""
from pathlib import Path
from html import escape
from argparse import ArgumentParser
import base64
import json
import re
import struct
import hashlib
ROOT = Path(__file__).resolve().parent
def b64(data):
    return base64.b64encode(data).decode("ascii")
def read(f):
    return Path(f).read_text(encoding="utf-8-sig")
def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, default=next((p for p in [ROOT.parents[1], ROOT.parent/"game"] if (p/"source/hearth.txt").is_file()),ROOT.parent/"game"))
    parser.add_argument("--art", type=Path, required=True, help="Folder with cook, dragon, coat and yard PNGs")
    parser.add_argument("--output", type=Path, default=ROOT/"The-Common-Table.html")
    opts = parser.parse_args()
    def rows(name):
        return [row.split("|") for row in read(opts.game/"catalog"/(name+".txt")).splitlines() if row]
    def table(name, size, width):
        result = rows(name)
        if len(result)!=size or any(int(row[0])!=i or len(row)!=width or not all(row) for i,row in enumerate(result)):
            raise ValueError("Bad table "+name)
        return result
    people=table("people",12,20)
    gifts=table("keepsakes",12,3)
    voices=table("voices",57,4)
    courts=rows("basin")+rows("spine")+rows("tide")
    if len(courts)!=15 or any(int(row[0])!=i for i,row in enumerate(courts)):raise ValueError("Court order")
    for p,v in enumerate(voices):
        owner=(p+3)//4
        if v[1]!=courts[owner][29+p-max(0,owner*4-3)]:raise ValueError("District "+v[1])
    vein=read(opts.game/"source/veinmap.txt")
    def data(name,code=vein):
        return re.search(r'^data '+name+r' = "([^"]+)"',code,re.M)[1]
    names=data("V_NAMES").split("|")
    sites=[ord(c)-48 for c in data("V_STOPS")[::3]]
    depots=[ord(c)-65 for c in data("V_DEPOT",read(opts.game/"source/veinroads.txt"))]
    if len(names)!=12 or len(sites)!=12 or len(depots)!=57 or any(names[z]!=voices[p][1] or depots[p]!=z for z,p in enumerate(sites)):raise ValueError("Street addresses")
    for story in people:
        if int(story[1]) not in range(4) or any(int(x) not in range(8) for x in story[17:]):raise ValueError('Unrecognized cost or plate')
    art=[]
    for name in ['cook','dragon','coat','yard']:
        image=(opts.art/(name+'.png')).read_bytes()
        if not image.startswith(b'\x89PNG\r\n\x1a\n') or struct.unpack('>II', image[16:24]) not in ((600,400),(1200,800)):raise ValueError('Expected 3:2 plate for '+name)
        art.append('data:image/png;base64,'+b64(image))
    payload = dict(people=people,gifts=gifts,voices=voices,courts=[r[1] for r in courts],names=names,sites=sites,depots=depots,art=art)
    document=read(ROOT/"leaves.html")
    inserts={"CSS":read(ROOT/"cloth.css"),"DRAW":read(ROOT/"woodcuts.js"),"RECORD":read(ROOT/"record.js"),"DESK":read(ROOT/"oral.js")+"\n"+read(ROOT/"desk.js"),"DATA":json.dumps(payload,separators=(',',':'),ensure_ascii=True).replace('<',r'\u003c')}
    for face in ["Cinzel","Lato-Bold"]:
        inserts[face]=b64((opts.game/"fonts"/(face+".ttf")).read_bytes())
    inserts["OFL"]=escape('\n\n'.join('\n'.join(row.rstrip() for row in read(opts.game/'fonts'/(font+'-OFL.txt')).splitlines()) for font in ('Cinzel','Lato')))
    for key,val in inserts.items():
        token="@@"+key+"@@"
        if document.count(token)!=1:raise ValueError("Template marker "+key)
        document=document.replace(token,val)
    if "@@" in document:raise ValueError('Unreplaced marker')
    out=document.strip().encode("utf-8")+b"\n"
    opts.output.write_bytes(out)
    print(opts.output.name,len(out),"bytes",hashlib.sha256(out).hexdigest())
if __name__=="__main__":main()
