# What We Carried

The cut-metal miniatures are fifteen original SVG drawings. From this directory, run the following with Python 3, Pillow and resvg-py 0.6.0.

~~~sh
python forge.py
python verify.py
python gallery.py
~~~

The first script renders the PNGs, sources and two BGRA strips into local subfolders. The second verifies each plate at both sizes. Only the 128-pixel strip belongs in the game, under catalog/mini.bgra at the root of the repository. The third script reads the game's objects and postal catalogue to create the illustrated offline exhibition. Personal accounts in that exhibition are fiction. No network or campaign is needed.

Open [the offline exhibition](What%20We%20Carried.html) directly.
