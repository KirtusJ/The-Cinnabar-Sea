# The Water Sits Down: pictures

Blender 5.3, no textures, no downloads. From this folder:

    blender -b --factory-startup -P all.py      # six plates, two map emblems, fall.blend
    python scrub.py                             # Python 3.14+: blank the paths Blender leaves in fall.blend
    blender -b --factory-startup -P finds.py    # the 24 finds
    blender -b --factory-startup -P fall1.py    # or any one plate (fallmap.py: both emblems)

Each writes a PNG here and `../../catalog/NAME.bgra`, top row first, B G R A. Plates `fall0` to `fall5` are 690 x 412 with alpha 255. `fallmap0` (living water) and `fallmap1` (salt) are 96 x 96, `finds` is 24 icons of 96 x 96 in a column; these have straight alpha.
`kit.py` adds the room, the mirror, the light, the chair, the bowl and the pandas to `../dragons/loong.py`. `gong.py` is him. Light, water and paper grain are painted after the render, so a render straight from `fall.blend` shows magenta where the water goes. `finds.py` keeps no .blend.

## The banner and the brand pictures

From the root of an assembled copy, with Blender, Python with fontTools, and a browser:

    blender -b --factory-startup -P art/fall/banner.py -- hero.png   # the picture, 1760 x 860
    python art/fall/brand.py hero.png OUT                            # emblem, tide line, and pages for the rest

`brand.py` writes `NAME-WIDTHxHEIGHT.html`. Open each in a browser at that size and save the picture. `banner.py` keeps no .blend. `brand.py` takes its colors, lettering and seal from `../brand/kit.py`, and the finds from `finds.png`.
