[![The Cinnabar Sea · The Ash Interregnum · A timeline of the fall](docs/ash/Six-Seals.svg)](docs/AshInterregnum.md)

<p align="center"><b><a href="#play-this-timeline">Play</a></b> · <a href="docs/AshInterregnum.md">Campaign guide</a> · <a href="docs/FiveRoads.md">Five Roads</a> · <a href="docs/ash/The-Sixth-Seal.html">Offline companion</a> · <a href="docs/ash/Three-Ledgers.zip">Three saves</a> · <a href="checks/ash/README.md">Tests</a></p>

# The Ash Interregnum

*The ferryman keeps two books now. In one, the year is the ninth of the empty throne. In the other, it is the first of a debt his grandmother swore she paid.*

[![A child and a pilot row between the ministries. Nacre bends down to hear them.](docs/ash/The-Last-Census.png)](art/ash/README.md)

**The Last Census.** Five red seals for the roads of the Empire. The sixth, below the boat, belongs to the people.

## Play this timeline

This folder holds the complete **Ash desktop preview** for Windows x64 and Linux x86-64. It has its own source, assets, controls, tests and build recipes. You can copy this folder out of the repository. No files from a sibling timeline or the parent game are needed. The root game and the released v1.4.0 downloads do not launch this edition.

Start a terminal **inside this folder**. Use [Humboldt 0.6.0 at 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c) with its matching source directory. The commands assume that Humboldt sits beside the copied Ash folder. Substitute its path if installed elsewhere. Give each build a fresh output directory.

**[Windows · PowerShell 7.2+](checks/ash/desktop.md)**

~~~powershell
./windows/build.ps1 -Humboldt ../Humboldt -Out ../Ash-Windows
~~~

Open **The Cinnabar Sea.exe** in the new **Ash-Windows/Play** folder.

**[Linux · GNU binutils and SDL2](checks/ash/linux.md)**

~~~sh
sh checks/ash/linux.sh ../Humboldt ../Ash-Linux
cd ../Ash-Linux
./Cinnabar
~~~

On Windows, saves live beside the executable. On Linux they live in the launch directory. Use a separate writable folder for each edition. Bring a **copy** of a Whole Sea campaign if you want to carry it forward. Keep the original for its old reader.

## Three doors and the long way round

| At the title | The first decision |
| --- | --- |
| **Enter** · Spring 684 | A letter from home awaits under **J**. The Empire may outlive you. |
| **X · 1** · The Empty Granary | Nine winters before the visitation. Will you pay the watch and bind the ferries? |
| **X · 2** · The Last Witness | You owe tribute. Choose Dais and press **W** to hear a witness. |
| **X · 3** · Borrowed Robes | Your soldiers hold the palace. Where will your household sleep tonight? |

During a campaign press **X** for the register, **J** for the roads or **I** for relics. Press **T** inside those pages to forecast the next five winters. **Esc** returns. **Enter** on the globe closes a winter.

[![The three openings, with the fifteen court seals](docs/ash/Openings.png)](docs/AshInterregnum.md)

## A letter from each shore

Snow climbs the High March. Bells hang above the foundries. The orchard keeper has begun to number the fruit. In Sweetwater a shell opens where yesterday a child drew water. A court can move out of the path of a tide. The family that drew the water still lives there.

| The High March | The White Coast | The Orchards |
| --- | --- | --- |
| ![Snow above Lin](docs/ash/High-March.png) | ![The hanging bells](docs/ash/White-Coast.png) | ![The numbered harvest](docs/ash/Orchards.png) |
| **The Outer Tide** | **Sweetwater** | **The capital** |
| ![The wave](docs/ash/Outer-Tide.png) | ![Open shells](docs/ash/Sweetwater.png) | ![Eight houses pay Nacre](docs/ash/Eight-Tributaries.png) |

The [Five Roads](docs/FiveRoads.md) have 37 letters across the fifteen courts. Your home changes who writes. The tool you carry can become a private advantage or a resource shared by three houses. A charter reaches all fifteen, including exiles.

## Open a ledger

The Windows build includes [all three saves](docs/ash/Three-Ledgers.zip). On Linux extract the three files beside the game and launch from that directory. Use an empty folder to avoid replacing your own slots. Press **S** at the title and load a ledger.

1. **Dais · 730.** Forty-five tax boats have gone out. Four more observances can earn the Sixth Seal. A civic victory can survive exile and a living god.
2. **Lin · 714.** Five rare tools and a silent bell. The keeper will raise the price of tribute if you ring it. [Read the rules](docs/AshInterregnum.md#the-cabinet) before you choose.
3. **Lin · 727.** The hourglass is full. In the cabinet, press **3** twice to spend it. You may want to wait.

<details>
<summary>Two endings from the playtests · Spoilers</summary>

[![Kha leads the histories. Lin earns the Sixth Seal.](docs/ash/The-Sixth-Seal.png)](docs/ash/The-Sixth-Seal.png)

*Winter 883.* Kha leads the histories. With one district and 199 winters of tribute, Lin wins the Sixth Seal. Nacre still rules.

[![The First Hour in the relic cabinet](docs/ash/The-First-Hour.png)](docs/ash/The-First-Hour.png)

*Another Lin, another history.* Three chimes across twelve winters. One use of the First Hour ends four wars and brings an exiled court home. The water still tastes of salt.

</details>

## Catalogue

| Entry | Contents |
| --- | --- |
| **Ash · Desktop preview 1** | Alternate imperial history built from [The Whole Sea, 8b6326d](https://github.com/KirtusJ/The-Cinnabar-Sea/tree/8b6326dc4c478f7d8fb0ea38c44db426832997f4). [Edition and triggers](docs/Edition.md) |
| **The Sixth Seal** | Download [the single HTML file](docs/ash/The-Sixth-Seal.html) and open it offline. It contains fifteen itineraries, an observance calculator and a tide planner. |
| **The Last Census** | [Blender scene](art/ash/LastCensus.blend) · [Generator](art/ash/last_census.py) · [Art notes](art/ash/README.md) · [Plate checks](checks/ash/plate.json) |
| **The record** | [Review](checks/ash/README.md) · [240 campaigns](checks/ash/census.md) · [45 raids](checks/ash/ordeal.csv) · [Lattice reader](checks/ash/lattice/Ash-Interregnum.html) · [Credits](notices/Game.md) |

The Windows portable is unsigned. Linux was tested in an emulated Debian 12 system with SDL’s dummy video driver. This preview includes no installer or Tailorbird build.
