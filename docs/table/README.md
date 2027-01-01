# The Common Table · Reading room

[Download the source](https://github.com/KirtusJ/The-Cinnabar-Sea/archive/refs/heads/main.zip), extract it and open **docs/table/Start.html** in a browser. Keep the folders together. Choose a station, follow its courier and compare six recorded deliveries between Peach Ford and Foldwater. The reading room works offline with JavaScript enabled. The game is a [separate build](../../BUILD.md#the-common-table).

| Companion | What to open locally |
| --- | --- |
| [Reading room](Start.html) | **docs/table/Start.html** uses the artwork and reports in this checkout. |
| [The Common Table](The-Common-Table.html) | **docs/table/The-Common-Table.html** contains the household album, all 114 street voices and a local save reader. |
| [What We Carried](../../art/objects/What%20We%20Carried.html) | **art/objects/What We Carried.html** displays fifteen illustrated objects and explains how to earn them. |
| [The Empty Address](../letters/The-Empty-Address.html) | **docs/letters/The-Empty-Address.html** follows the 24 private letters. |

The album, object gallery and letters each work as a single file. On GitHub, use **Download raw file** for an individual HTML reader.

## Example campaigns

[Campaigns.zip](Campaigns.zip) contains 17 simulated positions and a short guide. Extract it first. For a read-only visit, choose a household save in the album. To play, use a fresh writable game folder and copy an example to **Cinnabar-1.sav**. On Windows use the directory beside the portable executable. On Linux use the working directory. Load Ledger 1. Keep personal saves separate.

- **Lantern.sav**, **Glass.sav** and **Crown.sav** open in 708, 768 and 868 respectively. The corresponding wake has been won. Press **U**, then **I**, select the matching relic and use **1** to claim it. Press **2** when you want to use it.
- **Tao-720-ready.sav** and **Tao-881-ready.sav** let you choose what travels with the letter. The other twelve positions follow the ordinary and keepsake branches. Compare the matching stages at [Twin Rafts](../../checks/people/README.md).

## A reading copy

Pick a household. Answer twice with the buttons or the 1 and 2 keys. The arrows change households. The tabletop holds all twelve objects. You can undo a choice, revisit any collected story or begin again. Your place lasts until you close or reload the page. Print the answered stories to paper or a PDF to keep a copy.

**Choices & history** opens the two decisions and their coda. Below each completed story, a craft worker or a customer remembers how an everyday practice passed between two places. Each of the twelve oral histories is original album fiction. Follow its link into the second district to read the street scenes there. These voices are separate from campaign evidence. Printed campaign records omit the oral histories.

**Street voices** compares a peaceful year with a hard year in each of the 57 districts. Search the words of the scenes or filter by opening court. Print from this section for a copy of the matching districts.

## Reading a campaign

Open ledger reads one local, commissioned `SEA684.G` file. It holds the reading copy aside. A read-only campaign shows recorded choices, their years and any earned keepsake. A traveling or delivered keepsake shows its journey when recorded. A scene marker in Street voices follows the ledger’s current district conditions. Occupation, a sack, a ruler’s peace under 45 or local dependence of at least five select the hard year.

The page checks the size, header, game checksum and relevant district, postal, household and receipt fields. It does not validate the entire game or reconstruct missing choices. Unrelated extension registers are ignored. An earlier campaign can have a night post with no table answers. Return to my reading restores your own choices.

The file stays on your device. The page does not write saves or retain a browser copy. Browser print lets you choose a printer or a destination for a PDF. Use portrait Letter or A4.

## Binding

Use Python 3.10 or later. All Python dependencies are in the standard library.

```text
python -B bind.py --game PATH_TO_GAME --art PATH_TO_PLATES --output The-Common-Table.html
python -B verify.py --page The-Common-Table.html --chrome PATH_TO_CHROMIUM --pdf
```

The game root supplies catalog, source and fonts. The plate directory supplies cook.png, dragon.png, coat.png and yard.png. The binder checks table joins, dimensions, station order and template markers, then writes deterministic UTF-8 and reports a SHA-256 digest. Source files and the build scripts sit together in this directory. The album runs without them.

The checks run an instrumented disposable copy with headless Chromium. Supply `--examples PATH` for optional checks against a directory of commissioned valid saves. `--output Checks.json` stores aggregate results only. The sample ledgers are distributed separately in Campaigns.zip. The report counts repeated observations across snapshots, including different years of the same campaign. The PDF check prints a complete synthetic reading. Two answered households fit each of the six sheets.

The verification run loads the example campaigns from in-memory File objects. During repetitive layout and refusal checks, test doubles supply the same byte interface. The picker test uses a synthetic file selection. To exercise the UI economically on small machines, the layout loop uses a fixed image placeholder. Review the four embedded plates in the release document at full size when changing the artwork.

## Rebuild the reading room and examples

From the game root, run the [Windows build and campaign checks](../../BUILD.md#the-common-table) through **items.ps1**. The commands below use those output directories. The example packer reads only the 17 named ledgers and checks each against the [recorded digests](../../checks/people/ports/Saves.txt).

~~~sh
python -B docs/table/campaigns.py ../Families ../Objects
python -B docs/table/bind.py --game . --art art/kitchen
python -B docs/table/guide.py
~~~

With no argument **guide.py** uses the source tree. Pass a prepared portable game directory to rebuild that edition instead. Its **Gallery**, **Objects**, **Review** and **fonts** folders supply the assets for the page. The [portable layout checks](Reading-room.json) cover all twelve routes and all six Foldwater outcomes. The [source edition checks](Source-room.json) repeat these tests on the folder layout in this repository, including all 34 local references.
