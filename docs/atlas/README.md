# The Ninth Mouth · Field atlas

[Download the offline atlas](https://raw.githubusercontent.com/KirtusJ/The-Cinnabar-Sea/main/docs/atlas/The-Ninth-Mouth.html) · [Chapter catalogue](../Ninth.md) · [Controls](../../PLAY.md#the-ninth-mouth) · [Test record](../../checks/ninth/atlas-test.json)

Save **The-Ninth-Mouth.html** as a file and open it in a browser. If you cloned the repository, open the copy in this directory. The page contains its maps, the three plates, Cinzel and its license. All files are read locally. The atlas never writes to a ledger.

**Explore the voyage** follows an automated Iro court on seed 3255 through winter 883. Choose a bell or press Play. Escape pauses. Turn off **Hide later results** to see the complete record. The district map uses the game's 57 locations and schematic borders. The red line connects successive targets. Other wars can move borders between snapshots. Only the receipt identifies districts that flooded.

**Try A Crown for Two** opens seed 3276. The fleet needs one point of damage. Pick a flag and choose **Read outcome**. The game simulated each of the 43 legal continuations from that exact position, including the ordinary winter events. Each player order was issued without spending other seals. Choose **Try another outcome** to compare.

**Load save** reads a local copy of a 57,344-byte SEA684.G campaign. For other open decisions the atlas projects the impact with the current holders, alliances and wars held fixed. Results can differ after the actual winter. The reader checks basic fields and the checksum. Use the game itself to test whether a save can resume.

## Reproduce

Generate the four chapter ledgers and the finished voyage with the [simulation instructions](../../checks/NinthTrials.md#simulation). From the game root, using the same PowerShell session and a recent Python 3 with the standard library, run the following. Only use automated campaigns intended for publication when building a shareable page.

~~~powershell
python -B docs/atlas/build.py "$d/iro-end.sav" --opening "$d/J2.sav" --humboldt "$hb" --output "$d/atlas.html"
Get-FileHash "$d/atlas.html",docs/atlas/The-Ninth-Mouth.html
python -B docs/atlas/verify.py --humboldt "$hb" --page "$d/atlas.html" --extra "$d/J2.sav" "$d/J1.sav" "$d/J3.sav" "$d/J4.sav" "$d/iro-end.sav"
~~~

The verifier uses headless Chrome on Windows by default. Pass **--browser** for another compatible executable. The recorded run compared 1,114 projections with the Humboldt oracle, including 1,061 legal dispatches, and exercised all 43 special continuations. The trial's precomputed outcomes are available only when the matching opening is loaded.
