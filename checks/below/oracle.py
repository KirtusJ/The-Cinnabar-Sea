"""Compare paths from the game's native router against an independent cost calculation."""
from pathlib import Path
import sys
if not __debug__:
    sys.exit("Run without -O to execute the checks.")
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
traces=iter((root/"routes.txt").read_text().splitlines())
edges=[(1,2),(1,5),(5,0),(3,4),(4,7),(7,0),(11,10),(2,3),(6,0),
       (0,8),(9,10),(7,11),(8,9),(2,6),(6,7),(5,8),(8,11),(9,11)]
baseline={}
quotes=0
rows=[]
for mode in range(21):
    for avoid in (0,1):
        weights=list(map(int,next(traces).split(",")))
        assert len(weights)==len(edges)
        assert [j for j,w in enumerate(weights) if not w]==([mode-1] if 1<=mode<=18 else [])
        # Floyd-Warshall over undirected weights. Do not reproduce priority or tie-breaking.
        d=[[0 if a==b else 100000 for b in range(12)] for a in range(12)]
        for (x,y),w in zip(edges,weights):
            if w:
                d[x][y]=d[y][x]=w
        for k in range(12):
            for x in range(12):
                for y in range(12):
                    d[x][y]=min(d[x][y],d[x][k]+d[k][y])
        changed=dearer=0
        for x in range(12):
            for y in range(12):
                if x==y:
                    continue
                route=tuple(map(int,next(traces).split(",")))
                total=0
                here=x
                visited={x}
                for e in route:
                    assert 0<=e<len(edges) and weights[e] and here in edges[e]
                    here=sum(edges[e])-here
                    assert here not in visited
                    visited.add(here)
                    total+=weights[e]
                assert here==y and total==d[x][y]
                quotes+=1
                key=(avoid,x,y)
                if mode==0:
                    baseline[key]=(route,total)
                old,cost=baseline[key]
                changed+=old!=route
                dearer+=total>cost
                if 1<=mode<=18:
                    assert total>=cost
                    if (mode-1) in old:
                        assert old!=route
        rows.append((mode,avoid,changed,dearer))
assert next(traces,None)==None
assert quotes==5544
print(f"PASS {quotes} legal minimum-cost journeys, including 18 single-link closures, tolls and one winter of traffic")
for avoid in (0,1):
    best=max((dearer,changed,mode-1) for mode,kind,changed,dearer in rows if kind==avoid and 1<=mode<=18)
    print(f"Most ordered pairs with higher cost, route mode {avoid}: link {best[2]}, {best[0]} of 132")
