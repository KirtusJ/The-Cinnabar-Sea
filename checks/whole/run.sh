#!/bin/sh
# Usage: sh checks/whole/run.sh HUMBOLDT BOOK OUT [LEDGER...]
# Run it from the game folder. BOOK is the packed library of a build, OUT a new folder.
# main.sums holds the sums of main at 8179377 with one rule added: a displaced court goes home (see Whole.md). The script ends with 1 if anything is wrong.
set -e
HB=$1 BOOK=$2 OUT=$3; shift 3
L="--memory 1500000000 --steps 90000000000"
mkdir "$OUT" "$OUT/src"; cp source/*.txt checks/whole/*.txt "$OUT/src/"
for t in same tangle older balance; do (
    "$HB" run source/weave.txt =$t --read "$OUT/src" --output "$OUT/$t.w" $L
    "$HB" run source/busiest.txt "$OUT/$t.w" --output "$OUT/$t.txt" $L
    "$HB" make "$OUT/$t.txt" --output "$OUT/$t.hb" > "$OUT/$t.make") & done; wait
for t in same tangle older balance; do [ -s "$OUT/$t.hb" ] || { echo "$t did not build"; exit 1; }; done
for n in 0 4 8 12; do "$HB" run "$OUT/same.hb" "$BOOK" =$n $L > "$OUT/same.$n" 2>&1 & done; wait
for s in 1000 2000 3000 4000 5000 6000; do "$HB" run "$OUT/tangle.hb" "$BOOK" =$s =8 $L > "$OUT/tangle.$s" 2>&1 & done; wait
for m in on off nohouse; do
    for s in 1001 1009 1017 1025 1033 1041 1049 1057; do "$HB" run "$OUT/balance.hb" "$BOOK" =$m =$s =8 $L > "$OUT/balance.$m.$s" 2>&1 & done; wait
done
for f in "$@"; do "$HB" run "$OUT/older.hb" "$BOOK" "$f" "=$(basename "$f")" $L || echo "$f failed"; done > "$OUT/older.log" 2>&1
bad=0
cat "$OUT"/same.[0-9]* | tr -d '\r' | sort > "$OUT/sums"
if cmp -s "$OUT/sums" checks/whole/main.sums; then echo 'Asleep, the same as main at every point.'; else echo 'DIFFERENT from main while asleep'; bad=1; fi
n=$(cat "$OUT"/tangle.[0-9]* | grep -c '^campaigns 8 ') || true
echo "$((n*8)) of 48 mixed campaigns held."; [ "$n" = 6 ] || { tail -n 1 "$OUT"/tangle.[0-9]*; bad=1; }
n=$(cat "$OUT"/balance.*.[0-9]* | grep -cE '^([0-9]+ ){34}$') || true
echo "$n of 24 balance runs ended."; [ "$n" = 24 ] || bad=1
cat "$OUT/older.log"; if grep -q 'failed\|REFUSED' "$OUT/older.log"; then echo 'A ledger did not open.'; bad=1; fi
exit $bad
