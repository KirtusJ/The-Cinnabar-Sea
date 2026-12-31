![The Cinnabar Sea. Miro's surveyor, Yun's palace guard and Ami's lancer stand before the sun.](docs/plates/Cover.png)

# The Cinnabar Sea

**[Download the Linux game](https://github.com/KirtusJ/Panda-Universalis/releases/latest/download/The-Cinnabar-Sea-linux-x86_64.tar.gz)** · [How to play](PLAY.md) · [All fifteen courts](docs/Courts.md) · [Gallery](docs/Collection.md) · [Build from source](BUILD.md) · [Campaign trials](checks/Census.md) · [1,000 more histories](checks/Afterword.md)

In the spring of 684, two parties arrive to collect the same grain. The mountain garrisons have a warrant. So do the sea captains. Both seals are genuine.

Yun owns a single district, the great lock at Red Stair. Nearly every court in the Sweetwater Basin owes it grain, soldiers or silver. The rest have learned to write very affectionate letters.

Choose any of **fifteen panda courts** and live with its decisions for **exactly two hundred years**. One player, fourteen computer rivals, a turning world and a clock that waits for your reply. The final harvest is winter 883.

[![The opening register of allegiance. Seven vassals in warm shades, three gold marches, two tributaries and two independent courts around the one-district empire.](docs/plates/Opening.png)](docs/plates/Opening.png)

## A first campaign

Download the archive above. On an x86-64 Linux desktop with SDL2 installed, extract it into a writable folder and launch from there.

~~~sh
tar -xzf The-Cinnabar-Sea-linux-x86_64.tar.gz
cd The-Cinnabar-Sea
./Cinnabar
~~~

On Debian 12 the runtime package is `libsdl2-2.0-0`. The game runs offline. No engine installation or account is required.

Try **Miro** on the west coast. Pay tribute, send a junk out beyond the Rain Teeth and give Orun a reason to defend you. The salt merchants next door will come for Nacre Steps. If you lose the capital, look for the new seat of your court before you give up.

If you want a fight, take **Hei**. Two [replays on the same seed](checks/Playbasin.md) put its host at Red Stair in winter 712. One lost by a point. The other took the empire.

Or take **Yun**. Feed the border posts, cultivate a reliable vassal and build enough authority to bring its districts under the seal. Every succession gives your rivals an opening.

| In the basin | At court |
| --- | --- |
| [![The house map and annual accounts](docs/plates/Court.png)](docs/plates/Court.png) | [![The frontier and the captains ask for the same grain](docs/plates/Warrants.png)](docs/plates/Warrants.png) |
| **Tab** changes the map. Drag to turn, scroll to zoom, press **Home** to find the basin. | Spend two seals a year. **Enter** closes one account. **Space** runs or pauses time. |

## A letter can outlive a kingdom

In one playtest, Miro sent a cousin to a printer in Dais in 715. Yun absorbed Dais in 721. Two years later the cousin came home carrying the master's press. It was still set for a coronation.

Other histories brought back a book of river engineering or a bundle of widows' claims. The game checks who survived and what you asked her to do. **B** opens the original letters and the rulings you entered in red. There are 118 authored dispatches across the courts and their circumstances. You will see a fraction of them in one reign.

[![A Gate in Exile. The family correspondence still shows the apprenticeship eight years earlier.](docs/plates/Gate.png)](docs/plates/Gate.png)

## The table turns

The western cones cast a rain shadow. The southern farms live by the returning monsoon. The old empire collected its fortune where the barges met a step in the river. Then sailors began copying tables of the wind.

Each of the four ages gives each house its own idea and a new field miniature. The fifteen courts make three public promises apiece. A player can keep a charter, negotiate release, go to war, sail to the eight distant anchorages or claim the imperial seat. Capturing Red Stair dissolves the old bonds. The winner is the surviving house with the greatest legacy at the end of 883.

[![The fifteen field guards in the Age of Sluices](docs/plates/Sluices.png)](docs/Collection.md)

**Y** replays every completed winter. Here, in a different Miro game, the former tributary seized Red Stair in 874. Yun survived in the west. Read the [seven Miro campaigns](checks/Playmariner.md) or compare [456 simulated histories](checks/Census.md).

[![Winter 883. Miro holds Red Stair and seventeen districts. A ribbon charts each court's land through two hundred accounts.](docs/plates/Atlas.png)](docs/plates/Atlas.png)

## Inside the box

- [Every court's ruler, ideas, missions and uniform changes](docs/Courts.md)
- [The world's almanac](design/Almanac.md), [legal compact](design/Covenant.md), [basin](design/basin.md), [western spine](design/spine.md) and [eastern tide](design/tide.md)
- [Design sources](docs/Sources.md) and [what we learned from Pandaria](docs/Pandaria.md)
- [Planet](art/earth.blend), [architecture](art/cities.blend) and [sixty guards](art/pandas.blend) in editable Blender scenes. Open the rotating collection with **G**.
- [Humboldt sources](source), [Heliograph integration](engine) and [the four ages in pictures](docs/Collection.md)
- [Lattice baseline board](checks/Board.md), [review and limitations](checks/Review.md) and [component notices](notices/Game.md)

This first edition is a silent, single-player desktop strategy game. Its 3D figures are posed game pieces. The game runs on an annual clock and renders a 1440 × 900 logical surface. Windowed mode is recommended on small screens. [On a virtual display without a window manager](checks/Afterword.md), the F11 transition can crop the map. The project uses the original repository address **Panda-Universalis**.
