# Under Red Stair

The letter in the courier’s paws is small enough to fit in one coat pocket. The bridge, the sluice and the two markets have all been built around its passage.

**UnderRedStair.blend** contains the canal, four cameras and a short camera register on frames 1–4. Open it in Blender 4.5 LTS, choose a frame and press F12 for the illuminated scene. The working viewport uses material colors. The lantern haze and glassy water appear in the render. No external textures, linked libraries or scripts are required to open the model.

| Frame | View | Full render | Game plate |
| --- | --- | --- | --- |
| 1 | The counting locks | UnderRedStair.png | stair |
| 2 | The last ferry | FerryLight.png | boat |
| 3 | Receipt of a letter | TheReceipt.png | post |
| 4 | Mothmilk | Mothmilk.png | market |

The arch, red bridge, floating lamps, tiled roofs, bamboo scales, flower jars, wax-sealed correspondence and animal couriers are original geometry. The scene contains 38 named meshes with 207,865 faces, 24 lights and 4 cameras. Grouped meshes live in seven collections. Change a color by editing its shared material, or open a mesh in Edit Mode and use **L** over a connected piece to isolate it. The generator uses a fixed seed of 684.

## Rebuild

Use a clean working directory containing **canal.py**. The command below generates the model and plates from scratch with Blender 4.5 LTS. Each run replaces its own named outputs.

~~~sh
blender --background --factory-startup --python-exit-code 1 --python canal.py
~~~

The original build used the Blender 4.5.18 LTS Python module on Windows. With that module installed, **python canal.py** performs the same task. Cycles runs on the CPU with four threads. The script assigns the camera at each frame and creates the 1200 × 800 RGB renders. Blender scales each full render to its 600 × 400 plate. The script writes the matching RGB PNG and uncompressed, opaque BGRA game data, top row first. Each native record is 960,000 bytes.

For drafts, set the environment variable **PREVIEW** to 1 before running the generator. To render a subset, set **SHOTS** to any sequence of the zero-based camera indices 0 through 3. For example, **SHOTS=23** gives the courier and the market. Final Cycles pixels may vary across versions and processors.
