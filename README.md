![The Cinnabar Sea. A surveyor, palace guard and lancer before the sun.](docs/plates/Cover.png)

# The Cinnabar Sea · Banners at Supper

**[Download for Linux x86-64](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/latest/download/The-Cinnabar-Sea-linux-x86_64.tar.gz)** · [Watch the battle at Nacre Steps](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.2.0/Nacre-Steps.mp4) · [Field guide](PLAY.md) · [All fifteen courts](docs/Courts.md) · [Build](BUILD.md)

In spring 684 two parties arrive to collect the same grain. The mountain garrisons have a warrant. So do the sea captains. Both seals are genuine.

Yun owns a single district, the great lock at Red Stair. Seven vassals, three marches and two tribute ports owe the throne grain, soldiers or silver. The two remaining courts have learned to write very affectionate letters.

Choose any of **fifteen panda courts** and live with its decisions for **exactly two hundred years**. One player, fourteen computer rivals and a clock that waits for your reply. The last harvest is winter 883.

[![The opening register of allegiance in the Sweetwater Basin.](docs/plates/Opening.png)](docs/plates/Opening.png)

## Take a seat

Extract the archive into a writable folder on an x86-64 Linux desktop with SDL2. On Debian 12 the runtime package is `libsdl2-2.0-0`. Everything runs offline.

~~~sh
tar -xzf The-Cinnabar-Sea-linux-x86_64.tar.gz
cd The-Cinnabar-Sea
./Cinnabar
~~~

**Yun** has the authority to bring a vassal into the empire and just one district to lose. **Miro** can pay tribute while its divers chart the western sea. **Dais** can put an army on the road to Miro in its first spring.

| At court | In the passes |
|---|---|
| [![The emperor's first ruling on a pale bamboo register](docs/plates/Warrants.png)](docs/plates/Warrants.png) | [![Yun's standing army and the nearby courts](docs/plates/Gatehouse.png)](docs/plates/Gatehouse.png) |
| Spend two seals per year. **Enter** closes an account. **Space** starts or stops time. | **A** finds the army. Drag to pan, scroll to zoom, **Home** to see the basin and **O** to turn the globe. |

## Two roads out of White Bowl

[![Dais marches on two rivals with two independent armies.](docs/plates/Columns.png)](docs/plates/Columns.png)

The Veils of White Bowl are halfway to Nacre Steps. Oto can lead the Small Heirs south to Ladder Bend before winter, but who will guard the salt pans?

Choose a regiment with **[** or **]**. Each captain tracks a separate march, station, supplies, training and losses. The local patron can refuse an expedition. A tower can support another paid company. A captain on campaign cannot defend at home.

| Choose a formation | Inspect today's odds |
|---|---|
| [![Oto and the Small Heirs](docs/plates/Orders.png)](docs/plates/Orders.png) | [![Dais facing Miro in the war council](docs/plates/War.png)](docs/plates/War.png) |

[![The Veils and the Rope Pairs at Nacre Steps](docs/plates/Honours.png)](docs/plates/Honours.png)

In the [matched opening](design/Armies.md) at Nacre Steps, Hold sent the Veils home nineteen short. Breach took the steps by two points with the same rolls. The result appears beside the calendar. Open [the register](docs/plates/Returns.png) to replay any of the last four engagements.

## The salt crane

[![Oto serves a bird carved from salt in White Bowl.](docs/plates/Supper.png)](docs/plates/Supper.png)

The beak melts first. A small heir catches the drops on a spoon and asks whose share that was.

Each court has its own supper. Choose who gets the first bowl. Oto remembers who ate in the courtyard. The guard can carry the baskets to the front. A visitor might take a recipe home. A different guest of honor next time can bring a favor due.

## The duck has stopped

[![Ulu and the Spring Keepers bring a complaint to Orun](docs/plates/Arc.png)](docs/plates/Arc.png)

Ulu gives every officer in line at the spring a number. The cedar duck floating in his box tells him whose turn it is to water the mules. Someone has wedged it in place. Kha is waiting for its pack train.

In Sluices, each court has a local dispute that can return twice. Your rulings change who appears next and who earns the right to trade. Five unlanded companies travel the basin. Soldiers write home from the road. A promise to take in a family at the ford can turn into a school in the granary three years later.

Open **R** to trace deliveries and meet the carriers. **B** keeps private letters. **Y** opens the record of every winter. The [road charters](design/Trade.md) explain the obligations of guilds, free cities, vassals, underground societies, outlaws and households. These are local interests within the fifteen states. They have no independent diplomatic turn.

[![The twenty new residents and travelling agents](docs/plates/Companies.png)](docs/Collection.md)

## Inside the box

- [The four ages in pictures](docs/Collection.md) · [Rulers, ideas and missions](docs/Courts.md) · [House books](docs/HouseBooks.md) · [Almanac](design/Almanac.md) · [Legal compact](design/Covenant.md)
- [Basin](design/basin-roads.md) · [Western spine](design/spine-roads.md) · [Eastern tide](design/tide-roads.md) · [Portraits and tools](design/People.md)
- [Planet](art/earth.blend) · [Architecture](art/cities.blend) · [Sixty guards](art/pandas.blend) · [Twenty residents](art/residents.blend). Turn the pieces with **G**.
- [Design references](docs/Sources.md) · [Lessons from Pandaria](docs/Pandaria.md) · [Heliograph extension](engine/lens.txt) · [Emperor family sources](source)
- [Lattice board](checks/Board.md) · [Army trials](checks/FrontTrials.md) · [The high table](checks/Banquet.md) · [First-age paths](checks/PetitionTrials.md) · [Lean and Splendida](proof/README.md)
- [Controls and playtests](checks/CourtUI.md) · [Release review and frame timings](checks/SupperReview.md) · [Credits](notices/Game.md) · [First Edition archive](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/tag/v1.0.0)

This is a silent, single-player desktop game. The native surface is 1920 × 1080. F11 fits it to the current display. The renderer caches projected terrain and miniature views from the 3D scenes. The battle returns stage the resolved encounter on its actual district. Campaign orders determine the outcome. First Edition and Roads and Regiments saves can be opened and written to a new slot. Older campaign studies in `checks` describe the balance of their own build.
