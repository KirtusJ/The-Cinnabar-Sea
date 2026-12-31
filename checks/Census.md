# Census of the Cinnabar Sea

The monsoon rules produced twelve different legacy winners in 96 observer campaigns, seeds 1 through 96. Yun won 31, Lin 13 and Orun 12. Yun survived 94 campaigns and held Red Stair at the end of 73. The seat changed hands 27 times in 23 campaigns. The chronicles recorded 979 releases, 269 new charters and 197 unions.

| Through | Yun rules | Live | Bound | Tribute | Missions / 45 | Battles | Battle-free years | Peace | Empty granaries |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 733 | 96 | 12.69 | 6.29 | 0.51 | 25.67 | 22.92 | 61.92% | 69.79 | 228 |
| 783 | 92 | 10.89 | 1.34 | 0.26 | 33.42 | 63.29 | 42.17% | 73.28 | 47 |
| 833 | 78 | 9.55 | 1.19 | 0.39 | 34.99 | 103.39 | 42.48% | 72.68 | 40 |
| 883 | 73 | 8.73 | 1.34 | 0.41 | 35.95 | 139.63 | 45.67% | 73.13 | 26 |

The Yun column counts campaigns. Live courts, vassals plus marches, and tributaries are means at each close. Missions and battles are cumulative means including exiles. The last three columns cover that age alone. Empty granaries count living courts with zero rice after an account, a proxy for scarcity. There were 341 such readings in 215,369. At the final close Sen averaged 214 rice among survivors against Hei's 42. Battles ranged from 91 to 184 per campaign with a population standard deviation of 17.81. Attackers took a district in 6,064 of 13,404 battles.

## Play through the player seat

Each policy used only orders and dispatch answers, starting every court on each of seeds 1 through 8. These are deterministic scripts. Their results describe these choices, with no inference about human win rates.

| Policy | Survived / 120 | Held seat | Won legacy | All missions |
| --- | --- | --- | --- | --- |
| Works and pacts, imperial unions, no invasions | 118 | 8 | 8 | 77 |
| Break away and keep mustering for war | 87 | 12 | 9 | 37 |
| Allies and reserves before expansion | 117 | 14 | 46 | 85 |

All eight peaceful wins came from Yun, which passed 23 unions across those games. The martial policy bought 101 releases. Hei survived only 15 observer runs and finished its missions in six. With allies and reserves it survived eight of eight and won three. Hei, Miro and Ami never won as observers. Unrest never returned a district in the observer sample, though a forced occupation did trigger that rule.

## Reproduce

From the project root with Humboldt and the packed book available, run

    humboldt run game/source/census.txt work/book =1 =96 =0 --steps 40000000000 --memory 900000000

The arguments after the book select first seed, seed count and policy. Use `=1 =8 =1`, `=1 =8 =2` and `=1 =8 =4` for the three table rows. Use `=1 =1 =3` for fixtures.

All 456 campaigns closed after exactly 200 accounts. The test replayed ownership changes from the chronicle, checked capitals, identities, exile, deadlines and rewards, and compared serialized saves at all 1,824 age closes. Fixtures exercised 112 pairs of choices, 45 objective thresholds, taxes, weather, occupation, succession, charter changes, interrupted marches and exile. On seed 413, continuous and repeatedly restored games matched at all 3,000 year ends across the fifteen player seats. These checks cover simulation and in-memory saves. Disk and interface tests are separate.
