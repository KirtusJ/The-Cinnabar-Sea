# The Ash Interregnum on Windows x64

> **A record of the separate Ash edition**, made before it shared a throne with The Water Sits Down. That edition is kept in [timelines/ash](../../timelines/ash/README.md), and its hashes belong to it. The same commands build the joined game from this folder. [Trials of the joined game](../TheFall.md)

These instructions build the portable game from the expansion source. The starting point was [The Whole Sea at 8b6326d](https://github.com/KirtusJ/The-Cinnabar-Sea/tree/8b6326dc4c478f7d8fb0ea38c44db426832997f4). Checking out that revision alone gives you the earlier game.

## Build and open a court

Use a Windows desktop, PowerShell 7.2 or later and [Humboldt 0.6.0 at 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c). Keep the Humboldt executable and its matching `src` tree together. The example puts that directory beside the game checkout. Start in the game root. Use a new output name for each run.

~~~powershell
$ErrorActionPreference = 'Stop'
$hb = (Resolve-Path ../Humboldt).Path
$out = Join-Path (Split-Path -Parent $PWD.Path) Ash-Windows
./windows/build.ps1 -Humboldt $hb -Out $out
./windows/verify.ps1 -Folder "$out/Play" -Scratch "$out/Smoke"
~~~

Open **Play/The Cinnabar Sea.exe** from a writable location. Keep the accompanying files with it. The executable carries the game data. It stores campaign ledgers beside itself. Back up older saves and try imports on copies in an isolated folder. The expansion retains the 57,344-byte `SEA684.G` sheet. Earlier readers have no interpretation for an absent throne or the new registers.

For a quick visual check, press **X** on the title screen. Choose a house, then **2** for The Last Witness. Look for the pearl collar on a paying court. Open **J** for the Five Roads or **I** for the cabinet. In the Ash register, **T** shows the moving weather front. At the ordinary title screen **J** still opens the whale trials.

## Check the portable build

[verify.ps1](../../windows/verify.ps1) reads the digest from `Play/SHA256SUMS.txt` and exercises a copy under a path containing spaces and Unicode characters. It checks a campaign and a completed save, rejection of a changed and a truncated ledger (exit 12), a locked destination (exit 13), the retained file and the title image. A successful run prints **Verified EXE**, **Final ledger** and **Opening BMP**, leaving `Smoke/preview.bmp`. A preview process exit of zero alone only means that the game wrote a frame.

The following values identify the measured Windows **play** build. The diagnostic build has its own executable and labels.

| Output | SHA-256 |
| --- | --- |
| `Play/The Cinnabar Sea.exe` | `014414508F6C98BF67CBE332F267C5278A33358A04A5720F7B43663E5CACD812` |
| `game.pack` | `C46D212C687117673D7E6A50D1F8704CC7D43B10D8EAB4FB70B05B285BE525EC` |
| Label sequence | `8AD9CF08B5DEC1E3FFFAB009BCEA9964EB1472CDF3E0D020D919C8859A282685` |
| `Cinnabar-check.sav` after the campaign | `2841CC24DA7C5E06105117A2F6EF1FD8F9780592E4940DB993CB8498E60EEF54` |
| `Smoke/preview.bmp` | `993CCAE2F4913BF3B99E3C88FB74269A57D227571F698649201A68C912F2C79F` |

The game pack and 57,344-byte campaign ledger matched the [Linux build](linux.md) byte for byte. To test an import, add `-GuestLedger path/to/cinnabar-selftest.sav` to the verification command with a fresh scratch path. This reads a copy of the ledger and checks that loading it leaves its contents unchanged.

The `Smoke` folder also contains a deliberately truncated `Cinnabar-1.sav`. Leave that test file out of your playing directory.

With Python 3.9 or later, run the [label audit](../ninth/check_labels.py) against the full output directory with assertions enabled.

~~~powershell
python -B checks/ninth/check_labels.py $out
if ($LASTEXITCODE) { throw 'Label comparison failed' }
~~~

The measured program used 311,322 static HB03 bytes. All 3,681 lookups reproduced the woven text byte for byte. The archive carried 3,129 strings in 196 banks. The largest bank occupied 5,323 bytes.

## Exercise the new interface

The build script selects one automation module per image. [ashproof.txt](../../windows/ashproof.txt) adds the `--ash-*` commands. Run those commands only on the image built with **-Suite ash**. An unrecognized switch can start a normal game.

~~~powershell
$diag = Join-Path (Split-Path -Parent $out) Ash-Diagnostic
./windows/build.ps1 -Humboldt $hb -Out $diag -Suite ash
python -B checks/ninth/check_labels.py $diag
if ($LASTEXITCODE) { throw 'Diagnostic labels failed' }

$exe = Join-Path $diag 'Play/The Cinnabar Sea.exe'
foreach ($name in 'test','menu','tides','prize','abiding') {
    $suffix = if ($name -eq 'test') { 'log' } else { 'bmp' }
    $file = Join-Path $diag "$name.$suffix"
    $err = Join-Path $diag "$name.err"
    $proc = Start-Process -FilePath $exe -WorkingDirectory $diag -ArgumentList "--ash-$name" `
        -WindowStyle Hidden -RedirectStandardOutput $file -RedirectStandardError $err -PassThru -Wait
    if ($proc.ExitCode -ne 0) { throw "Inspect $err" }
    if ($name -eq 'test') {
        $lines = Get-Content -LiteralPath $file
        $lines
        if (@($lines -match '^PASS ').Count -ne 7) { throw "Incomplete test log $file" }
    }
    elseif ((Get-Item -LiteralPath $file).Length -ne 8294454) { throw "Incomplete frame $file" }
}
~~~

The test sends Win32 input, compares the six order keys against legal orders on cloned games, reads past replies, changes a street custom and checks its cooldown. It returns from winter 883 to the verdict. A second run inside that test uses [the scripted siege](../../source/ashraid.txt) and checks the three chimes, confirmation of the First Hour, returned land and ended wars. The [recorded diagnostic](win-desk.txt) has seven PASS lines. The screen modes write binary 1920 × 1080 BMPs to standard output. Capturing the process stream directly preserves their bytes.

Other frame names include `vacancy`, `robes`, `map`, `teeth`, `reply`, `seals`, `roads`, `banquet`, `echo`, `hour` and `afterwake`. The diagnostic uses the ordinary campaign logic with controlled openings and inputs. The [globe checks](weather.md), [atlas checks](atlas.md) and [Five Roads checks](win-roads.txt) used separate development harnesses. These results do not estimate how frequently Nacre will arrive in an ordinary campaign.

For simulation coverage see [the census](census.md), [Twin Rafts](rafts.md) and [the relic driver](ordeal.py). The census uses the cabinet, regional weather and travelling seat. Its policies leave the optional Five Roads and bell untouched. To reproduce three demonstration ledgers and the 45 challenge runs, use a dedicated output folder. The driver writes `Cinnabar-1.sav` through `Cinnabar-3.sav`.

~~~powershell
python -B checks/ash/ordeal.py --hb "$hb/humboldt.exe" --book "$out/book" "$out/Challenge"
if ($LASTEXITCODE) { throw 'Challenge comparison failed' }
~~~

## How the desktop image fits

1. [build.ps1](../../windows/build.ps1) assembles models, dyes, type and the game book. [library.txt](../../source/library.txt) appends the [30 witness stories](../../catalog/ash.txt) and [The Last Census](../../catalog/ash.bgra). The build checks the pack digest before linking.
2. [weave.txt](../../source/weave.txt) follows the native entry point. [pressbanks.txt](../../source/pressbanks.txt) replaces text spans with indexed reads. [busiest.txt](../../source/busiest.txt) removes unreachable functions, puts frequent calls first and packs constant coordinates.
3. [ashbuild.ps1](../../engine/ashbuild.ps1) verifies the input versions of `make.hn` and `x64.hn`. [ashprofile.txt](../../engine/ashprofile.txt) produces two local stages, `ashmake.hn` and `ashcode.hn`, in the output directory. They raise the linked application ceiling from 256 to 384 KiB, emit HB03 without trailing source notes and translate it with the desktop setup. The installed Humboldt files, runtime cell limit and Emperor receiver stay unchanged. The receiver must return 1 for `app.eh`.
4. The second press uses the same `woven.txt` to append the labels to the seven-part desktop archive. At 16 strings per bank, 249 available banks give 3,984 indexed strings. Repeated references can share an index. Each bank including its offset table must fit in 65,535 bytes. The label audit permits the larger static size only for desktop outputs with both generated profile markers.
5. The Windows gate, bindings, icons and archive go into the final PE. The assembler comes from Humboldt. The build leaves intermediate files under `$out` to make comparisons possible. Compare `game.pack`, the label output and the executable separately when investigating a mismatch.

## Rebuild the optional artwork

The supplied 690 × 412 plate uses opaque top-down BGRA and occupies 1,137,120 bytes. Its SHA-256 is `7578F1F57B2F72943236644F07E70C01B9D05E788C44B8249EF9377B00FFAA27`. Building the game uses those pixels directly.

To render the original scene, run [last_census.py](../../art/ash/last_census.py) with Blender 4.5 LTS in an empty directory. The [artwork receipt](plate.json) records the native pixels and model. The production plate used Cycles in 4.5.18 LTS with ten samples. With Blender on the path, run the following from the game root.

~~~powershell
$script = (Resolve-Path ./art/ash/last_census.py).Path
$studio = New-Item -ItemType Directory -Path "$out/Studio"
Push-Location $studio.FullName
try {
    blender --background --factory-startup --python-exit-code 1 --python $script
    if ($LASTEXITCODE) { throw 'Blender failed' }
} finally {
    Pop-Location
}
~~~

The generator produces `LastCensus.blend`, a 1380 × 824 PNG, the smaller `ash.png` and `ash.bgra`. Color and denoising can vary by Blender version and hardware. Keep the checked-in plate when reproducing the pack digest.

To include the Ash desk test in **windows/verify.ps1**, add **-Ash** followed by the **Play** directory from a separate **-Suite ash** build. The [full run](win-complete.txt) also passed the post, mouth, table and guest-ledger arguments.

## Scope

The [Linux build](linux.md) has its own platform steps. This Windows procedure covers a portable x64 build. Existing MSI, Debian and Tailorbird package instructions and the [v1.4.0 results](https://github.com/KirtusJ/The-Cinnabar-Sea/blob/8b6326dc4c478f7d8fb0ea38c44db426832997f4/checks/Release140.md) describe earlier builds. Those artifacts do not include the Ash expansion. No new installer or guest image is established by these desktop checks.
