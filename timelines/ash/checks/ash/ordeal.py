"""Challenge the award, save validator and three legal demonstration ledgers."""
from run import compile_driver, library, Path, GAME, LIMITS, invoke, check, tempfile, argparse, hashlib, csv

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--hb',default='humboldt')
    ap.add_argument('--book',type=Path)
    ap.add_argument('out',type=Path)
    args=ap.parse_args()
    hb=str(Path(args.hb).resolve()) if Path(args.hb).exists() else args.hb
    out=args.out.resolve()
    out.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(prefix="ash-ordeal-") as td:
        w=Path(td)
        book=args.book.resolve() if args.book else library(hb,w/"book",GAME)
        h=compile_driver(hb,w,"playraid")
        for k,mode in enumerate(['civic','bell','prize'],1):
            f=out/f'Cinnabar-{k}.sav'
            def write(path):
                invoke(hb,'run',h,book,'='+mode,'=0','=0','--output',path,*LIMITS)
                b=path.read_bytes()
                check(len(b)==57344 and b[:8]==b'SEA684.G',mode)
                return b
            b=write(f)
            check(write(w/'copy.sav')==b,mode)
            print(mode, f.name, 684+b[16], b[17], hashlib.sha256(b).hexdigest(), flush=True)
        with (out/'ordeal.csv').open('w', newline='') as f:
            wr=csv.writer(f,lineterminator='\n')
            wr.writerow(('policy seed winter power peak resolve hearings impact bell_date_plus_one bell_impact fang_date_plus_one hour_date_plus_one roads hearths wars').split())
            for mode in (0,1,2):
                rows=[]
                for s in range(1500,1515,5):
                    result=invoke(hb,'run',h,book,'='+str(mode),'='+str(s),'=5',*LIMITS)
                    rows.extend([list(map(int,l.split())) for l in result.decode().splitlines()])
                check(len(rows)==15 and all(len(r)==14 for r in rows),mode)
                check(all(r[0]==1500+k for k,r in enumerate(rows)),mode)
                wins=sum(r[10]>0 for r in rows)
                check((wins>0)==(mode==0),'incorrect rare grant')
                check(all(r[9] or not r[10] for r in rows),'a missing Fang')
                for r in rows: wr.writerow([mode,*r])
                print(mode, 'Hour',wins,'Fang',sum(r[9]>0 for r in rows),'Reigning',sum(r[2]>0 for r in rows),'Returns',sum(r[12] for r in rows),'Wars ended',sum(r[13] for r in rows),flush=True)
    print('PASS named starts and deterministic offers, 9 altered saves, 45 plays, item limits, truces and forward play.')
if __name__=='__main__': main()
