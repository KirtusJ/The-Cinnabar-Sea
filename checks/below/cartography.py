"""Run from the game checkout. Verify the night post against the ordinary world."""
import itertools, collections, math, re
from pathlib import Path
import sys
if not __debug__:
    sys.exit('Run without -O to exercise map checks.')
s = Path('source/veinmap.txt').read_text()
data = dict(re.findall(r'^data (\w+) = "([^"]+)"', s, flags=re.M))
assert '\\' not in data['V_STOPS']+data['V_LINKS']
def decode(key):
    return [ord(x)-48 for x in data[key]]
raw=decode('V_STOPS')
edges=decode('V_LINKS')
xy=[(x*10,y*10) for x,y in zip(raw[1::3],raw[2::3])]
names=data['V_NAMES'].split('|')
stops=raw[::3]
links=list(zip(edges[::2],edges[1::2]))
modes=[0]*7+[1]*6+[2]*5
assert len(raw)==36 and len(edges)==36 and len(set(stops))==12
assert len({tuple(sorted(e)) for e in links})==18
assert all(0<=a<12 and 0<=b<12 and a!=b for a,b in links)
assert all(0<=x<=620 and 0<=y<=420 for x,y in xy)
def side(i,j,k):
    x,y=xy[i]; u,v=xy[j]; p,q=xy[k]
    return (u-x)*(q-y)-(v-y)*(p-x)
for (a,b),(c,d) in itertools.combinations(links,2):
    if len({a,b,c,d})<4: continue
    assert side(a,b,c)*side(a,b,d)>0 or side(c,d,a)*side(c,d,b)>0
gap=min(math.dist(a,b) for a,b in itertools.combinations(xy,2))
assert gap>=100
def bfs(start,pairs):
    steps={start: [start]}
    stack=collections.deque([start])
    while stack:
        i=stack.popleft()
        for a,b in pairs:
            if b==i: a,b=b,a
            if a!=i or b in steps: continue
            steps[b]=steps[i]+[b]
            stack.append(b)
    return steps
def paths(allowed):
    return [bfs(i,allowed) for i in range(12)]
for block in range(18):
    assert len(bfs(0,links[:block]+links[block+1:]))==12
full=paths(links)
open_air=paths(links[:13])
assert all(len(p)==12 for p in open_air)
cuts=[(a,b,len(open_air[a][b])-1,len(full[a][b])-1) for a,b in itertools.combinations(range(12),2) if len(open_air[a][b])>len(full[a][b])]
print('Minimum spacing', round(gap,2),'diameter',max(len(p)-1 for v in full for p in v.values()),'pairs shortened by tunnels',len(cuts))
print('Pairs for which removing a single link increases distance, in edge order')
print([sum(len(p[a][b])>len(full[a][b]) for a,b in itertools.combinations(range(12),2)) for i in range(18) for p in [paths(links[:i]+links[i+1:])]])
world=[line.split('|') for cat in ('basin','spine','tide') for line in Path(f'catalog/{cat}.txt').read_text(encoding='utf-8').splitlines()]
labels=[world[0][-6]]+[k for row in world[1:] for k in row[-6:-2]]
assert [labels[i] for i in stops]==names
coords=[int(p) for line in re.findall(r'^"([-0-9 ]+)',Path('source/land.txt').read_text(),re.M) for p in line.split()]
pts=list(zip(coords[::2],coords[1::2]))
assert len(pts)==57
roads=[(i,j) for i,j in itertools.combinations(range(57),2) if math.dist(pts[i],pts[j])**2<82000]
for i,(a,b) in enumerate(links):
    route=bfs(stops[a],roads)[stops[b]]
    print(i,['post','canal','tunnel'][modes[i]],' / '.join(labels[d] for d in route))
reach=[min(len(bfs(i,roads)[d])-1 for d in stops) for i in range(57)]
print('District distance from a station',dict(collections.Counter(reach)))

# Verify claims used in the profile. Pairs are undirected and costs are unit hops.
assert len(cuts)==26
diameters=[max(len(p)-1 for v in paths(pool) for p in v.values())
           for pool in [links[:13],links] + [links[:k]+links[k+1:] for k in range(18)]]
assert diameters[:2]==[5,4] and max(diameters[2:])==6
assert collections.Counter(reach)=={0:12,1:36,2:8,3:1}
losses=[sum(len(p[a][b])>len(full[a][b]) for a,b in itertools.combinations(range(12),2))
        for i in range(18) for p in [paths(links[:i]+links[i+1:])]]
assert sorted(range(18),key=losses.__getitem__,reverse=True)[:2]==[11,4]
assert losses[11]==13 and losses[4]==12
assert len(full[2][6])==2 and len(open_air[2][6])==5

# Optional. Ask the actual compiler to verify the packed values, not just Python.
import subprocess, tempfile, shutil
if len(sys.argv)>1:
    hb=Path(sys.argv[1]).resolve(strict=True)
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        for source in ['source/veinmap.txt','source/base.txt']:
            shutil.copy(source,root)
        (root/'maptest.txt').write_text(r'''use veinmap
fn main() {
    for i in 0 .. 12 {put(decimal(i)," ",vPortName(i)," ",decimal(vSite(i))," ",decimal(vX(i))," ",decimal(vY(i)),"\n")}
    for e in 0 .. 18 {put(decimal(e)," ",decimal(vA(e))," ",decimal(vB(e))," ",decimal(vMode(e)),"\n")}
    return 0
}
''',encoding='utf8')
        subprocess.run([hb,'run','source/weave.txt','=maptest','--read',temp,'--output',root/'linked.txt'],check=True)
        actual=subprocess.check_output([hb,'run',root/'linked.txt'],text=True).splitlines()
    wanted=[f"{i} {names[i]} {stops[i]} {x} {y}" for i,(x,y) in enumerate(xy)]
    wanted += [f"{i} {a} {b} {modes[i]}" for i,(a,b) in enumerate(links)]
    assert actual==wanted
    print('All 12 station and 18 link records match Humboldt.')
