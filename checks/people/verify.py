"""Recount the evidence. No compiler or game assets required for the CSV checks."""
from pathlib import Path
from itertools import product
import csv
import sys


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


def rows(folder, table):
    with (folder/(table+'.csv')).open(encoding='utf-8-sig',newline='') as f:
        return [{k:int(v) if v.removeprefix('-').isdigit() else v for k,v in r.items()}
                for r in csv.DictReader(f)]


def inspect_ledgers(folder):
    def read(name):
        data = (folder/('Tao-' + name + '.sav')).read_bytes()
        require(len(data)==57344 and data[:8]==b'SEA684.G',('unexpected format',name))
        check=721
        for n in data[16:]:
            check=(check*31+n)&0xffffffff
        require(check==int.from_bytes(data[8:12],'little'),('file check',name))
        require(data[17]==1,('wrong court',name))
        return data

    def diff(a,b):
        return {p for p in range(16,57344) if a[p]!=b[p]}

    for start in [720,881]:
        first=str(start)
        ready=read(first+'-ready')
        require(ready[16]+684==start and not ready[48671] and not ready[52864], 'bad starting year or packed')
        require(ready[52816:52820]==bytes([2,start-688,2,start-686]),'wrong household answers')
        prefix=first+('-letter-' if start==881 else '-')
        p,q=[read(prefix+branch) for branch in ('ordinary','keepsake')]
        require(diff(p,q)=={52864} and p[52864]==0 and q[52864]==7,'dispatch differs outside packed slot')
        for s in [p,q]:
            require(s[48669:48673]==bytes([6,0,1,1]),'not low-profile Post from Peach Ford to Red Stair')

    for stage in ['882-receipt','882-expedition']:
        p,q=[read(stage+'-'+branch) for branch in ('ordinary','keepsake')]
        require(diff(p,q)=={2451,52820,52821,52822,52823,53298},'unknown difference after arrival')
        require((p[53298],q[53298])==(72,80) and (p[2451],q[2451])==(90,94),'support or local peace')
        require(q[52820:52824]==bytes([1,198,1,2]),'missing gift mark')
        require(p[2192]==(7 if stage.endswith('expedition') else 33),'incorrect purse')
    for stage in ['883-home','883-end']:
        p,q=[read(stage+'-'+branch) for branch in ('ordinary','keepsake')]
        require((p[3984+4],q[3984+4])==(2,1),'Twin Rafts did not pass from Lin to Tao')
        require((p[2192+7],q[2192+7])==(0,1),'wrong final district count')
    print('PASS 14 ledgers. The two outgoing bags differ only in slot 52864 and their file checks.')


def verify(path):
    records=rows(path,'choices')
    keys=[(r['station'],r['first'],r['second'],r['parcel']) for r in records]
    require(keys==list(product(range(12),[1,2],[1,2],[1,2])),'missing or reordered branch')
    require({r[field] for r in records for field in ['opening_effect','return_effect']}==set(range(16)), 'effects')
    for r in records:
        require(r['coda_field']==10+r['first']*2+r['second'],('wrong ending',r))
        require(r['year']==r['first_year']+5==r['second_year']+3,('wrong winter',r))
        require((r['gift'],r['parcel']) in [(1,1),(2,1),(3,2)],('wrong gift',r))
    print('PASS all 48 paths, 16 choice effects and 96 paired dispatches')
    damage=rows(path,'damaged')
    require(len(damage)==32 and all(not any(r[f] for f in ['household_accepted','whole_accepted','reloaded']) for r in damage),'bad record accepted')
    final=rows(path,'end')
    require([(r['start'],r['terminal_stage']) for r in final]==list(zip(range(878,884),[4,4,4,4,2,1])),'wrong late coda')
    print('PASS 32 inconsistent records rejected, six late commissions')
    early=rows(path,'campaign')
    require(len(early)==12 and all(not r['districts'] for r in early),'Tao ceased to be landless')
    require([(r['parcel'],r['packed'],r['support'],r['silver'],r['heat']) for r in early[6:]]==[
        (1,0,84,45,0),(1,1,92,45,0),(2,0,79,58,3),(2,1,79,64,0),(3,0,79,58,4),(3,1,79,64,1)],'Tao comparison')
    late=rows(path,'landing')
    require(len(late)==12,'landing rows')
    for key,expected in [('support',[72,80]),('silver',[33,33]),('ground_score',[78,86])]:
        require([r[key] for r in late if r['step']=='receipt']==expected,'arrival '+key)
    require([r['holder'] for r in late if r['step']=='ending']==['Lin','Tao'],'late landing')
    print('PASS both Tao campaigns, including the change of hands at Twin Rafts')
    if (path/'examples').is_dir():
        inspect_ledgers(path/'examples')


if __name__=='__main__':
    verify(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent)
