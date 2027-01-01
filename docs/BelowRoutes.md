# A letter with two addresses

A child at Coal Lotus learns the price of a stamp. One side takes a letter to Peach Ford by the public road. The other side, for half as much, takes it down a shaft. Her mother buys the public stamp. Her father works the shaft.

## Reading the chart

Each station is an existing district. The opening house is a guide to the place, and a change of hands need not move the station. The drawn lines compress long journeys into handoffs between carriers. A canal line may include a portage. A tunnel line may join two cellars by way of a covered market and a drain.

| No. | Station | District | Opening house | x, y |
| ---: | --- | ---: | --- | --- |
| 0 | Red Stair | 0 | Yun | 310, 160 |
| 1 | Throat Gate | 17 | Orun | 100, 50 |
| 2 | Coal Lotus | 21 | Kha | 150, 160 |
| 3 | Nacre Steps | 25 | Miro | 50, 240 |
| 4 | White Bowl | 29 | Dais | 110, 360 |
| 5 | Goat Track | 39 | Nar | 340, 40 |
| 6 | Peach Ford | 1 | Tao | 230, 230 |
| 7 | Reed Mile | 9 | Sen | 290, 350 |
| 8 | Chain Mouth | 13 | Hei | 420, 130 |
| 9 | Foldwater | 45 | Suy | 530, 190 |
| 10 | Slack Isle | 51 | Iro | 570, 320 |
| 11 | Root Market | 53 | Ami | 450, 350 |

The 620 × 420 diagram follows the game's longitude and latitude in source/land.txt. Margins give the outermost stations room for their names. The smallest separation between station centers is 106 pixels. No two lines cross away from a station.

## The carriers' names for the lines

These are field notes for the chart. The machines in the game use the two endpoint numbers and one of three route types. Place names and occupations draw on the original cargo routes in design/basin-roads.md, design/spine-roads.md and design/tide-roads.md.

| No. | Ends | Line | A reason to remember it |
| ---: | --- | --- | --- |
| 0 | 1–2 | The mule post | At Cinder Ford, ore changes backs. Ulu still calls every mule by name. |
| 1 | 1–5 | The lost glove | Riders arriving at the hospice after dark hang a glove on the gate for the next shift. |
| 2 | 5–0 | The door post | Porters use the rings of a litter door to carry a bag of letters over Lin's Tea Saddle. |
| 3 | 3–4 | The second cord | A pearl diver's widow can send a knot over Guest Rim instead of a signature. |
| 4 | 4–7 | Orange road | Pel's Rainstairs baskets carry the salt that keeps the oranges fit for the causeway crews at Nine Bins. |
| 5 | 7–0 | The high road | The grain cart rides dry. Whoever walks beside it reads the news first. |
| 6 | 11–10 | The surety post | At Pepper Key the pilot signs for a package with a plot of beach. |
| 7 | 2–3 | Blackwater | A covered barge rides the mine outflow to Flue Hill. Pearl skiffs take the last reach. |
| 8 | 6–0 | The roof canal | Bamboo destined for the city travels in rafts tied with strips of old proclamations. |
| 9 | 0–8 | The red impression | At the imperial sluice the release order is worth exactly one turn of a gate. |
| 10 | 9–10 | The sounding | The boat from Moth Dyke carries a sounding line against next year's land dispute. |
| 11 | 7–11 | The pepper cut | Cooks under the floorboards send rice cakes to Sen. The returning skiff carries their wages. |
| 12 | 8–9 | The spar canal | A delivery of gate spars from Vel's yards waits beside the silk scales at Four Reels. |
| 13 | 2–6 | The spare tooth | Pit carpenters leave a clay jaw on the lintel. When a tooth falls out, take the long way. |
| 14 | 6–7 | The dry bin | One of the Nine Bins has a stair under its measure. No rice has ever reached the bottom. |
| 15 | 5–8 | The listening gallery | In a cold year an ear to the pipe can hear a gate open under the mountain. |
| 16 | 8–11 | The padded paddle | Under Low Ferry a nurse can cross a room by boat without waking a child. |
| 17 | 9–11 | The night jury | Below the dyke the tide redraws the lease before the ink is dry. |

## What a closure changes

Treat every link as one hop in either direction. Coal Lotus to Peach Ford takes four public or canal legs. A pit carpenter can take it in one. Across all 66 unordered pairs, opening the five tunnels shortens 26 journeys. The longest shortest route goes from five hops to four.

The most consequential single closure by pair count is the pepper cut. With every other line open, losing the pepper cut lengthens 13 journeys. Losing the orange road lengthens 12. No single failed link cuts off a station. For some closures a traveler needs six hops. These comparisons ignore prices and politics.

On the ordinary district road graph, 12 districts host a station, 36 are one road from one, eight are two roads away and one is three roads away. This measures the reach of the chart. It does not grant every district a station.

Run python -B checks/below/cartography.py from the game checkout, optionally passing the full Humboldt executable path. The optional pass weaves the actual module and compares every station and link against the independently decoded chart.
