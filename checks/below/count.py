"""Check the published hearing records using only Python's standard library."""
import csv
from collections import Counter
from pathlib import Path
import sys

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

directory = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
parties = ['Palace', 'Benches', 'Exchange']
years = [733, 783, 833, 883]
reference = None
for table, aligned in [('votes', True), ('opposed', False)]:
    with (directory / (table+'.csv')).open(encoding='utf-8-sig', newline='') as src:
        data = list(csv.DictReader(src))
    courts = list(dict.fromkeys(row['court'] for row in data))
    require(len(courts) == 15 and len(data) == 180, 'Incomplete set of courts')
    keys = [(row['court'], row['pledge'], int(row['winter'])) for row in data]
    require(keys == [(c,p,y) for c in courts for p in parties for y in years], 'Wrong hearing order or missing row')
    require(reference is None or keys == reference, 'Unmatched year, court or pledge')
    reference = keys
    results = Counter()
    for row in data:
        ballots = {p:int(row[p.lower()]) for p in parties}
        pledge = row['pledge']
        require(20 <= sum(ballots.values()) <= 70 and ballots[pledge] >= 5, row)
        winner = max(parties, key=lambda p: (ballots[p], p == pledge))
        require(winner == row['law'] and (pledge == winner) == aligned, row)
        require(0 <= int(row['affected']) <= 15 and row['emperor'] in courts, row)
        if winner == 'Exchange':
            require(courts.index(row['emperor'])+1 == int(row['award_one_based']), row)
        results[winner] += 1
    print('PASS', table, len(data), 'ballots tallied', dict(results))

lines = (directory / 'control.txt').read_text(encoding='utf8').splitlines()
require(len(lines) == 16, 'Missing hearing control')
for j, line in enumerate(lines):
    k, a = divmod(j, 4)
    f = line.split()
    require(int(f[1]) == k and int(f[2]) == years[a] and int(f[8]) == k, line)
    require((20 if k else 0) <= sum(map(int,f[4:7])) <= (70 if k else 50), line)
print('PASS all 16 controls, including four unpetitioned ages')
