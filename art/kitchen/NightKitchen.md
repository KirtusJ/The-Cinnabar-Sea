# The Night Kitchen

The cook has held back one dumpling. There is a grain of flour on his cheek. The mender across the stones has made a child's sleeve long enough to cover the hand. At the back of the court the great dragon is just beginning his turn. He has competition.

Open **NightKitchen.blend** in Blender 4.5 LTS. Select frames 1 through 4 and press F12. The camera follows the timeline markers. These are four angles on one continuous street. Everything in the scene, including the steam and the light in the window paper, is independent of external files.

| Frame | Painting | Lens | Game plate | A detail to follow |
| --- | --- | --- | --- | --- |
| 1 | LastDumpling.png | 46 mm | cook | The flour, the bun and a customer waiting at the counter |
| 2 | TheLittleDragon.png | 47 mm | dragon | The child has the dragon's horns on a paper cap |
| 3 | WinterCoat.png | 45 mm | coat | A single thread runs from the mender's needle to the flower on the hoop |
| 4 | CourtOfAprons.png | 29.7 mm | yard | The laundry line joins both shops above the audience |

The neighbourhood has seven collections, 44 grouped meshes, 344,215 polygons, 80 materials, 19 lights and four cameras. Objects are grouped by trade and location. In Edit Mode place the pointer over a connected part and press L to select it. In material preview the lanterns and cloth show their colors. Render with Cycles to see the paper lamps light the courtyard.

## Build another set

Use a clean directory with **night.py**. The generator overwrites the named scene and renders in its working directory. The original build used the Blender 4.5.18 LTS Python module on Windows, Cycles on three CPU threads and nine samples with denoising.

~~~sh
blender --background --factory-startup --python-exit-code 1 --python night.py
~~~

With the matching bpy module installed, **python night.py** is equivalent. Set the environment variable **PREVIEW** to **1** for 630 × 420 draft renders without replacing the blend. Use **SHOTS** to select any sequence of zero-based camera numbers. The default is 0123. To inspect just the stage, use 1.

Each 1200 × 800 RGB render supplies a 600 × 400 plate. The native file stores one opaque BGRA pixel per four bytes, with rows in top-to-bottom order. It contains 960,000 bytes. Rendering can vary across devices and Blender versions.

## Checks

Run **python verify.py** with the four full renders, four small PNGs and four native records available. This independent reader uses standard Python 3. It checks the RGB formats, every native color and alpha channel, every pixel of the two-to-one reduction and the four distinct image hashes. Run **blender --background --factory-startup --python-exit-code 1 --python audit.py** to check the saved file and the four camera switches. Neither check modifies the model.
