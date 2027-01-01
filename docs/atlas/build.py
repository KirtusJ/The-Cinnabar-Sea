"""Pack the offline field atlas into one HTML file. See README.md to reproduce it.
Only embed a synthetic or automated campaign intended for distribution.
"""
import argparse
import base64
import hashlib
import html
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
GAME = HERE.parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('sample', type=Path, nargs='?', default=GAME.parent/'trials/iro-end.sav')
parser.add_argument('--game', type=Path, default=GAME)
parser.add_argument('--art', type=Path, default=GAME/'art/ninth/ninth.png')
parser.add_argument('--wake2',type=Path,default=GAME/'art/ninth/ninth2.png',help='Optional second plate, 690 × 412 px PNG')
parser.add_argument('--wake3',type=Path,default=GAME/'art/ninth/ninth3.png',help='Optional third plate, 690 × 412 px PNG')
parser.add_argument('--opening',type=Path,help='Optional automated active campaign before sending a crew')
parser.add_argument('--output', type=Path, default=HERE/'The-Ninth-Mouth.html')
parser.add_argument('--humboldt',type=Path,help='Optional Humboldt executable. Play all continuations from the A Crown for Two opening.')
parser.add_argument('--book',type=Path,help='Optional native book for --humboldt. Built from game/catalog by default.')
args=parser.parse_args()

def b64(path): return base64.b64encode(path.read_bytes()).decode('ascii')
def txt(path): return path.read_text('utf-8').strip()
def rows(name):
    return [s.split('|') for s in txt(args.game/'catalog'/(name+'.txt')).splitlines() if s.strip()]

houses=rows('basin')+rows('spine')+rows('tide')
story=rows('ninth')
assert [int(a[0]) for a in houses]==list(range(15))
assert [int(a[0]) for a in story]==list(range(46))
assert [a[1] for a in houses]==[a[1] for a in story[31:]]
source=txt(args.game/'source/land.txt')
locations=source.split('data LOCS =')[1].split('fn house')[0]
pairs=re.findall(r'(-?\d+) (-?\d+)',locations)
points=[(int(x),-int(y)) for x,y in pairs]
districts=[p for a in houses for p in a[29:30 if a[0]=='0' else 33]]
assert len(points)==len(districts)==57
# Court polygons are a schematic. A district is clipped to the bisector
# with every other district on its island. The 57 sites use game positions.
def island(k):
    house=(k+3)//4
    return house if house in [7,13,14] else 0
def cell(k):
    region=[(-1460,-820),(1460,-820),(1460,830),(-1460,830)]
    x,y=points[k]
    for j,(a,b) in enumerate(points):
        if k==j or island(j)!=island(k):continue
        d=(a*a+b*b-x*x-y*y)/2
        def side(q):return (a-x)*q[0]+(b-y)*q[1]-d
        poly=[]
        for m,r in enumerate(region):
            l=region[m-1]
            h=side(l)
            t=side(r)
            if (h>0)!=(t>0):
                u=h/(h-t)
                poly.append((l[0]+(r[0]-l[0])*u,l[1]+(r[1]-l[1])*u))
            if t<=0:poly.append(r)
        region=poly
    return 'M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in region)+'Z'
# Values derived from the atlas and authored encounter records.
data={
    'courts':[a[1] for a in houses],
    'districts':districts, 'sites':points,
    'cells':[[island(i),cell(i)]for i in range(57)],
    'texts':[a[1:3] for a in story],
    'plates':{str(i):b64(p)for i,p in enumerate([args.wake2,args.wake3],1) if p},
    'sample':b64(args.sample),
    'opening':b64(args.opening) if args.opening else '',
    'digest':hashlib.sha256(args.sample.read_bytes()).hexdigest()
}
save=args.sample.read_bytes()
assert len(save)==57344 and save[:8]==b'SEA684.G'
fold=721
for v in save[16:]:fold=(fold*31+v)&0xffffffff
assert fold==int.from_bytes(save[8:12],'little')
assert any(save[32768+15100:32768+15748]),'Use a played Ninth Mouth sample'
if args.opening:
    example=args.opening.read_bytes()
    b=example[47768:48668]
    assert len(example)==57344 and example[:8]==b'SEA684.G'
    folded=721
    for v in example[16:]:folded=(folded*31+v)&0xffffffff
    assert folded==int.from_bytes(example[8:12],'little')
    assert b[0] and not b[1] and not b[6] and example[17]<15, 'Use a current, unpledged bell'
def play_branches(folder):
    def run(*parts):
        subprocess.run([args.humboldt,*parts],check=True,timeout=120,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    def hilo(program,out,*params):
        run('run',program,*params,'--output',out,'--memory','1000000000','--steps','50000000000')
    src=folder/'source'
    src.mkdir()
    for f in (args.game/'source').glob('*.txt'):shutil.copy(f,src)
    shutil.copy(HERE/'branches.txt',src)
    catalog=args.game/'catalog'
    book=args.book or folder/'book'
    if not args.book:
        hilo(src/'library.txt',book,*(catalog/(ledger+'.txt') for ledger in ('basin','spine','tide','accounts')),'--read',catalog)
    hilo(src/'weave.txt',folder/'release.txt','=branches','--read',src)
    run('make',folder/'release.txt','--output',folder/'trial.hb')
    hilo(folder/'trial.hb',folder/'continuations',book,args.opening,'--allow','functions')
    block=(folder/'continuations').read_bytes()
    cases=[(0,13)]+[(k,i) for i in range(15) if example[2064+128*i+7] for k in range(1,4)]
    assert len(block)==57344*len(cases)
    for index,(k,i) in enumerate(cases):
        branch=block[index*57344:(index+1)*57344]
        b=branch[47768:48668]
        receipt=b[292:316]
        assert branch[:8]==b'SEA684.G' and branch[16]==24 and receipt[0]==24
        assert receipt[3]==k and receipt[15]==(0 if i==13 else i+1)
        assert b[760]==(k or 4) and b[764]==branch[3984]
        # Store consecutive runs of bytes which differ from the common starting ledger.
        # Verify that each decoded continuation is byte-identical to native output.
        diffs=[j for j,n in enumerate(branch) if example[j]!=n]
        runs=[]
        for pos in diffs:
            if not runs or pos>runs[-1][1]+7:runs.append([pos,pos+1])
            else:runs[-1][1]=pos+1
        packed=[[j,base64.b64encode(branch[j:q]).decode('ascii')] for j,q in runs]
        restored=bytearray(example)
        for j,raw in packed:
            payload=base64.b64decode(raw)
            restored[j:j+len(payload)]=payload
        assert restored==branch
        data['continuations'][str(k*16+i)]=packed
    print('Native played continuations',len(cases))

data['continuations']={}
if args.humboldt:
    assert args.opening,'Select A Crown for Two with --opening'
    with tempfile.TemporaryDirectory() as path:
        play_branches(Path(path))
fonts=args.game/'fonts'
for p in (args.art,args.wake2,args.wake3):
    if p:
        b=p.read_bytes()[:24]
        assert b[:8]==b'\x89PNG\r\n\x1a\n' and (int.from_bytes(b[16:20],'big'),int.from_bytes(b[20:24],'big'))==(690,412), 'Expected a 690 by 412 pixel PNG'
parts={
    'BOSS_DATA':json.dumps(data,ensure_ascii=True,separators=(',',':')).replace('<',r'\u003c'),
    'CINZEL':b64(fonts/'Cinzel.ttf'),
    'OFLCINZEL':html.escape(re.sub(r'[ \t]+\n', '\n', txt(fonts/'Cinzel-OFL.txt'))),
    'ART':b64(args.art)
}
page=txt(HERE/'template.html')
for key,val in parts.items():
    assert page.count('@@'+key+'@@')==1,key
    page=page.replace('@@'+key+'@@',val)
assert '@@' not in page
args.output.write_bytes((page+'\n').encode('utf8'))
print('Offline field atlas written to',args.output)
print('Byte size',args.output.stat().st_size,'| Sample digest', data['digest'])
