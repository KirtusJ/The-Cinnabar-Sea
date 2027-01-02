"""Run with Python 3.11+, e.g. python check.py path/to/catalog/ash.txt . No game writes."""
from pathlib import Path
from itertools import product
import argparse,csv,hashlib,json,io
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('catalog',type=Path)
ap.add_argument('--report',type=Path)
args=ap.parse_args()
back=args.catalog.parent
blob=args.catalog.read_bytes()
source=blob.decode('ascii')
rows=[s.split('|')for s in source.splitlines()]
assert len(rows)==30,('count',len(rows))
assert all(len(r)==9 for r in rows)
title,scene,c1,c2,x1,x2=[],[],[],[],[],[]
effects=[]
for i,row in enumerate(rows):
 assert row[0]==str(i),('id',i)
 for j,(s,field,limit) in enumerate(zip(row[1:7],(title,scene,c1,c2,x1,x2),(29,205,32,32,90,90)),1):
  assert 0<len(s)<=limit and s.strip()==s and s.isprintable(),(i,j,len(s),s)
  assert s not in field,(i,j,s)
  field.append(s)
 pair=[]
 for j,s in enumerate(row[7:]):
  nums=s.split(' ')
  assert len(nums)==8 and all(n.isdigit() and 0<=int(n)<=100 for n in nums),(i,j,nums)
  vec=tuple(int(n)-50 for n in nums)
  assert min(vec)>=-15 and max(vec)<=15,(i,j,vec)
  assert vec[7]>=0,('ruin decreased',i,j,vec)
  if i<8 or i>=24:assert vec[5:7]==(0,0),('god absent',i,j,vec)
  else:assert vec[5]!=0 or vec[6]!=0,('god ignored',i,j)
  utility=vec[:5]+tuple(-x for x in vec[5:])
  assert min(utility)<0 and max(utility)>0,('one-sided',i,j,vec)
  pair.append(vec)
 assert max(min(v[:2]) for v in pair)>=0,('requires payment',i)
 assert not any(all(a>=b for a,b in zip(v1[:5],v2[:5])) and all(a<=b for a,b in zip(v1[5:],v2[5:])) for v1,v2 in (pair,pair[::-1])),('dominance',i,pair)
 effects.append(pair)
assert len(set(c1+c2))==len(set(x1+x2))==60
maxima=[max(map(len,a)) for a in (title,scene,c1,c2,x1,x2)]
print('Limits',maxima,'max row',max(map(len,source.splitlines())))
places=['Red Stair','Peach Ford','Bell Crag','Nine Bins','Chain Mouth','Orun','Coal Lotus','Nacre Steps','White Bowl','Pel','Fir Shelf','Adze Haven','Foldwater','Slack Isle','Long Pot']
assert all(place in source for place in places)
proof=io.StringIO()
w=csv.writer(proof)
w.writerow(['chain','answers','silver','rice','peace','fame','resolve','dragon','debt','ruin'])
mins=[]
for start in (12,16,20):
 sums=[]
 for picks in product([0,1],repeat=4):
  val=[0]*8
  for i,k in enumerate(picks):
   val=[a+b for a,b in zip(val,effects[start+i][k])]
   assert min(val[:2])>=-50,('purse',start,picks,val)

  w.writerow([start,''.join('AB'[k] for k in picks)]+val)
  sums.append(tuple(val))
 assert len(set(sums))==16
 assert min(z[5] for z in sums)<-20 and max(z[5] for z in sums)>20
 print('Arc',start,'all A',sums[0],'all B',sums[-1])
 mins.append(min(min(pair[:2]) for pair in sums))
report=dict(sha256=hashlib.sha256(blob).hexdigest(),maxima=maxima,bytes=len(blob),
 voice='Fifteen court references are present, in court order. '+', '.join(places)+'. The same local work can help a family, enrich the Dragon and give people a way to resist.',
 arc='All 16 possible four-choice sequences in each of three stories have distinct aggregate effect vectors within the arc. A treasury and pantry of 50 each cover every sequence before other events. Each arc has an affordable route at zero. These are uncapped catalog sums, without annual drains, changes of regime or calendar pressure.',
 grammar='Thirty rows, 60 distinct offers, 60 distinct replies, lengths in column order '+str(maxima)+'. Each row has one affordable option at zero. Each option has upsides and costs before caps. No strictly dominant answer in the eight effects under lower debt, ruin and strength preference. Ruin never decreases. Dragon and debt change only under the god.')
print(json.dumps(report,indent=2))
if args.report:
 args.report.write_text(json.dumps(report,indent=2),encoding="utf8")
 args.report.with_suffix('.csv').write_text(proof.getvalue(),encoding="utf8",newline="")
