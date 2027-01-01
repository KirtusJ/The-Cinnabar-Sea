"""Run with Python 3 from this folder, or pass the CSV directory."""
import csv
from pathlib import Path
import sys

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent

def rows(name, count):
    with (root / (name + ".csv")).open(newline="", encoding="utf-8-sig") as stream:
        table = [
            {k: int(v) if v.isdigit() else v for k, v in row.items()}
            for row in csv.DictReader(stream)
        ]
    assert len(table) == count, (name, len(table))
    return table

assert __debug__, "Run without -O"
for row in rows("counter", 18):
    assert row["backroom"] == row["whole"] == row["reloaded"] == 0, row

pairs = rows("journeys", 96) + rows("exile", 8)
by_origin = {}
for row in pairs:
    origin = row["court"], row["origin"]
    group = by_origin.setdefault(origin, {})
    key = row["mode"], row["gift"], row["forced_heat"]
    assert key not in group
    group[key] = row
assert len(by_origin) == 13
for origin, group in by_origin.items():
    assert len({r["destination"] for r in group.values()}) == 1
    for gift in (0, 1):
        post, cash, aid = (group[m, gift, 0] for m in range(3))
        assert post["loss"] == cash["loss"] == aid["loss"] == 0
        assert post["arrived"] == cash["arrived"] == aid["arrived"]
        assert cash["vault"] == post["vault"] + 11, cash
        assert cash["trust"] == post["trust"] - 6, cash
        assert aid["vault"] == post["vault"]
        # Peace is sampled after the winter close, including court drift.
        drift = int(origin == ("Yun", "Root Market") and gift == 1)
        assert aid["peace"] == post["peace"] + 4 - drift
        assert aid["harm"] == max(0, post["harm"] - 2)
        field = "fame" if post["landed"] else "support"
        assert aid[field] == min(250 if post["landed"] else 100,
                                 post[field] + (2 if post["landed"] else 7))
    for mode in range(3):
        item = group[mode, 1, 0]
        plain = group[mode, 0, 0]
        drift = int(origin == ("Yun", "Root Market") and mode == 2)
        assert item["peace"] == plain["peace"] + 4 - drift, item
        assert item["gift_held"] == 0
        if mode:
            failed = group[mode, 1, 1]
            assert failed["legs"] == failed["loss"] == 1
            assert failed["gift_held"] > 0
roll = rows("roll", 22)
for mode in (1, 2):
    visits = [r for r in roll if r["pocket"] == mode]
    assert len(visits) == 11 and all(r["closed"] == mode for r in visits)
    assert visits[0]["oldest"] == 684 < visits[-1]["oldest"]
risk = rows("risk", 7)
assert [r["loss"] for r in risk] == [0, 1, 1, 0, 0, 0, 2]
assert [r["job"] for r in risk] == [0, 3, 4, 1, 2, 1, 3]
for row in rows("wake", 4):
    assert row["power"] >= 110 and 1 <= row["outcome"] <= 3

all_runs = rows("cohort", 45)
for m, name in enumerate(("Post", "Broker", "Neighbors")):
    runs = [r for r in all_runs if r["mode"] == m]
    assert {r["seed"] for r in runs} == set(range(5415, 5430))
    assert all(r["jobs"] == 12 and r["finish_turn"] in range(1, 201) for r in runs)
    print(name, {k: sum(r[k] for r in runs) for k in
                 ("lost", "landed", "legacy", "vault_40", "trust_40", "harm_sum")})
print("PASS. 200 observations, 45 full campaigns.")
