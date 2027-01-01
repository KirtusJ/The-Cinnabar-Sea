# The Common Table

Open `The-Common-Table.html` directly in a recent browser. No server or network connection is required. The album contains the four painted scenes, twelve original SVG keepsakes, Cinzel and Lato with their licenses, and all the text it uses.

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

The game root supplies catalog, source and fonts. The plate directory supplies cook.png, dragon.png, coat.png and yard.png. The binder checks table joins, dimensions, station order and template markers, then writes deterministic UTF-8 and reports a SHA-256 digest. Source files sit together with the two Python scripts. The album runs without them.

The checks run an instrumented disposable copy with headless Chromium. Supply `--examples PATH` for optional checks against a directory of commissioned valid saves. `--output Checks.json` stores aggregate results only. No saved games are shipped here. The report counts repeated observations across snapshots, including different years of the same campaign. The PDF check prints a complete synthetic reading. Two answered households fit each of the six sheets.

The verification run loads the example campaigns from in-memory File objects. During repetitive layout and refusal checks, test doubles supply the same byte interface. The picker test uses a synthetic file selection. To exercise the UI economically on small machines, the layout loop uses a fixed image placeholder. Review the four embedded plates in the release document at full size when changing the artwork.

## Portable reading room

**guide.py** takes one argument, the prepared portable release folder. It binds the station chooser and the six recorded Foldwater outcomes into Start.html. The folder should include the fifteen PNGs under Objects, the game screenshots and Blender plates under Gallery, and the fonts, reviews, handbook and three standalone readers beside them. All narrative and comparison values are read from the game catalogue and checks/pocket/exile.csv. Selecting a different envelope in this reader does not change the outcomes in a game save.

The final Chromium reading-room report is in Reading-room.json. It records all twelve routes at nineteen viewport widths. The browser comparison checked every displayed Foldwater figure and change against the corresponding column of the campaign CSV.
