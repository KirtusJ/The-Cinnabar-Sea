# Checking The Ninth Mouth

[Chapter catalogue](../docs/Ninth.md) · [Rules](../design/Ninth.md) · [Campaign tables](ninth/TrialNotes.md) · [Lattice record](Board.md#the-ninth-mouth)

**Source build on main.** The pack was integrated against [04b76ca](https://github.com/KirtusJ/The-Cinnabar-Sea/tree/04b76ca5a2e0fc931be5a5f9c7bfb00b4f146fa5). Run the examples from the game root in PowerShell 7.2 or later with [Humboldt 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c). Use new build and trial directories.

## Windows desktop

~~~powershell
$h="$HOME/Humboldt"
& ./windows/build.ps1 -Humboldt $h -Out ../native
& ./windows/build.ps1 -Humboldt $h -Out ../wake-tests -Suite mouth
& ./windows/verify.ps1 -Folder ../native/Play -Scratch ../proof -Mouth ../wake-tests/Play
~~~

The verifier runs the executable in a disposable Unicode directory. The two pack checks exercise a full first wake, duplicate refusal, flag changes, disk restore, a real chapter click, five final bells, restart confirmation, five seals, district comparison and a historical map visit. The original 200-winter run checks GDI, input, resize, saving, reopening, damaged copies and a locked output. Optional **-GuestLedger** accepts an absolute path to a generated campaign such as J2.sav below. The normal game saves next to the executable. Run test commands on disposable builds only.

## Simulation

~~~powershell
$hb="$h/humboldt.exe"
$d=(New-Item -ItemType Directory -Path ../trials).FullName
$limits=@('--allow','functions','--memory','900000000','--steps','180000000000')
& $hb run source/library.txt catalog/basin.txt catalog/spine.txt catalog/tide.txt catalog/accounts.txt --read catalog --output "$d/book"
foreach($t in 'playninth','playtrials','seaappeal','ninthvoyage'){
    & $hb run source/weave.txt "=$t" --read source --output "$d/$t.txt"
    & $hb make "$d/$t.txt" --output "$d/$t.hb"
}
& $hb run "$d/playninth.hb" "$d/book" =test @limits
& $hb run "$d/seaappeal.hb" "$d/book" @limits
& $hb run "$d/playtrials.hb" "$d/book" =test @limits
foreach($k in 1..4){
    & $hb run "$d/playtrials.hb" "$d/book" "=$k" @limits --output "$d/J$k.sav"
}
& $hb run "$d/ninthvoyage.hb" "$d/book" "=13 3255 200 4444 1" @limits --output "$d/iro-end.sav"
& $hb run "$d/playninth.hb" "$d/book" =cohort =684 =30 @limits --output "$d/cohort.csv"
& $hb run "$d/playninth.hb" "$d/book" =holdout =960 =90 @limits --output "$d/holdout.csv"
python -B checks/ninth/Verify.py "$d"
~~~

Each chapter starts at an actual decision with no pending letter. A chapter save loads as a continuing campaign. To receive session awards and replay prompts, enter the chapter from J.

The [full comparison](ninth/summary.txt) covers 360 campaigns on 120 different seeds. Six policies shared 30 calibration seeds. Two shared 90 additional seeds. These 72,000 winters gave 1,080 settlements and 9,607 individual bell resolutions. Matching signals stopped 218 of the 270 wakes on the fresh seeds. Watching from shore stopped none. This measures defeating the whale. A player can profit from a broken crown while losing the hunt.

- [Cohort](ninth/cohort.csv) and [holdout](ninth/holdout.csv) are independently checked by [Verify.py](ninth/Verify.py). Run it without a path to verify the committed tables.
- [Chapter routes](ninth/solutions.txt) include an identical set of nine orders played twice. Changing only the flag gives the throne to Iro or Suy. In the final chapter Pel used the same nine crews twice and took the throne both times. A change of diplomatic policy toward Tao turned a four-life miss into a kill.
- [Replay and order checks](ninth/fixtures.txt) compare all 200 closes for each of fifteen courts. The [adversarial trials](ninth/adverse.txt) include 16 inconsistent records, a sole surviving ruler, a 200-winter observer and two synthetic exile cases. A ferry can restore Iro. It cannot grant Yun the imperial lock.
- [Import checks](ninth/imports.txt) used nine synthetic positions. Weave [witness.txt](ninth/witness.txt) in a scratch copy of the unmodified source at 04b76ca with its matching book. Pass the resulting nine consecutive ledgers and the new book to [oldcheck.txt](ninth/oldcheck.txt) woven with the new source, book first.
- [Atlas checks](ninth/atlas-test.json) cover 34 files and 43 actual continuations of the 707 trial. For other saves, only the frozen position is projected. [Rebuild the companion](../docs/atlas/README.md#reproduce) using the generated ledgers above.

## Tailorbird OS

Build the [normal image](../tailorbird/README.md#build-from-source) first. With the same sibling directories and the disposable Windows proof above, the diagnostic image can reuse the checked modules.

~~~powershell
$ledger=(Resolve-Path -LiteralPath "../proof/Courts 松 Δ/Cinnabar-check.sav").Path
& ./tailorbird/build.ps1 -Tailorbird ../Tailorbird-OS -Humboldt $h -Canary ../canary.exe -Modules ../Bird-build/os -Out ../Bird-trial -Trial -TrialLedger $ledger
python -B checks/ninth/check_labels.py ../Bird-build
python -B checks/ninth/check_labels.py ../Bird-trial
~~~

Both images built successfully. The normal game uses 223,770 bytes of bytecode with 2,200 text lookups in 29 banks. The trial uses 224,823 bytes and 2,223 lookups in 30 banks. Every lookup matched its source.

The trial booted from a writable copy of Cinnabar-Trial.iso in QEMU using UEFI, TCG, a raw virtio disk and no network. Launch Cinnabar through the bird menu and watch the serial output. The guest passed the pending-save test, played 200 winters and produced the same 57,344 bytes as the Windows verifier. It then reloaded the Windows ledger, opened letters and the atlas, and played Iro's 707 decision under Suy's flag. The final line was **CINNABAR PASS Iro, Suy and the ninth bell**.

## Scope

The Windows release candidate and a clean rebuild produced the same executable, SHA-256 **D835E02FF0CB8E6F49007F261ED343912E6DBA90092F011B1F638D016EF95009**. The 228,871-byte Windows program has 2,272 string lookups. The 226,472-byte Linux application has 2,252. [The label audit](ninth/check_labels.py) compared every lookup against the original woven text. Run **python -B checks/ninth/check_labels.py ../native** after building. The Linux check reached the archive stage on Windows. It did not run the SDL executable.

For developer tools that pull in the full desktop interface, see the additional bench step in [BUILD.md](../BUILD.md#older-tools). The two desktop archives hold their full text as ordinary data. No such step is needed for these four simulation drivers.
