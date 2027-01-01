"""Bind the postal archive as one offline page. Python 3.9+, standard library only."""
import argparse
import base64
from pathlib import Path
import hashlib
import html
import json
import re
import struct

HERE=Path(__file__).resolve().parent
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game',type=Path,default=HERE.parents[1])
    parser.add_argument('--art',type=Path,default=HERE.parents[1]/'art/below/Art')
    parser.add_argument('--output',type=Path,default=HERE/'The-Empty-Address.html')
    args=parser.parse_args()
    def read(path):
        return path.read_text(encoding='utf-8-sig')
    def rows(name):
        return [r.split('|') for r in read(args.game/'catalog'/(name+'.txt')).splitlines() if r]
    def check(test,msg):
        if not test: raise ValueError(msg)
    def encode(b):return base64.b64encode(b).decode('ascii')
    def png(name):
        data=(args.art/(name+'.png')).read_bytes()
        check(data[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',data[16:24]) in ((600,400),(1200,800)), 'Expected a 3:2 plate at 600 or 1200 px')
        return 'data:image/png;base64,'+encode(data)
    tab=rows('undercurrent')
    check(len(tab)==12 and all(len(r)==10 and int(r[0])==i and all(r) for i,r in enumerate(tab)), 'Expected 12 complete letter pairs')
    courts=rows('basin')+rows('spine')+rows('tide')
    check(len(courts)==15 and all(int(r[0])==i for i,r in enumerate(courts)), 'Expected 15 courts')
    raw=read(args.game/'source/veinmap.txt')
    def key(name):return re.search(r'^data '+name+r'\s*=\s*"([^"]+)"',raw,re.M)[1]
    names=key('V_NAMES').split('|')
    nums=[ord(c)-48 for c in key('V_STOPS')]
    stops=[nums[i:i+3] for i in range(0,len(nums),3)]
    nums=[ord(c)-48 for c in key('V_LINKS')]
    links=[nums[i:i+2] for i in range(0,len(nums),2)]
    check(len(names)==len(stops)==12 and len(links)==18 and min(nums)>=0 and max(nums)<12, 'Wrong station register')
    data=dict(tab=tab,names=names,stops=stops,links=links,courts=[r[1] for r in courts],art=[png(n) for n in ['stair','boat','post','market']])
    licenses=[]
    for typ in ['Cinzel','Lato']:
        notice=read(args.game/'fonts'/(typ+'-OFL.txt'))
        licenses.append(html.escape(re.sub(r'[ \t]+(?=\n)', '', notice)))
    def text(path):return read(HERE/path).strip()
    page=text('shell.html').replace('@@CSS@@',text('style.css')).replace('@@JS@@',text('reader.js')).replace('@@DESIGN@@',text('engrave.js'))
    parts={'DATA':json.dumps(data,ensure_ascii=True,separators=(',',':')).replace('<',r'\u003c'),
           'LICENSE':'\n\n'.join(licenses)}
    for typ in ['Cinzel','Lato-Bold']:
        parts[typ]=encode((args.game/'fonts'/(typ+'.ttf')).read_bytes())
    for k,v in parts.items():
        token='@@'+k+'@@'
        check(page.count(token)==1, 'Check placeholder '+token)
        page=page.replace(token,v)
    check('@@' not in page, 'Extra placeholder')
    output=(page+'\n').encode('utf8')
    args.output.write_bytes(output)
    print(args.output.name,len(output),'bytes',hashlib.sha256(output).hexdigest())
if __name__=='__main__':main()
