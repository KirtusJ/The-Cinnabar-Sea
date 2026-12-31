# Building The Cinnabar Sea

Use a 64-bit x86 Linux desktop with the SDL2 runtime and GNU binutils. The commands below assume the game repository and both tool checkouts are siblings. The small `humboldt` and `helio` executables in those revisions are sufficient. No bootstrap compiler, Blender installation or network access is needed once the checkouts are present.

The executable uses the native [Heliograph desktop gate](https://github.com/KirtusJ/Heliograph/tree/9f23e957115ab62ccad3d6a9b1d0d10e38eb2e33/desktop) and its validated Canary functions. The game's own Humboldt build stages and desktop integration are in `source` and `engine`. The binding generator routes SDL input, texture transfer and fixed-size ledger reads and writes. The program archive embeds the compiled application, the renderer's existing function table, the world and the Red Stair icon. The stock runtime gate comes from Humboldt. The assembler and linker package that gate, with no hand-written native game code.

## Checkouts

Start beside your game checkout. These pin the two upstream tools. Change into your game directory for the rest of this page.

~~~sh
git clone https://github.com/KirtusJ/Humboldt.git
git -C Humboldt checkout --detach 32e42db79d6a222f8ee434e8cf417022855d6b6c
git clone https://github.com/KirtusJ/Heliograph.git
git -C Heliograph checkout --detach 9f23e957115ab62ccad3d6a9b1d0d10e38eb2e33
chmod +x Humboldt/humboldt Heliograph/bin/helio
cd Panda-Universalis
~~~

## Native assembly and check

On Debian 12 the relevant packages are `binutils` and `libsdl2-2.0-0`. Use a new build directory to distinguish fresh outputs. The test overwrites only `build/cinnabar-selftest.sav`.

~~~sh
set -eu
H=../Humboldt
HB=$H/humboldt
HEL=../Heliograph/bin/helio
B=build
mkdir -p "$B"
LIMITS="--memory 1000000000 --steps 15000000000"

"$HB" run source/glaze.txt --output "$B/dyes" $LIMITS
"$HB" run source/atlas.txt art/earth.hg art/cities.hg art/pandas.hg "$B/dyes" --output "$B/models" $LIMITS
"$HB" run source/library.txt catalog/basin.txt catalog/spine.txt catalog/tide.txt catalog/accounts.txt --output "$B/book"
"$HB" run source/bundle.txt "$B/models" art/compass.bin art/letters.pack "$B/book" --output "$B/game.pack" $LIMITS

"$HB" run source/weave.txt =app --read source --output "$B/app.txt"
"$HB" make "$B/app.txt" --output "$B/app.hb"
"$HB" code "$B/app.hb" "$B/app.eh"
test "$("$HB" run "$H/src/eh02.hb" "$B/app.eh")" = 1
"$HB" run engine/archive.txt "$HEL" "$B/app.eh" "$B/app.hb" "$B/game.pack" --read art --allow programs --output "$B/app.arc" $LIMITS
"$HB" run engine/prep.txt "$H/src/gate.s" =gate --output "$B/gate.s"
"$HB" run engine/bindings.txt engine/calls.map =linux --output "$B/bindings.s"
cp "$H/src/linux.s" "$B/"
(
    cd "$B"
    as -I . --64 gate.s -o gate.o
    ld -z noexecstack -z relro -z now -pie -e _start --dynamic-linker /lib64/ld-linux-x86-64.so.2 gate.o -l:libSDL2-2.0.so.0 -o Cinnabar
    SDL_VIDEODRIVER=dummy ./Cinnabar --self-test
)
~~~

Run `cd build` then `./Cinnabar` in a desktop session. Saves follow the working directory. The released archive includes the complete embedded application. Copying the executable and notices is sufficient for play on a compatible machine.

## Exercising the model

From the game directory, with the values of `HB`, `HEL` and `B` above, try the following.

~~~sh
"$HB" run source/weave.txt =census --read source --output "$B/census.txt"
"$HB" run "$B/census.txt" "$B/book" =1 =1 =3 --steps 40000000000 --memory 900000000
"$HB" run source/weave.txt =playmariner --read source --output "$B/mariner.txt"
"$HEL" run "$B/mariner.txt" "$B/game.pack" =200 =2 --allow functions --steps 90000000000 --memory 1000000000
"$HB" run source/weave.txt =capture --read source --output "$B/capture.txt"
"$HEL" run "$B/capture.txt" "$B/game.pack" =0 --allow functions --output "$B/opening.bmp" $LIMITS
~~~

`weave` walks the Humboldt `use` declarations and pools literal text before translation. Use it for the complete application, UI exercises and census. The handbook inside [checks](checks/Board.md) explains the numeric Lattice records. Workbench paths in earlier test notes refer to a parent folder containing `game` (this repository), `work` (the build outputs) and `tool` (the pinned tools).

## Artist's workshop

The three editable Blender scenes are under [art](art). Their names match three `.hg` runtime streams. Humboldt wrote the original geometry, with a common integer sine table and material names. For the native Blender pass we used the Wavefront interface in Blender 4.5.9 LTS, triangulated faces, checked outward normals on solid parts and exported named geometry. The planet has open sheets and water lines. Preserve orientation, names, material groups and gallery offsets on export. The conversion expects ordinary OBJ text with positive indices. A different tessellation or export order can change pixel coverage.

To inspect the original control meshes in a new work folder, keep the material tables beside the OBJ files.

~~~sh
cp art/*.mtl build/
"$HB" run source/clay.txt art/compass.bin --output build/earth.obj $LIMITS
"$HB" run art/cities.txt art/compass.bin --output build/cities.obj $LIMITS
"$HB" run art/pandas.txt art/compass.bin --output build/pandas.obj $LIMITS
~~~

After a fresh Blender export, `"$HB" run source/kiln.txt build/pandas-out.obj --output build/pandas.hg --steps 90000000000 --memory 1000000000` repacks the figures. Use the corresponding names for the other two scenes. Use those streams in the atlas command to try an edit. `art/gallery.txt` clears local file-browser paths from uncompressed studio scenes. It has no role in the runtime.

The font baker and jacket are also Humboldt. The full-size plates in the repository are lossless PNG encodings of these frames. To reproduce the artwork as bitmaps, run the following.

~~~sh
"$HB" run source/typebake.txt fonts/Lato-Bold.ttf fonts/Cinzel.ttf --output build/letters.pack $LIMITS
"$HB" run source/typebake.txt fonts/Lato-Bold.ttf fonts/Cinzel.ttf =front --output build/front.type $LIMITS
"$HB" run source/weave.txt =front --read source --output build/front.txt
"$HEL" run build/front.txt build/game.pack build/front.type --allow functions --output build/cover.bmp $LIMITS
"$HEL" run build/front.txt build/game.pack build/front.type =3 --allow functions --output build/charts.bmp $LIMITS
~~~

The [register of courts](docs/Courts.md) and all fifteen matching strips use `source/directory.txt`. Link and run it just like `capture`, without a numeric argument for the Markdown register and with `=0` through `=14` for the four-age portraits of each house.

See also [model construction](art/panda-notes.md), [architecture](art/city-notes.md), [tool references](docs/Technical.md) and [notices](notices/Game.md).
