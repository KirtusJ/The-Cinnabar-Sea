"""Replay the paired Twin Rafts example against the current simulator."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

GAME = Path(__file__).resolve().parents[2]
LIMITS = ("--memory", "1200000000", "--steps", "180000000000")
RECORD = 57344


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hb", default="humboldt", help="Humboldt executable")
    args = parser.parse_args()

    def invoke(*argv):
        return subprocess.check_output([args.hb, *argv], cwd=GAME)

    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        source = work / "source"
        shutil.copytree(GAME / "source", source)
        shutil.copyfile(GAME / "checks/people/tabletest.txt", source / "tabletest.txt")
        book, woven, driver = work / "book", work / "rafts.hn", work / "rafts.hb"
        invoke("run", "source/library.txt", "catalog/basin.txt", "catalog/spine.txt",
               "catalog/tide.txt", "catalog/accounts.txt", "--read", "catalog", "--output", book)
        invoke("run", "source/weave.txt", "=tabletest", "--read", source,
               "--output", woven, *LIMITS)
        invoke("make", woven, "--output", driver)
        trace = invoke("run", driver, book, "=landing", *LIMITS)
        records = invoke("run", driver, book, "=ledgers", *LIMITS)
    expected = Path(__file__).with_suffix(".csv").read_bytes().replace(b"\r\n", b"\n")
    require(trace.replace(b"\r\n", b"\n") == expected, "Crossing diverged from rafts.csv")
    require(len(records) == 11 * RECORD, "Expected the start and two five-stage histories")
    saves = [records[i:i+RECORD] for i in range(0, len(records), RECORD)]
    differences = [i for i in range(16, RECORD) if saves[1][i] != saves[6][i]]
    require(differences == [52864], "The two couriers carried different state besides the mat")
    require((saves[1][52864], saves[6][52864]) == (0, 7), "Unexpected keepsake")
    require([saves[i][3984 + 4] for i in (4, 5, 9, 10)] == [2, 2, 1, 1],
            "Expected Lin without the mat and Tao with it at the landing and the close")
    print("PASS Twin Rafts, 11 ledgers, one outgoing byte, 71 and 79 support, Lin and Tao")


if __name__ == "__main__":
    main()
