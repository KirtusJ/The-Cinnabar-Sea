# Catalogue

[The Water Sits Down](README.md) · [The chapter](files/docs/Water.md) · [Design](files/design/Water.md) · [The finds](files/design/Finds.md) · [Trials](files/checks/Water.md)

Everything in this folder, where it came from and how to make it again. Edition: source of 1 January 2027, built on The Cinnabar Sea v1.4.0. It is not in a release.

![](brand/Tide.svg)

## The plates

Six pictures that the game shows at Red Stair and in the audience, under the names they have there, and the sheet of finds. Blender, no textures. **The last ones show how far it can go.**

| | |
|---|---|
| ![A plain red chair in an empty hall. Water has come in at the door](files/docs/plates/WaterChair.png) | ![A river climbs a wide red staircase toward a palace, past lit lamps](files/docs/plates/WaterStair.png) |
| **Red Stair** · [fall0](files/art/fall/fall0.py) | **The river takes the stairs** · [fall2](files/art/fall/fall2.py) |
| ![Gonggong lowers his head to the height of a clerk with an umbrella](files/docs/plates/WaterAsks.png) | ![Lit houses under water inside a standing wall of river](files/docs/plates/WaterLamps.png) |
| **The sill is wet** · [fall1](files/art/fall/fall1.py) | **Lamps under water** · [fall3](files/art/fall/fall3.py) |
| ![A courtier on a jetty holds out a bowl to Gonggong](files/docs/plates/WaterAudience.png) | ![A chair white with salt stands on a dry white plain beside a broken stair](files/docs/plates/WaterSalt.png) |
| **The audience** · [fall4](files/art/fall/fall4.py) | **Salt** · [fall5](files/art/fall/fall5.py) |

[All 24 finds on one sheet](files/docs/plates/WaterFinds.png), the six from the endings included · [finds.py](files/art/fall/finds.py)

The scenes are together in [fall.blend](files/art/fall/fall.blend). [How to render them](files/art/fall/README.md)

## In the game

1920 × 1080, from the Windows game in a test build that can open a page by name. Its pages are those of the finished game. Nothing was retouched.

| Picture | Court and winter | How to get there |
|---|---|---|
| [Before](files/docs/shots/WaterBefore.webp) | Iro, 731 | Save 1, the map |
| [The six offices](files/docs/shots/WaterOffices.webp) | Iro, 731 | Save 1, then F |
| [The door](files/docs/shots/WaterDoor.webp) | Iro, 740 | Save 2, then F |
| [The audience](files/docs/shots/WaterAudience.webp) | Iro, 741 | Save 2, kneel, end the year, then F and The audience |
| [After](files/docs/shots/WaterAfter.webp) | Iro, 741 | The same, the map |
| [The reign](files/docs/shots/WaterReign.webp) | Iro, 751 | Save 3, then F |
| [Three courts on their knees](files/docs/shots/WaterMap.webp) | Suy, 753 | Another campaign. Its save is not here |
| [The shelf](files/docs/shots/WaterShelf.webp) | Iro, 869 | The campaign of the saves, 118 winters after save 3 |

After a winter that you play yourself, small things can differ from the pictures.

## The saves

One campaign of Iro, seed 1011, played by the computer: it takes each find it can pay for, kneels when asked and tells the truth. `--check-save` of the finished Windows game passes on all three.

| File | Winter | SHA-256 |
|---|---|---|
| [Cinnabar-1.sav](saves/Cinnabar-1.sav) | 731 | `BBC525E895C1679B236AB73AF473EBDC1AEA92A3DB94404F770A5A942E4092DE` |
| [Cinnabar-2.sav](saves/Cinnabar-2.sav) | 740 | `1D4B22078A5539B6C3996E0EE6E989E040E4F86A446D7DCEC5E9B917D5923840` |
| [Cinnabar-3.sav](saves/Cinnabar-3.sav) | 751 | `C9A5DFE518E9ABE810872611FDBEFE9DC35C2089F4A465F143F83DFBA2186586` |

To make them again, in an assembled copy, where `BOOK` is the book that [the build](../../BUILD.md#exercising-the-model) makes:

~~~sh
humboldt run source/weave.txt =fallstory --read source --output w
humboldt run source/busiest.txt w --output t
humboldt make t --output story.hb
humboldt run story.hb BOOK "=13 1011 1 731" --memory 600000000 --steps 15000000000 > Cinnabar-1.sav
~~~

Leave out the last number and it tells the whole campaign in words.

![](brand/Tide.svg)

## The brand

<img src="brand/Emblem.svg" width="128" alt="The emblem: a gilt chair with the river up to its seat, in a round field of deep teal">

The chair with the river up to its seat. It stands beside [the seal of the game](../../docs/brand/README.md), never in place of it, and the seal keeps its red.

| File | Size | For |
|---|---|---|
| [Emblem.svg](brand/Emblem.svg) | any | Marks and small places. It reads down to 24 pixels |
| [Banner.webp](brand/Banner.webp) | 1760 × 860 | The front page |
| [Hero.webp](brand/Hero.webp) | 1760 × 860 | The same picture without words |
| [Link.webp](brand/Link.webp) | 1280 × 640 | Link previews |
| [Card.webp](brand/Card.webp) | 560 × 400 | The pack card, next to those of the other packs |
| [Finds.webp](brand/Finds.webp) | 1760 × 1000 | The eighteen finds by region |
| [Tide.svg](brand/Tide.svg) | 1600 × 64 | The line between two parts of a page |

It uses the game's own colors and lettering: [Night, Bone, Gilt, Warm, Haze, Jade and Cinnabar](../../docs/brand/README.md), Cinzel for titles and Lato inside the game. Two things are its own:

| Name | Value | Where |
|---|---|---|
| Deep | `#0f3a42` | The field of the emblem. Gilt on it, never Cinnabar words |
| The tide | `#113c44` to `#a9dcc4` | The sea pattern of the game in river colors instead of red |

His hair and the chair are the only large reds. In words he is **he**, never a monster or a boss. He asks, and he does not threaten. The tone is dry and kind, and nobody shouts.

The banner was made with [banner.py](files/art/fall/banner.py) and [brand.py](files/art/fall/brand.py). The card was made with a changed copy of the game's `art/brand/cards.py`, which is not in this folder.

![](brand/Tide.svg)

## The source

| What | Where |
|---|---|
| Rules | [fallrules.txt](files/source/fallrules.txt), [findrules.txt](files/source/findrules.txt) |
| Words | [falltext.txt](files/source/falltext.txt), [findtext.txt](files/source/findtext.txt) |
| Pages | [falldesk.txt](files/source/falldesk.txt), [findshelf.txt](files/source/findshelf.txt) |
| The second program | [fall.txt](files/source/fall.txt) |
| Trials and the storyteller | [playwater.txt](files/source/playwater.txt), [fallstory.txt](files/source/fallstory.txt) |
| Pictures as the game reads them | [catalog](files/catalog) |
| Builds | [windows](files/windows), [tailorbird](files/tailorbird), [linux.sh](files/checks/below/linux.sh), [engine](files/engine) |
| Putting it together | [assemble.ps1](assemble.ps1), [assemble.sh](assemble.sh), [main.sha256](main.sha256) |

| Built file | SHA-256 |
|---|---|
| Asset pack | `E0E5AC5B1921A515EC5D74A9C1867D574FA2AF1DB01783C507FB79DDD2A90ED3` |
| `The Cinnabar Sea.exe` | `28AB2B09107DB788F17D5232A419E08DFE685C7E1F0619F338650E4BEB543FC3` |
| Tailorbird ISO | `8DFBF91B120D6FD16D14C3C2CA381B89F223BCCD8CE13CFD900B79ED718CA658` |

Code, fonts and libraries are under the same terms as [the game](../../README.md). The old stories and what we changed in them are at [the end of the chapter](files/docs/Water.md#what-is-old-and-what-is-ours).
