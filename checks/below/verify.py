"""Check the reported counts and optionally the 108 generated in-game snapshots."""
from collections import Counter, defaultdict
import csv
from pathlib import Path
import sys

if not __debug__:
    sys.exit("Use Python without -O to run checks.")
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
courts = "Yun Tao Lin Sen Hei Orun Kha Miro Dais Pel Nar Vel Suy Iro Ami".split()
stops = "Red Stair|Throat Gate|Coal Lotus|Nacre Steps|White Bowl|Goat Track|Peach Ford|Reed Mile|Chain Mouth|Foldwater|Slack Isle|Root Market".split("|")

def rows(name):
    with (root/name).open(encoding="utf-8-sig",newline="") as stream:
        for row in csv.DictReader(stream):
            yield {k:int(v) if v.isnumeric() else v for k,v in row.items()}

market={(r["case"],r["winter"]):r for r in rows("market.csv")}
assert len(market)==12
assert market[0,686]["losses"]==1 and market[1,686]["losses"]==0
assert market[0,686]["deliveries"]==2 and market[1,686]["deliveries"]==3
assert market[2,717]["collected"]==27 and market[3,717]["collected"]==23
assert market[2,717]["peace"]==market[3,717]["peace"]+12
assert market[2,717]["trust"]==market[3,717]["trust"]+20
assert market[3,717]["stamps"]==0
invalid=list(rows("malformed.csv"))
assert len(invalid)==25
assert not any(r["accepted"] for r in invalid),[r for r in invalid if r["accepted"]]
print("PASS 25 invalid postal registers rejected, street market and loan decisions")
branches = {(r["cargo"],r["winter"]):r for r in rows("branch.csv")}
assert len(branches)==9
def branch(k,t=684):
    return branches[k,t]
assert [branch(k)["paid"] for k in ("Post","Secrets","Mothmilk")]==[5,18,24]
assert [branch(k)["authority"] for k in ("Post","Secrets","Mothmilk")]==[75,67,71]
assert branch("Post")["private_letter"]==branch("Secrets")["private_letter"]==1
assert branch("Mothmilk",685)["loss"]==branch("Secrets",686)["loss"]==1
assert branch("Mothmilk",686)["reed_mile_harm"]==9

veto=list(rows("veto.csv"))
assert [r["halls"] for r in veto]==[0,1,2,3,4,5,6,7,7]
assert [r["vote_eligible"] for r in veto]==[0,0,0,0,0,0,0,1,0]
assert min(r["authority"] for r in veto[:8])>40
assert veto[-1]["crown"]=="Tao" and veto[-1]["assembly"]==4
events = {(r["scenario"],r["intervention"],r["winter"]):r for r in rows("events.csv")}
assert len(events)==66
snap = root/"snapshots"
def readsave(key):
    z=(snap/(key+".sav")).read_bytes()
    assert len(z)==57344 and z[:8]==b"SEA684.G"
    total=721
    for byte in z[16:]:
        total=(total*31+byte)&0xffffffff
    assert total==int.from_bytes(z[8:12],"little")
    return z

for scenario,house,year in [(0,"Yun",684),(1,"Tao",715),(2,"Hei",726)]:
    if snap.exists():
        assert readsave(house+"-action-00-start")==readsave(house+"-control-00-start")
    for t in range(year,year+11):
        control = events[scenario,0,t]
        action = events[scenario,1,t]
        if scenario==0:
            if t<690:
                assert action["canal11"]==0 and control["canal11"]>0
            if t==684: assert (control["station"],action["station"])==("Reed Mile","Chain Mouth")
            if t==685: assert control["delivered"]==action["delivered"]==1
        elif t<year+5:
            assert dict(control,intervention=1)==action
        elif scenario==1:
            assert control["land"]==0 and action["land"]==1 and action["assembly"]==2
        elif t<736:
            assert action["assembly"]==4 and action["crown"]=="Hei" and control["crown"]=="Yun"
        else:
            assert action["land"]==control["land"]==0 and action["crown"]=="Suy"
        if snap.exists():
            for r,side in ((action,"action"),(control,"control")):
                prefix=f"{house}-{side}-{t}"
                if t<year+6: assert readsave(prefix+"-ready")[16]==t-684
                z=readsave(prefix+"-close")
                assert z[16]==t-683 and courts[z[17]]==house and z[19]==r["authority"]
                assert courts[z[3984]]==r["crown"]
                pos=2064+128*z[17]
                assert z[pos]==r["vault"] and z[pos+7]==r["land"]
                b=z[48668:49148]
                assert stops[b[1]]==r["station"] and b[13]==r["delivered"] and b[27]==r["assembly"]
                assert sum(int(i>0) for i in b[64:76])==r["halls"]
                assert b[99]==r["canal11"] and b[10]==r["stamps"] and b[3]==r["parcel"]
if snap.exists():
    assert len(list(snap.glob("*.sav")))==108
    print("PASS 108 snapshots, checksum and recorded winter values")
print("PASS alternative mail, closure, restoration and throne branches")

by_seed=defaultdict(dict)
types="post secrets mothmilk clinic passage grain".split()
for r in rows("results.csv"):
    mode=r["policy"]
    assert mode in range(8) and mode not in by_seed[r["seed"]]
    assert courts[r["seed"]%15]==r["court"]
    assert sum(r[t] for t in types)+r["seized"]+r["expired"]==r["sent"]<=200
    assert 0<=r["crisis_station_years"]<=2400 and 0<=r["authority_sum"]<=20000
    assert 0<=r["paid"]<=38*r["sent"] and r["spent"]<=6*r["sent"]
    assert r["freight_completed"]<=3000 and r["hidden"]+r["public_palace"]<=r["freight_completed"]
    assert r["exile_deliveries"]<=r["exile_years"] and r["imperial_years"]+r["exile_years"]<=200
    assert not r["grain"]
    if mode<2: assert r["sent"]==0
    if mode==0: assert r["links_used"]==r["freight_completed"]==0
    if mode>=1: assert r["links_used"]>=3000
    if mode in (3,4): assert r["spent"]==6*r["sent"] and r["sent"]==r["mothmilk"]+r["seized"]+r["expired"]
    if mode!=6: assert r["assembly"]==r["vote_season"]==0
    by_seed[r["seed"]][mode]=r
assert by_seed and all(len(s)==8 for s in by_seed.values())
assert len(by_seed)==max(by_seed)-min(by_seed)+1
if len(by_seed)>=15: assert {s[0]["court"] for s in by_seed.values()}==set(courts)
count=len(by_seed)*8
print(f"PASS {count} campaigns, {count*200:,} winter closes, {count*4} scheduled disk-format round trips")
print("m delivered seized expired tunnels net_silver crisis_pct mean_authority mean_vault votes crown_years landed")
for m in range(8):
    group=[x[m] for x in by_seed.values()]
    def total(field):
        return sum(r[field] for r in group)
    n=len(group)
    print(m,total("sent")-total("seized")-total("expired"),total("seized"),total("expired"),
        total("tunnels"),total("paid")-total("spent"),round(total("crisis_station_years")/n/24,2),
        round(total("authority_sum")/n/200,2),round(total("vault_sum")/n/200,2),
        sum(r["assembly"]>1 for r in group),total("imperial_years"),total("landed"))
print("Assembly outcomes",dict(Counter(x[6]["assembly"] for x in by_seed.values())))
for a,b,metric in [(4,3,"seized"),(4,3,"mothmilk"),(4,3,"crisis_station_years"),(4,3,"tunnels"),
                   (3,2,"authority_sum"),(5,4,"crisis_station_years"),(6,5,"imperial_years"),
                   (6,5,"legacy"),(6,5,"exile_years"),(6,5,"landed")]:
    deltas=[x[a][metric]-x[b][metric] for x in by_seed.values()]
    print(f"{a} vs {b}, {metric} higher {sum(d>0 for d in deltas)}, lower {sum(d<0 for d in deltas)}, tied {deltas.count(0)}")
