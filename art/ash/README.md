# The Last Census

An original Blender plate for **The Ash Interregnum**.

Nacre threads a foreleg through the old ministries. Six discs at the wrist are the six debts of the mountain dragons. The pilot and the apprentice have one sack aboard. The clerk asks how many hearths it fed. The child rings the bell.

## In the scene

Open **LastCensus.blend** in Blender 4.5 LTS. Numpad 0 enters the Ferry camera. F12 renders the plate. The scene has 19 named meshes spanning 340,890 faces, including individually modeled roof courses, scales, the copper clock and a rippled mirror of water. The calendar teeth, droplets, antlers and coins are geometry. No external textures or fonts are needed. The publication copy omits the local render path and resets the remembered file browser location. Its native pixels match the original render. When sharing a fresh render, check its file metadata and the Blender file browser location.

The display copy in the repository is [The Last Census](../../docs/ash/The-Last-Census.png). The native game reads [the plate](../../catalog/ash.bgra). To run the complete package checks, use the standalone art ZIP or generate the render files in the same directory as this script.

The full **LastCensus.png** is 1380 by 824. Each two-by-two block contributes one pixel of **ash.png** and **ash.bgra**. The native file uses four bytes per pixel in top-down blue, green, red and opaque alpha order.

## Make another impression

Run in a clean folder. The generator writes the four files listed above, replacing previously generated copies. The original used Blender 4.5.18 LTS via bpy on Windows, three CPU threads, Cycles, ten samples and denoising. Render colors may vary by Blender version and hardware.

    blender --background --factory-startup --python-exit-code 1 --python last_census.py

With a matching bpy module, **python last_census.py** also works. Set **DRAFT=1** for a smaller render named **Proof.png** that leaves the four full output files alone. **SAMPLES** changes the production sample count.

To check the complete package in a Python 3.11 installation with bpy, NumPy and Pillow, run **python verify.py**. The independent check opens the model, inspects mesh coordinates and verifies all 284,280 native pixels against both PNGs. The byte checks can be repeated on the supplied files without re-rendering them.
