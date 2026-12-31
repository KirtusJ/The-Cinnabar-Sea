![The Cinnabar Sea. A surveyor, palace guard and lancer before the sun.](docs/plates/Cover.png)

# The Cinnabar Sea · Roads and Regiments

**[Download for Linux x86-64](https://github.com/KirtusJ/Panda-Universalis/releases/latest/download/The-Cinnabar-Sea-linux-x86_64.tar.gz)** · [Watch the battle at Nacre Steps](https://github.com/KirtusJ/Panda-Universalis/releases/download/v1.1.0/Nacre-Steps.mp4) · [Field guide](PLAY.md) · [All fifteen courts](docs/Courts.md) · [Build](BUILD.md)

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

## One army, two fronts

[![Dais and Miro fighting at Nacre Steps in 685](docs/plates/Honours.png)](docs/plates/Honours.png)

In one campaign Dais stationed the Veils of White Bowl at Guest Rim and set out for Nacre Steps. By the time they arrived, Miro had closed ranks. The salt crews had 49 soldiers, a stock of spare veils and one signal left to send.

**Hold** sent them home nineteen short. **Breach**, against the same defenders on the same seed, took the steps by three points. Waiting an extra year for supplies gave Pel time to take Sour Lake behind them.

Try the [matched openings](design/Armies.md). Each army keeps its post, drill, fatigue, supply and balance of guards, scouts and pioneers. The war council shows where the odds come from. A victory costs real troops. The last four returns keep a replay and a note from the ranks.

| Compare three signals | Count the winning rolls |
|---|---|
| [![Dais at the frontier](docs/plates/Orders.png)](docs/plates/Orders.png) | [![War council comparing Dais with Miro](docs/plates/War.png)](docs/plates/War.png) |

## The duck has stopped

[![Ulu and the Spring Keepers bring a complaint to Orun](docs/plates/Arc.png)](docs/plates/Arc.png)

Ulu gives every officer in line at the spring a number. The cedar duck floating in his box tells him whose turn it is to water the mules. Someone has wedged it in place. Kha is waiting for its pack train.

In Sluices, each court has a local dispute that can return twice. Your rulings change who appears next and who earns the right to trade. Five unlanded companies travel the basin. Soldiers write home from the road. A promise to take in a family at the ford can turn into a school in the granary three years later.

Open **R** to trace deliveries and meet the carriers. **B** keeps private letters. **Y** opens the record of every winter. The [road charters](design/Trade.md) explain the obligations of guilds, free cities, vassals, underground societies, outlaws and households. These are local interests within the fifteen states. They have no independent diplomatic turn.

[![The twenty new residents and travelling agents](docs/plates/Companies.png)](docs/Collection.md)

## Inside the box

- [The four ages in pictures](docs/Collection.md) · [Rulers, ideas and missions](docs/Courts.md) · [Almanac](design/Almanac.md) · [Legal compact](design/Covenant.md)
- [Basin](design/basin-roads.md) · [Western spine](design/spine-roads.md) · [Eastern tide](design/tide-roads.md) · [Portraits and tools](design/People.md)
- [Planet](art/earth.blend) · [Architecture](art/cities.blend) · [Sixty guards](art/pandas.blend) · [Twenty residents](art/residents.blend). Turn the pieces with **G**.
- [Design references](docs/Sources.md) · [Lessons from Pandaria](docs/Pandaria.md) · [Heliograph extension](engine/lens.txt) · [Emperor family sources](source)
- [Lattice board](checks/Board.md) · [Campaigns](design/Armies.md) · [First-age paths](checks/PetitionTrials.md) · [Lean and Splendida](proof/README.md)
- [Input and clipping](checks/MapTrials.md) · [Linux frame timings](checks/FrameTime.md) · [Credits](notices/Game.md) · [First Edition archive](https://github.com/KirtusJ/Panda-Universalis/releases/tag/v1.0.0)

This is a silent, single-player desktop game. The native surface is 1920 × 1080. F11 fits it to the current display. The renderer caches projected terrain and miniature views from the 3D scenes. The battle returns stage the resolved encounter on its actual district. Campaign orders determine the outcome. First Edition saves can be opened and written to a new slot. Older campaign studies in `checks` describe the balance of their own build.
