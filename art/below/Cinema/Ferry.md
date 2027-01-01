# The Last Ferry

A sealed letter in both paws. The boatman has just enough room to clear the arch.

**TheLastFerry.mp4** is a silent six-second shot. **TheLastFerry.blend** is its editable 96-frame scene for Blender 4.5 LTS. It needs no textures or external files. Open the blend and scrub the timeline. Frame 1 starts under the bridge. Frame 48 takes the skiff past the post counter. Frame 96 opens out on the markets.

The crossing has a higher bridge and a clear channel for the mail. A camera travels above the water as the boat pitches and rolls. The lamp moves with the bow. The pilot works the pole, and moths drift over the counters. The water mesh carries intersecting waves and a wake that follows the moving hull. Each movie frame was rendered in 3D using Cycles.

## Rebuild the shot

The source is **Ferry.py**. It expects the companion **UnderRedStair.blend** in the working directory or in a sibling directory named **Art**. Start in a clean working directory or keep copies of any earlier output files. Run the following with Blender 4.5.18 LTS and FFmpeg with libx264.

~~~sh
blender --background --factory-startup --python-exit-code 1 --python Ferry.py
ffmpeg -framerate 16 -start_number 1 -i Frames/%04d.png -frames:v 96 -an -vf scale=out_color_matrix=bt709,format=yuv420p -c:v libx264 -preset medium -threads 2 -crf 15 -tune animation -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart TheLastFerry.mp4
~~~

With Blender installed as a Python module, **python Ferry.py** also works. The default render uses three CPU threads, 704 × 396 pixels, two samples per frame and denoising. Set the environment variable **BAKE** to 1 to generate the editable timeline instead of rendering. That mode checks three evaluated mesh poses against their procedural coordinates. Clear the variable before returning to renders.

For a proof, set **PICKS** to **1,48,96**. To start over from a given frame, set **START** to its one-based number. A larger **WIDTH** divisible by 32 and higher **SAMPLES** give a slower, finer render. Exact colors may vary among render devices.
