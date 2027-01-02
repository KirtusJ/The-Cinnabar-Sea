# The mark, the sea and the pictures

[Front page](../../README.md) · [Illustrated collection](../Collection.md) · [Release catalogue](../Releases.md)

![The Cinnabar Sea banner](Banner.webp)

One picture carries the whole thing: the planet coming up out of a red sea. The title never said where the cinnabar was. Now it is under the boats.

## The mark

<p><img src="Seal.svg" width="120" alt="The seal of Red Stair"></p>

The seal is the one the game already uses, a gate standing on a stair. That is Red Stair, the lock everybody wants. It is drawn in [Seal.svg](Seal.svg) and stays readable at 24 pixels.

| File | Use |
| --- | --- |
| [Seal.svg](Seal.svg) | Icon, footer, avatar |
| [Wordmark-dark.svg](Wordmark-dark.svg) · [Wordmark-light.svg](Wordmark-light.svg) | The seal and the name, for a dark page and for a light page |
| [Banner.webp](Banner.webp) | Top of the front page, 1760 × 860 |
| [LinkPreview.png](LinkPreview.png) | The picture a shared link shows, 1280 × 640. It has to be uploaded by hand under the repository's Settings, Social preview |
| [Planet.webp](Planet.webp) · [PlanetStill.webp](PlanetStill.webp) | The turning planet, and a still for readers who ask for less motion |
| [Sea.svg](Sea.svg) | A strip of waves between chapters |
| [Falls.webp](Falls.webp) | Both gods and one chair, 1760 × 760. For anything about v1.5.0 |
| [courts](courts) | Fifteen cards, one for each court |
| [packs](packs) | Eight cards, the game and its seven packs |

Leave the seal its own red. Keep a quarter of its width clear on every side. Do not put the title across the planet.

## Colors and letters

The colors come from [source/paper.txt](../../source/paper.txt). The last column is the contrast against Night. Small words need at least 4.5.

| Name | Color | Where | Contrast |
| --- | --- | --- | ---: |
| Night | `#0a171e` | Ground for every card and banner | · |
| Bone | `#ffefd0` | Titles | 16.0 |
| Gilt | `#ffdb94` | Second line, beads, key borders | 13.7 |
| Warm | `#e9bd73` | Thin rings and frames | 10.4 |
| Haze | `#a1bcb7` | Third line | 9.0 |
| Jade | `#68d0ad` | Gains and good news in the game | 9.7 |
| Cinnabar | `#a1392b` | The seal, the keys, the sea | 2.7 |
| Paper | `#f6e4bd` | Letters in the game | 14.5 |

Cinnabar is too dark for words on Night. Put Bone on top of it instead, which reads at 5.9. A court card takes the house color that the game paints on the map, from `crownink` in [source/land.txt](../../source/land.txt).

Titles are set in [Cinzel](../../fonts/Cinzel-OFL.txt), the same letters as in the game. The words inside the game are [Lato](../../fonts/Lato-OFL.txt). Names are written The Cinnabar Sea, Courts of Smoke, House Books, The Ash Interregnum, The Water Sits Down, The Mountains Are Counting, The Ninth Mouth, The Empire Below and The Common Table.

The waves are an old pattern, rows of overlapping scales called *seigaiha*. The ring round the sun has two hundred marks for the winters and fifteen beads for the courts. The waves hide some of each.

## Screenshots

All of these are the Windows build of the current source at 1920 × 1080, unless the table says otherwise. The positions come from played campaigns, the example ledgers and the chapters under J. None was edited by hand for a picture.

| Picture | What it shows | How to get there |
| --- | --- | --- |
| [Title](../shots/Title.webp) | The title, spring 684 | Open the game |
| [Letter684](../shots/Letter684.webp) | One Spring, Two Warrants | Yun, Enter |
| [RedStair684](../shots/RedStair684.webp) | The lock at Red Stair | The same, answer 1, zoom in |
| [Council684](../shots/Council684.webp) | Hei weighs an attack on Red Stair | Hei, answer 1, click Red Stair, War council |
| [Whale707](../shots/Whale707.webp) | The ninth bell | J, 2 |
| [WhaleChapters](../shots/WhaleChapters.webp) | Four chapter starts | J |
| [SuyCrown708](../shots/SuyCrown708.webp) | Suy holds Red Stair | J, 2, Suy's flag in The fleet, Harpoon, end the year |
| [Borders707](../shots/Borders707.webp) | Hei home from exile | J, 2, Evacuate, end the year, B, bell 9 |
| [NarRoads716](../shots/NarRoads716.webp) | Three roads for Nar | A Nar campaign played by Claude, M, Roads |
| [Nar874](../shots/Nar874.webp) | The basin with Zhu awake | The same campaign |
| [NightPost720](../shots/NightPost720.webp) | The night map, Tao in exile | Tao-720-ready.sav from the [example campaigns](../table/Campaigns.zip), V |
| [Front868](../shots/Front868.webp) | Suy with one district, and two of its lost towns | Crown.sav from the same archive, 5, zoom in |
| [Treaty868](../shots/Treaty868.webp) | The peace table at Four Reels | Crown.sav, P |
| [RootMarket883](../shots/RootMarket883.webp) | Four title deeds | A Hei campaign played by Claude, Y, click Root Market |
| [TwoGates883](../shots/TwoGates883.webp) | The verdict on Hei | The same campaign, last winter |
| [AshOpenings](../shots/AshOpenings.webp) | Three openings with Nacre | X at the title. v1.5.0, as are all below |
| [AshVacancy684](../shots/AshVacancy684.webp) · [AshMap685](../shots/AshMap685.webp) · [AshTeeth697](../shots/AshTeeth697.webp) | The empty seat, the first winter of tribute, and the seat after twelve | The `-Suite ash` build with `--ash-vacancy`, `--ash-map` and `--ash-teeth` |
| [FallOffices731](../shots/FallOffices731.webp) | Five offices dark | Save 1 of [timelines/water](../../timelines/water/README.md#meet-him), F |
| [FallOffered724](../shots/FallOffered724.webp) · [FallMap724](../shots/FallMap724.webp) | The chair is offered to Dais | Save 1 of [Three-Winters.zip](../falls/Three-Winters.zip), F, and the map |
| [FallDoor733](../shots/FallDoor733.webp) | The water at White Bowl | Save 2, F |
| [FallReign744](../shots/FallReign744.webp) · [FallAudience744](../shots/FallAudience744.webp) · [FallFind744](../shots/FallFind744.webp) · [FallMap744](../shots/FallMap744.webp) | Lamps under water, a question about rice, one stirrup, the map | Save 3, F |
| [KhaHome767](../shots/KhaHome767.webp) · [PelCrown867](../shots/PelCrown867.webp) | Two endings of the later hunts | Older pictures from before the new planet, cut to the page itself |

## The older plates

The [plates](../plates) folder also keeps pictures from earlier editions. Anything under [checks](../../checks) shows the game as it was on the day it was tested, often on the old map. Those are records, so they stay as they are.

## Making them again

You need Blender, Python with Pillow, NumPy and fontTools, and any browser that can save a page as a picture. Run from the top of the source.

| Step | Script |
| --- | --- |
| Seal, wordmark and waves | `python art/brand/kit.py` |
| The planet | `blender -b art/earth.blend --factory-startup -P art/brand/planet.py -- OUT 1500 110 planet:4:-24:75:85:0:0:0` |
| The turning planet | `python art/brand/turn.py` prints 28 cameras. Give them to `planet.py` with `OUT 460 32`, then run `python art/brand/turn.py OUT Planet.webp` |
| Guards, capitals and the junk | `blender -b art/pandas.blend --factory-startup -P art/brand/figure.py -- OUT 460 32 162 6 P00=ab2f28`. Use `art/cities.blend`, `420 32 -25 14` and `C00` for the capitals. `C15` is the junk |
| Banner and link preview | `python art/brand/hero.py PLANET.png JUNK.png OUT` |
| Cards | `python art/brand/cards.py GUARDS CAPITALS PLANET.png OUT` |
| Both falls | `python art/brand/falls.py HERO.png OUT.html`, with the picture of [art/fall/banner.py](../../art/fall/README.md) |

The last three write web pages. Save each one as a picture at its own size. The pictures on the pack cards are the packs' own plates.
