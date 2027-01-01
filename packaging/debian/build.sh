#!/bin/sh
# Package the native Linux game without root or an active display.
set -eu
export LC_ALL=C
umask 022
here=$(CDPATH='' cd "$(dirname "$0")" && pwd)
repo=$(dirname "$(dirname "$here")")
exe=${1:-"$repo/build/Cinnabar"}
out=${2:-"$repo/build"}
name=the-cinnabar-sea
version=$(sed -n 's/^Version: //p' "$here/control")
# The release commit time, overridable by the caller.
export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1798786800}

if [ "$#" -gt 2 ] || [ ! -f "$exe" ]; then
    echo "Usage: sh $0 [path/to/Cinnabar [output-directory]]" >&2
    exit 2
fi
if ! readelf -h "$exe" | grep -q 'Machine:.*Advanced Micro Devices X86-64' ||
   ! readelf -d "$exe" | grep -Fq 'Shared library: [libSDL2-2.0.so.0]'; then
    echo 'Expected the Linux amd64 SDL2 build of Cinnabar.' >&2
    exit 2
fi
if command -v desktop-file-validate >/dev/null; then
    desktop-file-validate "$here/$name.desktop"
fi

mkdir -p -- "$out"
work=$(mktemp -d "$out/.cinnabar.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
trap 'exit 1' INT TERM HUP
root=$work/root
doc=$root/usr/share/doc/$name
install -Dm755 "$exe" "$root/usr/lib/$name/Cinnabar"
install -Dm755 "$here/launcher" "$root/usr/bin/$name"
install -Dm644 "$here/$name.desktop" "$root/usr/share/applications/$name.desktop"
install -Dm644 "$here/$name.png" "$root/usr/share/icons/hicolor/64x64/apps/$name.png"
install -d "$doc" "$root/usr/share/man/man6" "$root/DEBIAN"
gzip -n9 < "$here/$name.6" > "$root/usr/share/man/man6/$name.6.gz"
gzip -n9 < "$here/changelog" > "$doc/changelog.Debian.gz"
# Links between repository files become web links in the installed guide.
base=https://github.com/KirtusJ/The-Cinnabar-Sea/blob/v${version%-*}/
sed -E "s@\]\(([^):#]+(#[^)]*)?)\)@](${base}\1)@g" "$repo/PLAY.md" | gzip -n9 > "$doc/PLAY.md.gz"
{
    echo 'The Cinnabar Sea · Courts of Smoke'
    echo 'Source: https://github.com/KirtusJ/The-Cinnabar-Sea'
    echo 'Copyright 2026 Kirtus Justus. All rights reserved for original game content.'
    for file in "$repo/notices/"*.md "$repo/notices/"*.txt "$repo/fonts/"*OFL.txt; do
        printf '\n----- %s -----\n\n' "$(basename "$file")"
        cat "$file"
    done
} > "$doc/copyright"

(cd "$root" && find usr -type f -print0 | sort -z | xargs -0 md5sum) > "$root/DEBIAN/md5sums"
cat "$here/control" > "$root/DEBIAN/control"
printf 'Installed-Size: %s\n' "$(du -sk --apparent-size "$root/usr" | cut -f1)" >> "$root/DEBIAN/control"
# Normalize package timestamps even on filesystems with older input mtimes.
find "$root" -exec touch -d "@$SOURCE_DATE_EPOCH" {} +
file=${name}_${version}_amd64.deb
dpkg-deb --root-owner-group --threads-max=1 -Zxz -z6 --build "$root" "$work/$file"
mv -- "$work/$file" "$out/$file"
(cd "$out" && sha256sum "$file" > "$file.sha256" && cat "$file.sha256")
