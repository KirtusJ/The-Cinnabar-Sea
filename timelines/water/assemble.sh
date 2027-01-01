#!/bin/sh
# Copies the game from this checkout into a new folder and lays The Water Sits Down over it.
# Nothing in the checkout changes. sh timelines/water/assemble.sh ../Water
set -eu
if [ "$#" -ne 1 ]; then echo 'Usage: sh timelines/water/assemble.sh ../Water' >&2; exit 2; fi
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../.." && pwd)
if [ -e "$1" ]; then echo 'Use a new output folder.' >&2; exit 2; fi
mkdir "$1"
dest=$(cd "$1" && pwd)
case $dest/ in "$root"/*) rmdir "$dest"; echo 'Choose a folder outside the checkout.' >&2; exit 2;; esac
# The expansion replaces these files of the game, so they have to be the ones it was made from.
(cd "$root" && sha256sum -c --quiet "$here/main.sha256") || { rmdir "$dest"; echo 'The game has changed since this expansion was made. Bring the named files in files/ up to date first.' >&2; exit 1; }
(cd "$root" && tar cf - --exclude=./.git --exclude=./timelines .) | (cd "$dest" && tar xf -)
cp -R "$here/files/." "$dest/"
echo "The game with The Water Sits Down is in $dest"
