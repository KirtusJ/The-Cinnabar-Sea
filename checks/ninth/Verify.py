"""Independent cross-check of the paired tables, using the standard library.

Run Python 3.9+ with assertions. With no argument, read CSVs beside this script.
Pass a directory to check a fresh pair of tables. This checks the emitted
records. The full Humboldt runner checks each world and the underlying saves.
"""
from collections import Counter
import csv
from pathlib import Path
import sys

COURTS='Yun Tao Lin Sen Hei Orun Kha Miro Dais Pel Nar Vel Suy Iro Ami'.split()
MODES=('Watch', 'Iron', 'Lanterns', 'Salt', 'Tell', 'Cycle')
LABELS={'court','start_crown','end_crown'}

def read(file, first, n, modes):
    records={}
    with file.open(encoding='utf8', newline='') as f:
        for values in csv.DictReader(f):
            r={k:(v if k in LABELS else int(v)) for k,v in values.items()}
            seed,mode,w=r['seed'],r['policy'],r['wake']
            assert first<=seed<first+n and w in (1,2,3) and mode in modes
            key=seed,mode,w
            assert key not in records
            assert r['court']==COURTS[seed%15]
            assert r['start_crown'] in COURTS and r['end_crown'] in COURTS
            assert r['ending'] in (1,2,3,4)
            assert 0<=r['tell_matches']<=r['orders']<=r['strikes']<=9
            assert r['opens']==(690,750,850)[w-1]
            assert r['final_winter']==r['opens']+2*r['strikes']-1
            assert r['initial_hp']==199+w
            assert r['final_hp']==max(0,r['initial_hp']-r['power']-r['other_power'])
            assert bool(r['final_hp'])==(r['ending']==4)
            assert r['ending']!=4 or r['strikes']==9
            assert 0<=r['breach_crown_changes']<=r['breach_transfers']<=r['breaches']<=r['strikes']
            assert 0<=r['exiled_at_warnings']<=r['strikes']
            assert 0<=r['crown_transfers']<=r['strikes']
            assert r['landed_at_end'] in (0,1)
            assert r['exiles_reinstated'] in (0,1)
            assert r['exiles_reinstated']==0 or r['ending']==2
            if mode==4:
                assert r['orders']==r['tell_matches']
            if mode==0:
                assert r['orders']==r['power']==0
            records[key]=r
    assert len(records)==n*len(modes)*3
    for seed in range(first,first+n):
        assert len({records[seed,m,1]['start_crown'] for m in modes})==1
    return list(records.values())

def show(title, rows, modes):
    print(title)
    print('Policy      W1 wins  W2 wins  W3 wins    Iron  Lamps   Salt  Broken    Falls  Crowns  Returns')
    for m in modes:
        subset=[r for r in rows if r['policy']==m]
        outcomes=Counter(r['ending'] for r in subset)
        sums=[sum(r[k] for r in subset) for k in ('breach_transfers','crown_transfers','exiles_reinstated')]
        wins=Counter(r['wake'] for r in subset if r['ending']!=4)
        print(f'{MODES[m]:<10}'+''.join(f'{wins[w]:8d}' for w in (1,2,3))+'  '+''.join(f'{outcomes[k]:7d}' for k in (1,2,3,4))+'  '+''.join(f'{v:8d}' for v in sums))
    print(len(rows)//3, 'campaigns,', len(rows),'wake settlements,',
          sum(r['strikes'] for r in rows),'bell resolutions,',sum(r['orders'] for r in rows),'pledges')
    print('')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O, with assertions enabled.')
    base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
    show('Tuning cohort, 30 campaigns per policy',read(base/'cohort.csv',684,30,range(6)),range(6))
    show('Fresh seeds, 90 campaigns per policy',read(base/'holdout.csv',960,90,(0,4)),(0,4))
    print('PASS complete paired seeds, court cycle, years, damage, endings and count bounds.')
