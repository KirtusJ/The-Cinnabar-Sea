"""Build and exercise The Ash Interregnum via the normal Humboldt reader."""
import argparse
import concurrent.futures
import csv
import hashlib
import pathlib
import subprocess
import tempfile
import zipfile

Path = pathlib.Path
GAME = Path(__file__).resolve().parents[2]
COLUMNS = (
    "seed court opening policy winter old paper vacancy nacre ashes successor "
    "peak_tributaries player_tribute_winters first_vacancy_plus_one arrival defeat "
    "final_phase scar moves new_dynasties restorations reloads peak_strain writs "
    "stories transfers winner founder_plus_one seat other_actions teeth_winters"
).split()
COHORT = {0: 150, 10: 15, 20: 15, 30: 15, 21: 15, 23: 15, 25: 15}
SEED = 1500
OLD_SAVE = "c2959a2c41283f4cd95feecc4c3af6326878e0fcac942d1ca1d876d8ee97677c"
LIMITS = ("--memory", "1200000000", "--steps", "180000000000")


def check(condition, text):
    if not condition:
        raise ValueError(text)


def invoke(*args, cwd=GAME):
    result = subprocess.run(
        list(map(str, args)), cwd=cwd, capture_output=True,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    if result.returncode:
        raise RuntimeError(f"{args!r}\n{(result.stdout+result.stderr).decode(errors='replace')}")
    return result.stdout


def compile_driver(hb, work, name, base=GAME):
    woven = work / f"{name}.txt"
    driver = work / f"{name}.hb"
    invoke(hb, "run", "source/weave.txt", f"={name}", "--read", "source",
           "--output", woven, *LIMITS, cwd=base)
    invoke(hb, "make", woven, "--output", driver, cwd=base)
    print("Woven", name, hashlib.sha256(woven.read_bytes()).hexdigest(), flush=True)
    return driver


def library(hb, book, base):
    invoke(hb, "run", "source/library.txt", "catalog/basin.txt", "catalog/spine.txt",
           "catalog/tide.txt", "catalog/accounts.txt", "--read", "catalog",
           "--output", book, *LIMITS, cwd=base)
    return book


def legacy(hb, work):
    # Keep the v1.4.0 control usable in a source ZIP and in the detached timeline.
    save = work / "Dais-790.sav"
    with zipfile.ZipFile(GAME / "checks/ash/historical.zip") as archive:
        save.write_bytes(archive.read("Dais-790.sav"))
    return save


def parse(data):
    records = []
    for row in csv.reader(data.splitlines()):
        check(len(row) == len(COLUMNS), f"Unexpected columns {row!r}")
        d = dict(zip(COLUMNS, map(int, row)))
        check(d["court"] == d["seed"] % 15, row)
        check(sum(map(int, row[5:11])) == d["winter"] == 200, row)
        check(0 <= d["final_phase"] <= 5 and 0 <= d["seat"] < 57, row)
        check(0 <= d["peak_tributaries"] <= 14 and d["reloads"] >= 11, row)
        check(d["player_tribute_winters"] <= d["nacre"], row)
        check(d["teeth_winters"] <= d["nacre"], row)
        check(not d["arrival"] or d["first_vacancy_plus_one"], row)
        check(not d["defeat"] or 0 < d["arrival"] <= d["defeat"], row)
        check(d["opening"] != 2 or d["arrival"] == 1, row)
        check(d["opening"] != 2 or d["player_tribute_winters"] > 0, row)
        check(d["policy"] != 5 or d["other_actions"] > 0, row)
        records.append(d)
    return records

def write_table(path, records):
    with path.open("w", newline="", encoding="ascii") as f:
        writer = csv.DictWriter(f, list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def group(rows):
    def n(k):
        return sum(d[k] > 0 for d in rows)

    def total(k):
        return sum(d[k] for d in rows)

    return dict(
        opening=rows[0]["opening"], policy=rows[0]["policy"], runs=len(rows),
        paper=n("paper"), vacant=n("first_vacancy_plus_one"),
        arrived=n("arrival"), defeated=n("defeat"),
        dragon_at_close=sum(d["final_phase"] == 3 for d in rows),
        city_of_teeth=n("teeth_winters"), player_bound=n("player_tribute_winters"),
        peak=max(d["peak_tributaries"] for d in rows),
        sum_peaks=total("peak_tributaries"), tribute_winters=total("player_tribute_winters"),
        moved=n("moves"), new_dynasty=n("new_dynasties"), restored=n("restorations"),
        writs=total("writs"), stories=total("stories"), other_actions=total("other_actions"),
        reloads=total("reloads"),
    )


def assemble(records, out):
    rows = sorted(records, key=lambda r: (r["opening"], r["policy"], r["seed"]))
    actual = [(r["opening"]*10 + r["policy"], r["seed"]) for r in rows]
    expected = [(m, j) for m in sorted(COHORT) for j in range(SEED, SEED + COHORT[m])]
    check(actual == expected, "Missing, duplicate, or misplaced campaign")
    summary = [group([r for r in rows if r["opening"]*10 + r["policy"] == m])
               for m in sorted(COHORT)]
    out.mkdir(parents=True, exist_ok=True)
    write_table(out / "campaigns.csv", rows)
    write_table(out / "summary.csv", summary)
    print((out / "summary.csv").read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hb", default="humboldt", help="path to the Humboldt executable")
    parser.add_argument("--book", type=Path, help="prebuilt book from the current catalog")
    parser.add_argument("--legacy", type=Path, help="Dais 790 ledger from main 8b6326d")
    parser.add_argument("--workers", type=int, default=1, choices=[1, 2])
    parser.add_argument("--controls-only", action="store_true")
    parser.add_argument("out", type=Path, help="directory for new CSVs")
    args = parser.parse_args()
    hb = str(Path(args.hb).resolve()) if Path(args.hb).exists() else args.hb
    with tempfile.TemporaryDirectory(prefix="ash-census-") as td:
        work = Path(td)
        book = args.book.resolve() if args.book else library(hb, work / "game.book", GAME)
        driver = compile_driver(hb, work, "playash")
        save = args.legacy.resolve() if args.legacy else legacy(hb, work)
        check(hashlib.sha256(save.read_bytes()).hexdigest() == OLD_SAVE,
              "Unexpected pre-expansion save")
        for args_ in [("=controls",), ("=older", save)]:
            output = invoke(hb, "run", driver, book, *args_, *LIMITS).decode().strip()
            check(output.startswith("PASS"), output)
            print(output, flush=True)
        for name in ("playashimport", "playashentry"):
            control = compile_driver(hb, work, name)
            result = invoke(hb, "run", control, book, *LIMITS).decode().strip()
            check(result.startswith("PASS"), result)
            print(result, flush=True)
        slots = []
        with zipfile.ZipFile(GAME / "docs/ash/Three-Ledgers.zip") as archive:
            for k in range(1, 4):
                slot = work / f"Cinnabar-{k}.sav"
                slot.write_bytes(archive.read(slot.name))
                slots.append(slot)
        continuation = compile_driver(hb, work, "playslots")
        output = invoke(hb, "run", continuation, book, *slots, *LIMITS).decode().strip()
        check("Same bytes as slot 3" in output and "Hour remains spent" in output, output)
        print(output, flush=True)
        if args.controls_only:
            return

        def batch(job):
            mode, seed = job
            text = invoke(hb, "run", driver, book, f"={mode}", f"={seed}",
                          "=5", *LIMITS).decode()
            results = parse(text)
            check(len(results) == 5, text)
            print(f"mode {mode:2}  seeds {seed}-{seed+4}", flush=True)
            return results

        jobs = [(m, j) for m in COHORT for j in range(SEED, SEED + COHORT[m], 5)]
        with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
            records = [d for rows in pool.map(batch, jobs) for d in rows]
        assemble(records, args.out)


if __name__ == "__main__":
    main()
