# Building The Cinnabar Sea

This is the source of **v1.5.0**, with [both ways the Empire can end](docs/TheFall.md). The [packages](docs/Releases.md) are built from it.

## The short way

You need PowerShell 7.2 or later on Windows, and [Humboldt at 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c) in a folder beside this one.

~~~powershell
git clone https://github.com/KirtusJ/Humboldt.git ../Humboldt
git -C ../Humboldt checkout --detach 32e42db79d6a222f8ee434e8cf417022855d6b6c
./windows/build.ps1 -Humboldt ../Humboldt -Out ../Sea
~~~

Open **The Cinnabar Sea.exe** in `../Sea/Play`. It keeps its saves beside itself, so copy the folder somewhere you can write. The examples are under `Examples` and do not touch your slots. For Linux see [below](#native-assembly-and-check), for Tailorbird OS [the guest build](tailorbird/README.md#build-from-source).

## Two programs in one file

One Humboldt program holds at most 262,144 bytes. The joined game is longer, so it uses two means at once.

- The main program is compiled with larger tables, up to 384 KiB. [ashbuild.ps1](engine/ashbuild.ps1) makes them from pinned copies of Humboldt's own two compilers. The installed Humboldt is not changed.
- **The Water Sits Down** is a second program of ordinary size, [fall.txt](source/fall.txt). The game starts it through [fallgate.txt](engine/fallgate.txt).

Both are checked by Humboldt's original receiver before they are linked. Tailorbird OS keeps the ordinary limit, so there the game is [three programs](design/Two-falls.md#the-programs).

## The Common Table

The source includes all seven packs. The book contains ten 690 by 412 plates of the whale and the dragons, eight 600 by 400 postal illustrations and fifteen 128 by 128 inventory plates. Use the same Humboldt checkout as below. Run in PowerShell 7 from this source root.

~~~powershell
./windows/build.ps1 -Humboldt ../Humboldt -Out ../Common
./windows/verify.ps1 -Folder ../Common/Play -Scratch ../Smoke
~~~

**source/busiest.txt** puts the functions that are called most at the front, where a call is shorter. It also leaves out functions that nothing calls and packs pens and rectangles whose numbers are fixed. The rules stay the same, [which was checked](checks/Whole.md). The Windows harness has separate diagnostic builds. These use the same gameplay, book, renderer and Win32 input. Only the automated drives and frame recording switches differ. The default portable build includes the normal game, save checker, preview and campaign test. Use the indicated builds for the additional switches.

~~~powershell
foreach($s in 'table','post','mouth','fall','ash'){
    ./windows/build.ps1 -Humboldt ../Humboldt -Out "../Check-$s" -Suite $s
}
./windows/verify.ps1 -Folder ../Common/Play -Scratch ../AllChecks -Post ../Check-post/Play -Mouth ../Check-mouth/Play -Table ../Check-table/Play -Ash ../Check-ash/Play
./checks/people/check.ps1 -Book ../Common/book -Out ../Families
./checks/people/examples.ps1 -Book ../Common/book -Out ../Families
python -B checks/people/verify.py ../Families
./checks/pocket/run.ps1 -Book ../Common/book -Out ../Market
python -B checks/pocket/verify.py ../Market
./checks/pocket/items.ps1 -Book ../Common/book -Out "$PWD/../Objects"
python -B docs/table/campaigns.py ../Families ../Objects
~~~

For Linux run **sh checks/below/linux.sh ../Humboldt ../Common-Linux** with the native x86-64 Linux toolchain. For Tailorbird follow [the guest build](tailorbird/README.md). See [the Blender scene](art/kitchen/NightKitchen.md), [object sources](art/objects/README.md) and [album](docs/table/README.md) to rebuild the optional art and companions.

Choose a target for **Courts of Smoke**. The ports share the simulation, art and campaign data. Each desktop supplies its own window, input and file handling.

| Target | Instructions |
| --- | --- |
| Linux x86-64 | [Build and test the SDL2 executable](#native-assembly-and-check) · [Package for Debian](packaging/debian/README.md#build-the-package) |
| Windows x64 | [Build and verify the native executable](DesktopPorts.md#reproduce) · [Package the MSI](packaging/windows/README.md) |
| Tailorbird OS | [Build and boot the dedicated VM](tailorbird/README.md#build-from-source) |

## The Empire Below

The four postal openings ship together. Follow [the build steps above](#the-common-table) for the desired platform. The updated game book includes the correspondence, the household stories and all eight postal plates. The native game pack of v1.5.0 has SHA-256 **6DFC9F56269757C27F72DE20DF4C04E99312D8BDD381592BDF0341D2C8334763**. v1.4.0 had 036E666ACDA9E05824568E78F6D6D60739D7C2FDB47D14C80A8BEE47AAE4EAAE.

For [gameplay](docs/EmpireBelow.md) press **U** at the title. Run the [matched campaign checks](checks/below/README.md) to compare ruler policies and the [census checks](checks/Below.md) for all four hearings. Original game assets for the new post are part of this source snapshot. Blender is only needed to rerender them.

## The Ninth Mouth

The [chapter catalogue](docs/Ninth.md) and [rules](design/Ninth.md) describe what changed since v1.3.0. Use a fresh build directory. With PowerShell 7.2+ and [Humboldt 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c) in a sibling directory, build and verify the Windows x64 game from this checkout.

~~~powershell
./windows/build.ps1 -Humboldt ../Humboldt -Out ../Ninth-Windows
./windows/verify.ps1 -Folder ../Ninth-Windows/Play -Scratch ../Ninth-proof
~~~

Open **The Cinnabar Sea.exe** in the new Play folder. Press **J**, then **2**. [Windows checks and simulation trials](checks/NinthTrials.md) cover the succession puzzle, campaign saves and replay. The Linux recipe below embeds the same label banks. The [Tailorbird adapter](tailorbird/README.md#build-from-source) uses the guest's own system files. The [MSI](packaging/windows/README.md) and [Debian](packaging/debian/README.md) packages wrap these same executables.

### Older tools

Some of the original standalone development tools, including the ones importing the full interface, exceed the bytecode limit if run directly after weaving. Once you have built the book, add the following steps between weaving and running the tool. Replace the example name and use the tool's regular arguments after the program. Give each tool its own matching directory of strings.

~~~sh
HB=../Humboldt/humboldt
B=build
LIMITS="--memory 1000000000 --steps 15000000000"
t=playkilns
mkdir -p "$B/$t.data"
"$HB" run source/weave.txt "=$t" --read source --output "$B/$t.woven" $LIMITS
"$HB" run source/pressbanks.txt "$B/$t.woven" =bench --output "$B/$t.pressed" $LIMITS
"$HB" run source/busiest.txt "$B/$t.pressed" --output "$B/$t.txt" $LIMITS
"$HB" run source/pressbanks.txt "$B/$t.woven" =words --output "$B/$t.data/Ninth.words" $LIMITS
"$HB" run "$B/$t.txt" "$B/book" --read "$B/$t.data" --allow functions $LIMITS
~~~

Use the original Heliograph command for tools that draw a screen, adding the same read directory. The four new simulation test programs work directly after weaving. The game embeds all strings.

## Linux prerequisites

Use 64-bit x86 Linux with GNU binutils and SDL2. The Debian 12 packages are `binutils` and `libsdl2-2.0-0`. Start beside your game checkout. The normal build uses the checked renderer table and the Humboldt receiver. The optional steps later on rebuild that table and enable the studio tools. No editor or network access is needed at runtime.

~~~sh
git clone https://github.com/KirtusJ/Humboldt.git
git -C Humboldt checkout --detach 32e42db79d6a222f8ee434e8cf417022855d6b6c
chmod +x Humboldt/humboldt
cd The-Cinnabar-Sea
~~~

## Native assembly and check

One script does the whole Linux build. Give it the Humboldt checkout and a folder that does not exist yet.

~~~sh
sh checks/below/linux.sh ../Humboldt build
cd build
./Cinnabar
~~~

It makes the art and the book and checks their digest. It compiles [two programs](#two-programs-in-one-file), has both checked, links them with `as` and `ld` and runs `--self-test` with SDL's dummy video driver. The test writes only `cinnabar-selftest.sav` in the new folder. All game code is Humboldt. The renderer extends [Heliograph](https://github.com/KirtusJ/Heliograph/tree/9f23e957115ab62ccad3d6a9b1d0d10e38eb2e33) in Canary. Humboldt generates the bindings for its desktop gate, and the assembler and linker package that upstream gate. There is no custom assembly game logic.

A writable working directory holds your saves. On a 1920 × 1080 display, `./Cinnabar --camera-test` runs two timed zoom and pan sweeps. `./Cinnabar --wheel-test` injects changing pointer positions and wheel reversals through SDL. Run them in separate processes. Both finish without saving a campaign.

## Rebuilding the Heliograph extension

The stock Heliograph command lacks the optics and compositing functions needed by this game. [Upstream build notes](https://github.com/KirtusJ/Heliograph/blob/9f23e957115ab62ccad3d6a9b1d0d10e38eb2e33/BUILD.md) give the renderer and compiler lineage. The renderer sources, checked module, table extractor and SDL adapters are all in [engine](engine). Run from the game root, after the Linux build above into `build`. Set `H=../Humboldt`, `HB=$H/humboldt` and `B=build` first.

~~~sh
git clone --branch compiled https://github.com/KirtusJ/Canary ../Canary
git -C ../Canary checkout --detach 40454ed08d8c0da3f647e7894f0ff05c27acad36
BASE=$(pwd)
C="$BASE/$B/canary"
HBASE=$(realpath "$H")
(
    cd ../Canary
    "$HBASE/humboldt" run tools/build.txt --read . --allow programs --allow log --output "$BASE/$B/canary.arc"
    "$HBASE/humboldt" run "$HBASE/src/build.hb" "$BASE/$B/canary.arc" --read "$HBASE/src" --allow programs --output "$C" --executable
)
HEL="$B/helio"
"$C" make engine/render.txt engine/lens.txt -o "$B/render.canary"
"$C" check "$B/render.canary"
"$C" humboldt "$B/render.canary" "$HB" -o "$HEL"
chmod +x "$HEL"
"$HB" run engine/table.txt "$HEL" --output "$B/render.table"
cmp engine/render.canary "$B/render.canary"
cmp art/render.table "$B/render.table"
~~~

The archive embeds the function table alone. The bound command is a studio tool. Follow the [technical notes](docs/Technical.md) and [desktop measurements](checks/FrameTime.md) for the projection, input mapping and transfer paths.

## Exercising the model

Tools that take in the full interface, such as `capture`, need the steps under [older tools](#older-tools) first. The same goes for the tools further down this page.

~~~sh
"$HB" run source/weave.txt =census --read source --output "$B/census.txt"
"$HB" run "$B/census.txt" "$B/book" =1 =1 =3 --steps 80000000000 --memory 900000000
"$HB" run source/weave.txt =playcompanies --read source --output "$B/companies.txt"
"$HB" run "$B/companies.txt" "$B/book" =1 =512 --steps 115000000000 --memory 1000000000
"$HB" run source/weave.txt =capture --read source --output "$B/capture.txt"
"$HEL" run "$B/capture.txt" "$B/game.pack" =0 --allow functions --output "$B/opening.bmp" $LIMITS
"$HEL" run "$B/capture.txt" "$B/game.pack" =8 =1,301,131,1036,126,315,31,600,301,1032,31,600,1042,1100 =1420 --allow functions --output "$B/battle.bmp" $LIMITS
~~~

`weave` walks Humboldt use declarations and pools literal text. Use it for all complete application, UI and census builds. See the [board](checks/Board.md), [petitions](checks/PetitionTrials.md), [UI checks](checks/MapTrials.md), [Lean and Splendida claims](proof/README.md) and [battle reports](design/Armies.md). To check save migration, weave `migrate` and run with the current book, a pending First Edition save and a completed First Edition save in that order.

## Banners at Supper trials

Use the same variables, linked Heliograph command and game pack from the assembly steps. Run from the repository root. The observer covers all 200 years. Mode 1 includes the fixed trials. Mode 2 adds the scripted player to those trials in place of the observer.

~~~sh
"$HB" run source/weave.txt =fronttests --read source --output "$B/fronttests.txt"
"$HB" run "$B/fronttests.txt" "$B/book" =1 =256 =1 --memory 1000000000 --steps 115000000000
"$HB" run "$B/fronttests.txt" "$B/book" =1 =120 =2 --memory 1000000000 --steps 115000000000
for t in playhall playcourt playbanquet playlens
do
    "$HB" run source/weave.txt "=$t" --read source --output "$B/$t.txt"
    "$HEL" run "$B/$t.txt" "$B/game.pack" --allow time --allow functions --memory 1000000000 --steps 60000000000
done
"$HEL" run "$B/playlens.txt" "$B/game.pack" =anchor --allow time --allow functions --memory 1000000000 --steps 60000000000
"$HEL" run "$B/playlens.txt" "$B/game.pack" =wheel =4 --allow time --allow functions --memory 1000000000 --steps 60000000000
"$HEL" run "$B/playlens.txt" "$B/game.pack" =rough =1 --allow time --allow functions --memory 1000000000 --steps 60000000000
"$HEL" run "$B/playlens.txt" "$B/game.pack" =8 =50 --allow time --allow functions --memory 1000000000 --steps 60000000000
~~~

For the last command substitute any seat from 0 through 14 for 8. Use [the trial report](checks/SupperReview.md) to interpret the outputs. Use the installed binary's camera and wheel tests for frame times.

## Artist's workshop

The four editable Blender scenes are under [art](art). Their names match four `.hg` runtime streams. Humboldt wrote the original geometry, with a common integer sine table and material names. For the native Blender pass we used the Wavefront interface in Blender 4.5.9 LTS, and 5.3.1 for the present planet, triangulated faces, checked outward normals on solid parts and exported named geometry. The planet has open sheets and water lines. Preserve orientation, names, material groups and gallery offsets on export. The conversion expects ordinary OBJ text with positive indices. A different tessellation or export order can change pixel coverage.

To inspect the original control meshes in a new work folder, keep the material tables beside the OBJ files.

~~~sh
cp art/*.mtl build/
"$HB" run source/clay.txt art/compass.bin --output build/earth.obj $LIMITS
"$HB" run art/cities.txt art/compass.bin --output build/cities.obj $LIMITS
"$HB" run art/pandas.txt art/compass.bin --output build/pandas.obj $LIMITS
"$HB" run art/people.txt art/compass.bin --output build/residents.obj $LIMITS
~~~

After a fresh Blender export, `"$HB" run source/kiln.txt build/pandas-out.obj --output build/pandas.hg --steps 90000000000 --memory 1000000000` repacks the figures. Use the corresponding names for the other three scenes. The atlas reads residents.hg from its read folder. To try an edited stream point --read to your new art folder. `art/gallery.txt` clears local file-browser paths from uncompressed studio scenes. It has no role in the runtime.

The font baker and jacket are also Humboldt. The archive also holds historical plates from the First Edition. The full-size plates in the repository are lossless PNG encodings of these frames. To reproduce the artwork as bitmaps, run the following.

~~~sh
"$HB" run source/typebake.txt fonts/Lato-Bold.ttf fonts/Cinzel.ttf --output build/letters.pack $LIMITS
"$HB" run source/typebake.txt fonts/Lato-Bold.ttf fonts/Cinzel.ttf =front --output build/front.type $LIMITS
"$HB" run source/weave.txt =front --read source --output build/front.txt
"$HEL" run build/front.txt build/game.pack build/front.type --allow functions --output build/cover.bmp $LIMITS
"$HEL" run build/front.txt build/game.pack build/front.type =3 --allow functions --output build/charts.bmp $LIMITS
~~~

The [register of courts](docs/Courts.md) and all fifteen matching strips use `source/directory.txt`. Link and run it just like `capture`, without a numeric argument for the Markdown register and with `=0` through `=14` for the four-age portraits of each house.

See also [model construction](art/panda-notes.md), [architecture](art/city-notes.md), [tool references](docs/Technical.md) and [notices](notices/Game.md).

## Courts of Smoke campaign checks

The Linux commands above build the candidate. Studio trials consume either the compiled `book` for campaign state or the complete `game.pack` for painted controls. From the root with the paths above, use a larger instruction budget for long campaigns. The clock in `source/playclock.txt` has its own main and is absent from the player executable.

~~~sh
set -eu
for t in playpacts playatlas playiro playcues playtreaty playquays playclink checkmature playboating soundings playtempo playpalace
do
    "$HB" run source/weave.txt "=$t" --read source --output "$B/$t.txt" $LIMITS
done
TRIAL="--allow functions --allow time --memory 900000000 --steps 115000000000"
for t in playpacts playquays playclink checkmature
do
    "$HEL" run "$B/$t.txt" "$B/book" $TRIAL
done
for t in playatlas playiro playcues playtreaty
do
    "$HEL" run "$B/$t.txt" "$B/game.pack" $TRIAL
done
"$HEL" run "$B/playboating.txt" "$B/book" =1 =1 =9 $TRIAL
"$HEL" run "$B/playiro.txt" "$B/game.pack" =3 $TRIAL --output "$B/terms.bmp"
"$HEL" run "$B/soundings.txt" "$B/book" =1 =40 =0 $TRIAL
for m in 1 5 6
do
    "$HEL" run "$B/soundings.txt" "$B/book" =1 =30 "=$m" $TRIAL
done
for m in 5 6
do
    "$HEL" run "$B/playtempo.txt" "$B/book" =1 =30 "=$m" $TRIAL
done
for m in 0 1 2
do
    "$HEL" run "$B/playpalace.txt" "$B/book" =1 =30 "=$m" $TRIAL
done
~~~

The illustrated `playiro` invocation is a synthetic fixture. Omit its numeric argument for the assertions. `playpacts` reconstructs the Sen approach to Nine Bins with a stationary third party. These checks require no private player save. The older Neon import tests used the supplied Iro and Kha saves, which are outside the repository.

For a measured clock run, use a separate build folder and substitute `=playclock` for `=app` in the native weave step only. Keep the output filenames and game data the same. Run from an empty writable directory with `SDL_VIDEODRIVER=dummy`. With no option this exercises one winter at each speed. `--continuous` plays an unpaused campaign, sampling all four rates. `--rush` inserts explicit reading and decision budgets. `--resume` takes the test's Orun autosave in slot zero. A complete run saves its final state to `cinnabar-selftest.sav`. Do not use a player's folder. See [the review](checks/SmokeReview.md) for interpretation.
