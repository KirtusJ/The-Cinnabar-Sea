#!/bin/sh
# From the matching game source root, pass the Humboldt directory and a fresh output path.
# Requires the x86-64 Linux Humboldt executable, GNU binutils and the SDL2 system library.
set -eu
if [ "$#" -ne 2 ]; then echo 'Usage: sh rebuild.sh ../Humboldt ../Below-Linux' >&2; exit 2; fi
H=$(cd "$1" && pwd)
HB=$H/humboldt
mkdir "$2"
B=$(cd "$2" && pwd)
LIMITS="--memory 1000000000 --steps 15000000000"
"$HB" run source/glaze.txt --output "$B/dyes" $LIMITS
"$HB" run source/atlas.txt art/earth.hg art/cities.hg art/pandas.hg "$B/dyes" --read art --output "$B/models" $LIMITS
"$HB" run source/library.txt catalog/basin.txt catalog/spine.txt catalog/tide.txt catalog/accounts.txt --read catalog --output "$B/book"
"$HB" run source/bundle.txt "$B/models" art/compass.bin art/letters.pack "$B/book" --output "$B/game.pack" $LIMITS
printf '%s  %s\n' e0e5ac5b1921a515ec5d74a9c1867d574fa2af1db01783c507fb79ddd2a90ed3 "$B/game.pack" | sha256sum -c -
mkdir -p "$B/src"
cp source/*.txt "$B/src/"
cp engine/fallgate.txt "$B/src/"
"$HB" run source/weave.txt =app --read "$B/src" --output "$B/woven.txt" $LIMITS
"$HB" run source/pressbanks.txt "$B/woven.txt" =source --output "$B/pressed.txt" $LIMITS
"$HB" run source/busiest.txt "$B/pressed.txt" --output "$B/app.txt" $LIMITS
"$HB" make "$B/app.txt" --output "$B/app.hb"
"$HB" code "$B/app.hb" "$B/app.eh"
test "$("$HB" run "$H/src/eh02.hb" "$B/app.eh")" = 1
echo 'Emperor check 1'
# The second program: 256 KiB of its own, started by the game through its gate.
"$HB" run source/weave.txt =fall --read source --output "$B/fall.woven" $LIMITS
"$HB" run source/busiest.txt "$B/fall.woven" --output "$B/fall.txt" $LIMITS
"$HB" make "$B/fall.txt" --output "$B/fall.hb"
"$HB" code "$B/fall.hb" "$B/fall.eh"
test "$("$HB" run "$H/src/eh02.hb" "$B/fall.eh")" = 1
"$HB" run engine/pair.txt "$B/fall.eh" "$B/fall.hb" --output "$B/fall.pair"
"$HB" run engine/archive.txt "$B/app.eh" "$B/app.hb" "$B/game.pack" "$B/fall.pair" --read art --allow programs --output "$B/base.arc" $LIMITS
"$HB" run source/pressbanks.txt "$B/woven.txt" "$B/base.arc" --output "$B/app.arc" $LIMITS
"$HB" run engine/prep.txt "$H/src/gate.s" =gate --output "$B/gate.s"
"$HB" run engine/bindings.txt engine/calls.map =linux --output "$B/bindings.s"
cp "$H/src/linux.s" "$B/"
cd "$B"
as -I . --64 gate.s -o gate.o
ld -z noexecstack -z relro -z now -pie -e _start --dynamic-linker /lib64/ld-linux-x86-64.so.2 gate.o -l:libSDL2-2.0.so.0 -o Cinnabar
sha256sum game.pack app.arc Cinnabar
SDL_VIDEODRIVER=dummy ./Cinnabar --self-test
