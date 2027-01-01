# Six names on the way home

At the title press **U**, then **4**. Under People, press **3** to pack the mat. On Routes send the discreet Post to Red Stair. Return to court, end the winter and answer any letter with the first reply. Open **U** and press **4** for Twin Rafts. Commit the landing and end the winter. Then play again and leave the mat behind.

The [paired record](rafts.csv) starts both journeys in Tao’s court in 881. In the two outgoing ledgers only byte 52,864 differs after the 16-byte header. That byte holds the mat. Each court spends one seal and 26 silver on its landing.

| What the clerk saw | Mat left in Peach Ford | Mat on the boat |
| --- | ---: | ---: |
| Silver on arrival at Red Stair | 72 | 72 |
| Support | 71 | 79 |
| Ground score at Twin Rafts | 84 | 92 |
| Holder at the landing | Lin | Tao |
| Holder at the final close | Lin | Tao |

Eight supporters made the difference here. The ground score also depends on conditions ashore. A signed mat can still fail in a different campaign.

## Why the boat changed

The new imperial simulation changed the [original crossing](https://github.com/KirtusJ/The-Cinnabar-Sea/blob/8b6326dc4c478f7d8fb0ea38c44db426832997f4/checks/people/README.md). The old seed reached the support ceiling before the signatures arrived. The chapter still recognises seed 7460 in earlier ledgers. For new voyages we searched forward from a trial on 7593 and found a split landing at **7608**. This is a deliberately selected example. It tells us what can happen in one campaign and says nothing about how often a landing succeeds.

The [test driver](../people/tabletest.txt) plays 192 normal winters, opens the post in 876, takes the second reply at Peach Ford in 876 and 878, and then branches from the same 881 court. It reloads both branches along the way. The final row for each branch is stamped 884 because the 883 winter has closed.

## Replay the comparison

From the game source root, with Python 3 and the matching Humboldt checkout available, run

~~~sh
python3 -B checks/ash/rafts.py --hb ../Humboldt/humboldt
~~~

The check builds a fresh book and simulator, compares all 12 observations with the table and inspects 11 game ledgers. It uses a temporary folder and leaves player saves alone.
