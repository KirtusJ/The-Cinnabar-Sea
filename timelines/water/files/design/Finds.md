# What Came Loose

The second half of The Water Sits Down. The Empire held a great many small things in place. As it loosens they turn up, all over the basin, whether or not anybody ever sits in the chair. He is the peak of this pack. This is the road there.

**Binding contract. Times: everything compiled by 12:24, no new features after that.**

## Finds: k = 0..23

Region r = k/3 for 0..14, rarity = k%3 (0 Regular, 1 Uncommon, 2 Rare). Regions by biome(house(p)): 0 River (biome 0), 1 Hills (1), 2 Peaks (2), 3 Coast (3), 4 Ash and grass (4 and 5).
15..17 reach the whole basin (Legendary). 18..23 belong to ending k-17: 18 is **Mythic**, the only one in the game; 19..23 are World boss.

| k | using it, once | | k | using it, once |
| --- | --- | --- | --- | --- |
| 0 | rice +30 | | 9 | silver +30 |
| 1 | rice +60 | | 10 | warmth +6 with every court |
| 2 | rice +80, peace +15 | | 11 | silver +90 |
| 3 | peace +12 | | 12 | soldiers +8 |
| 4 | silver +45 | | 13 | silver +45 |
| 5 | peace +30, fame +15 | | 14 | soldiers +20, silver +50 |
| 6 | soldiers +8 | | 15 | authority +10, fame +10 |
| 7 | soldiers +16 | | 16 | rice +60, peace +10 |
| 8 | soldiers +30, fame +10 | | 17 | peace +40 |

18 **The sixth bowl** (Supper): every winter rice is at least 60 and peace +3, for good. 19 (Nine Channels): rice +8 every winter. 20 (No): soldiers +2 every winter while under 60, fame +2. 21 (Agreed): silver +8 every winter. 22 (Two Hundred) and 23 (He Was Right): keepsakes for those who stayed; they only count in the last account.
All six also count once in the last account. Finds count when they are gained (court byte 3): 3 / 8 / 20 by rarity, 15 basin, 40 world boss, **100** for 18.

## Events

Each of 0..17 comes once at most, to the player's court, as a question with two answers. 1 takes the find and costs 10 / 25 / 60 silver by rarity, 30 for the basin. 2 leaves it where it belongs: peace +4 / fame +6 / fame +12 by rarity, fame +10 for the basin.
Only a landed court, no other popup waiting, at least 5 winters since the last, not while dAsleep. A region is open if it is the home region of our house or we hold a district in it: who stays at home sees three events, who travels sees more. Regular from season 8. Uncommon from 40, after the regular one of that region was seen. Rare from 80, after the uncommon one, with 3 districts or 50 fame. One in five each winter when one is due. Basin events come first: 15 when the calendar office is shut (every court -3 peace), 16 when authority is under 20 after season 30 (every court -6 rice), 17 from season 120 or once he sits (every court +3 peace).
Using: one find each winter, from the shelf. 18..21 work by themselves.
The right ending gives its find to the player if he had a part in it: 1 always, 2 if he cut a channel, 3 if he said no, 4 if he knelt, 5 and 6 in 883 if he knelt.

The names and stories in `source/findtext.txt` follow the objects the painter drew.

## Ledger: the register, offsets in g[12][11264..]

1008..1010 owned (24 bits), 1011..1013 used, 1014 waiting event 1+k, 1015 season+1 of the last event, 1016..1018 seen events (18 bits), 1019 season+1 of the last use. Popup code (byte 15) 8 = a find is waiting. fallValid checks all of it.

## Who writes what

- rules: `source/findrules.txt`: fiYear(g), fiHas(g,k), fiUsed(g,k), fiGive(g,k), called from fallYear and fEnd/fVerdict; orders in fallCan/fallDo: **12** answer (k 1 or 2), **13** use (k 0..17).  The last page of fallDry must not see them.
- scribe: `source/findtext.txt`: fiName(k) max 26, fiStory(g,k) max 300 (events 0..17), fiTake(k) and fiLeave(k) max 30 each, fiDoes(k) max 90 (what using or owning it does, numbers from the table, preceded by nothing), fiLore(k) max 150 (one or two lines on the shelf). House names and places of the region, no gods in 0..14.
- painter: `catalog/finds.bgra`: 24 icons of 96 by 96 BGRA with alpha, one under the other (96 x 2304), same linocut look. 18 must look like nothing else in the game.
- bridge: packs finds.bgra as the third emblem slot and adds drawing op 23: icon c of that sheet at place a (top left), size 96, plain alpha.
- main: page 6, "The shelf". Ids 2780+k use, 2791? no: answers 2805, 2806; shelf select 2810+k.
- critic: trials in playwater.txt; every find, every event, save round trip; how many events a campaign sees.
