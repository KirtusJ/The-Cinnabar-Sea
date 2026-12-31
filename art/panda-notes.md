# The sixty casts

Use the sRGB column below for the field renderer. The Blender gallery wears a sample blue-green livery. The game dyes M000 with each house's color. Kd in pandas.mtl is in linear light.

| ID | sRGB | Surface |
| --- | --- | --- |
| M000 | 217A76 | Coat and banner ground |
| M001 | 232636 | Blue-black winter fur |
| M002 | F4E8CE | Ivory wool |
| M003 | 10121A | Lampblack |
| M004 | 673B31 | Oxhide |
| M005 | A86639 | Bronze and oiled cane |
| M006 | F1BD5C | Chased brass |
| M007 | 97B4BF | Quenched iron |
| M008 | B03428 | Cinnabar |
| M009 | 4EB7A0 | Jade and glass |
| M010 | 485369 | Bluish steel |
| M011 | D6B98C | Pongee and reed |
| M012 | 263B59 | Indigo |

The gallery has fifteen columns in catalog order and four rows in time order. The object number in P00 through P59 is the column plus fifteen times the row, starting at zero. The foot plane has height zero within its row. Figure units measure one thousandth of a gallery unit. The figures face negative Z.

From game/art, run the following command with a local Humboldt compiler. Put pandas.mtl next to the resulting OBJ for import.

    humboldt run pandas.txt compass.bin --output ../../work/pandas.obj --steps 8000000000 --memory 500000000

## Reading the gallery

A guard at Red Stair is easy to pick out in any century. Look between the ears for the two upturned hooks and the square of red wax. Farther down the line, a white shaft of horsehair marks the archer from Orun. The long blade above the antlers of the Nar watch belongs to a shovel. Keeping a crossing open takes more digging than fighting.

The grip of each weapon sets the height of the elbow. The forward boot turns out under a bent knee. The head turns separately. The cheeks widen below the eyes, and the ear cups have recessed centers. Look around the back for rolled cane, crossed silk, a quiver or a cape gathered into pleats.

| Age | Objects | Equipment |
| --- | --- | --- |
| Sluices | P00 to P14 | Round wicker shields with eight radial bindings, local pole weapons, a knotted ration tally at the hip |
| Soundings | P15 to P29 | A low deck grip, ring-pommel reef knife, sailcloth cape and storm collar |
| Kilns | P30 to P44 | A plumed iron casque, reinforced sockets, embossed breastplate, hip lames and a tall iron-rimmed shield |
| Free Charts | P45 to P59 | A glass with nested brass tubes, field pouch, rolled paper and a forked survey pennon |

| Column | House | Trade sign | Details to find |
| ---: | --- | --- | --- |
| 0 | Yun | Gilded inkstone | Red lacquer tassets, low brass diadem and a hooked glaive |
| 1 | Tao | Split peach pit | Green quilted pad, split-cane greaves and the two blades of a single stalk |
| 2 | Lin | Bronze bell | Russet ear pockets, pilgrimage beads and twin clappers on a crossbar |
| 3 | Sen | Braided rice | White reed tips and a loop for hauling a guard out of a ditch |
| 4 | Hei | Knotted chain | A yellow release cord, short iron plates and a broad barge hook |
| 5 | Orun | Bronze bit | Leather ear flaps, horsehair, four arrows and a recurved bow |
| 6 | Kha | Iron tooth | A furnace apron, a white clay mark and a hammer with a split tooth |
| 7 | Miro | Pearl in loop | A strand across the brow and a knife within reach of either paw |
| 8 | Dais | Salt pyramid | Dark sun veil, reed overshoes and a spare veil folded for a guest |
| 9 | Pel | Pomelo sprig | A bright ferry sash and an orchard hook that turns inward |
| 10 | Nar | Bronze spoon | Felt cape, antler toggles and a shovel with a flared lip |
| 11 | Vel | Silver adze | Red sleeve ties, leather bracers and a broad iron cutting edge |
| 12 | Suy | Gold spindle | Mulberry quilting, double white hauling straps and two tails of raw silk |
| 13 | Iro | Diving whale | Sailcloth whales, an indigo sash and the flukes of a reef grapnel |
| 14 | Ami | Clove spray | A saffron hood and three clove buds at the spear socket |

## Workshop checks

The command below prints each object's triangle count and local bounds. The second command reads the generated gallery independently and tests whether the parts meet. Run both from game/art.

    humboldt run pandas.txt compass.bin =report
    humboldt run pandaaudit.txt ../../work/pandas.obj =contacts --steps 8000000000 --memory 500000000

The original gallery has 215,792 vertices and 10,753 closed shells. Splitting the quads yields 388,572 triangles, with 5,880 to 6,890 per figure. The verifier checks all sixty names in order, local bounds, foot contact, the material range, triangle budgets, paired edges, positive volume and both diagonals of each quad. The optional contacts pass checks surface intersection between the parts of a figure. Its result was zero isolated groups.

These are game pieces assembled from overlapping shells. A figure has one object name but contains separate pieces of cloth, fur, iron and trim. The verifier expects the exact fixed-point authoring format before Blender renumbers vertices or splits quads.
