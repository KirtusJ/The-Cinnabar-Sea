# The workshops of the Sweetwater

The master file is cities.txt, an original set of miniature sculptures in Humboldt. The fronts face negative Z. Local Y is vertical with the floor at zero. In the studio the X offset is (column - 4) * 3.2 and the Y offset is row * 3.2. There are eight places per row. Indices start at zero. The game removes these offsets.

The game uses sRGB. The Blender materials contain the same colors in linear light. M030 may take the livery of the present owner on the map.

| Material | sRGB | Surface |
| --- | --- | --- |
| M030 | BD3E34 | Pennon |
| M031 | 252736 | Ink, deep soffits |
| M032 | 573234 | Blackened timber |
| M033 | A34A30 | Oxblood pillars |
| M034 | E3A547 | Bronze fillets |
| M035 | FDDC79 | Gilt ridgework |
| M036 | FFE6AC | Lantern paper |
| M037 | E7D8B8 | Limewash |
| M038 | 9B8970 | Riverstone |
| M039 | 46505E | Basalt |
| M040 | 1C555D | Deep jade glaze |
| M041 | 328D86 | Celadon |
| M042 | 74C8AF | Green copper |
| M043 | 963443 | Madder |
| M044 | D75838 | Cinnabar |
| M045 | BE7237 | Pottery |
| M046 | 40577D | Indigo |
| M047 | 794969 | Mulberry |
| M048 | B9C8CA | Blue lime |
| M049 | E6F3E9 | Salt and snow |
| M050 | 184E43 | Pine |
| M051 | 33734A | Moss |
| M052 | 8EAE4B | New cane |
| M053 | D5CB61 | Millet |
| M054 | E37889 | Peach buds |
| M055 | FBB7A8 | Petals |
| M056 | 79614C | Bank earth |
| M057 | F7BC73 | Lit sailcloth |
| M058 | 5C969F | Shale |
| M059 | DF8946 | Tanned sailcloth |

## Gallery

The roof of Red Stair carries five rows of turned eaves above two smaller toll lodges. Follow the red rails down to the water. The lowest stairs vanish first when the water rises. Out on the marches the same roof joinery shelters the bell that guides a runner down from the pass.

| Object | Place or model | Look for | Triangles |
| --- | --- | --- | ---: |
| C00 | Yun, Red Stair | Five stacked halls, gilded hips and a double flight of stairs | 3128 |
| C01 | Tao, Peach Ford | Blossom and a bundle of rafting poles tied twice | 976 |
| C02 | Lin, Bell Crag | Bell hanging in the open beside the mountain shrine | 1188 |
| C03 | Sen, Reed Mile | Raised rice bins flanking a white mile post | 1052 |
| C04 | Hei, Chain Mouth | Hanging sluice between two toll towers | 1052 |
| C05 | Orun, Throat Gate | Arrow slits, merlons and a passage for two riders | 868 |
| C06 | Kha, Coal Lotus | A banded furnace and a pair of glowing flues | 1016 |
| C07 | Miro, Nacre Steps | Shell stair and pearl in a copper cup | 1032 |
| C08 | Dais, White Bowl | A pointed canopy above the piles of salt | 736 |
| C09 | Pel, Bough Ferry | Sloped ladder beside a fruiting pomelo | 864 |
| C10 | Nar, Rime Hall | Brass gong between the ice teeth | 904 |
| C11 | Vel, Adze Haven | Weighted derrick lifting a spar over the quay | 824 |
| C12 | Suy, Foldwater | Three lengths of silk drying on a rail | 1020 |
| C13 | Iro, Keel Bowl | Six open posts around a pilot light | 716 |
| C14 | Ami, Root Market | A lantern over the cookshop and three pepper jars | 1180 |
| C15 | Expedition junk | Three bent sails, projecting battens and two gilt eyes | 1184 |
| C16 | Upright bamboo | Pale joints on three spreading culms | 308 |
| C17 | Windward bamboo | Shorter shoots bending together | 308 |
| C18 | Pine | A crooked trunk with five spreading crowns | 270 |
| C19 | Peach orchard | Pink and coral bloom on a split trunk | 272 |
| C20 | Rice terraces | Five ledges rising toward the back of the hill | 252 |
| C21 | Snow peaks | Three spurs sharing an uneven snow line | 228 |
| C22 | Bridge | Red rails, bronze newels and a clear channel underneath | 316 |

## Rebuild and verify

Run these commands in the art directory with Humboldt 0.6.0. The example keeps both output files together for the OBJ importer. The shared compass.bin gives 1024 signed sine samples per turn.

    humboldt run citypalette.txt city-notes.md --output cities.mtl
    humboldt run cities.txt compass.bin =check
    humboldt run cities.txt compass.bin --output cities.obj
    humboldt run cityaudit.txt cities.obj =contacts --steps 4000000000

The first command reads the swatches above and writes linear material colors. The second lists the local bounds, paint count and triangle count. The third produces one gallery with a single stream of absolute vertex indices. The last reads the exported OBJ independently. It checks the order, bounds, material limits, both possible quad diagonals, edge pairing and positive signed volume. The contacts option tests that every solid meets the ground directly or through other solids using triangle intersection tests.

The authoring gallery has 11,833 vertices across 23 named objects. Splitting the quads yields 19,694 triangles. Its 993 closed parts intentionally meet and overlap like joined timbers. The gallery is meant for rendering. The audit applies to this precise pre-import format. A subsequent Blender export can renumber points and change the coordinate formatting.
