# Census of the Cinnabar Sea

Thirteen courts won at least once across 96 observer campaigns, seeds 1 through 96. Yun won 25. Lin and Orun each won 13. Yun survived 91 campaigns and held Red Stair at the end of 75. The seat changed hands 23 times in 21 campaigns, all after 783. The chronicles recorded 1,030 releases, 268 new charters and 159 unions.

| Through | Yun rules | Live | Bound | Tribute | Missions / 45 | Battles | Battle-free years | Peace | Empty granaries |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 733 | 96 | 12.85 | 6.26 | 0.41 | 25.16 | 22.83 | 61.83% | 69.63 | 239 |
| 783 | 96 | 11.22 | 1.02 | 0.22 | 33.20 | 63.86 | 41.48% | 74.01 | 35 |
| 833 | 80 | 9.94 | 0.76 | 0.31 | 35.02 | 107.11 | 39.23% | 73.01 | 35 |
| 883 | 75 | 8.86 | 1.32 | 0.46 | 35.82 | 144.33 | 45.13% | 73.49 | 27 |

The Yun column counts campaigns. Live courts, bound vassals and marches, and tributaries are means at each close. Missions and battles are cumulative means including exiles. The last three columns cover each age separately. Of 219,929 living court observations, 336 recorded zero rice, a proxy for scarcity. Surviving Sen courts averaged 200 rice at the end against Hei's 73. Attackers took a district in 6,165 of 13,856 battles. Campaign totals ranged from 99 to 184 with a population standard deviation of 17.43. Unrest returned just one district.

## Three ways to play

Each script used player orders and dispatch answers for every court on seeds 1 through 8. These comparisons describe the scripts and their combined choices. They do not estimate human win rates.

| Policy | Respond to offers | Survived / 120 | Held seat | Won legacy | All missions |
| --- | --- | --- | --- | --- | --- |
| Works, pacts and imperial unions without invasions | Accept both | 117 | 8 | 8 | 77 |
| Break away and keep mustering for war | Refuse both | 59 | 14 | 0 | 13 |
| Build alliances and reserves before expansion | Accept pacts only | 116 | 18 | 57 | 89 |

Yun earned all eight peaceful wins and passed 20 unions. Hei survived only 12 observer runs and won once. With alliances and reserves it survived eight of eight and won seven. Miro and Ami never won under observation. Both won with the mixed strategy.

## Decisions and deadlines

Players accepted 141 of 1,201 proposed pacts and seven of 55 patents. The decision arrived after one account in 1,194 cases, two in 61 and three in one. All offers were valid when presented. A regression test confirms that a succession dropping authority below 50 withdraws a patent before that winter's player mail.

Of 349 apprenticeships, 228 led to the book, 107 to the widows and seven to the fallen host's press. The other seven player courts fell before a reply. The earliest return was eight years. Higher-priority letters and the four-year gap between ordinary dispatches pushed 128 replies past eight years, with a maximum wait of 22.

The private register preserved all 12,514 player rulings. Each 18-byte entry matched the original letter, choice, rulers, other court, status and actual changes to the accounts. The separate sighting record identified 179 newly charted destinations. Resolving each choice again without recording it produced identical gameplay and public news. Earlier entries remained intact, including after exile. Observers kept an empty register.

## Reproduce

From the Mandate root with Humboldt on the path and the packed catalog at `work/book`, link the sources before running.

    humboldt run game/source/weave.txt =census --read game/source --output work/popprogram.txt
    humboldt run work/popprogram.txt work/book =1 =96 =0 --steps 40000000000 --memory 900000000

The three arguments after the book are first seed, seed count and policy. Use `=1 =8 =1`, `=1 =8 =2` and `=1 =8 =4` for the table rows. Use `=1 =1 =3` for fixtures, including both choices on all three fosterage returns.

All 456 campaigns closed after exactly 200 accounts. The test verified the winter date and outcome against the recorded strengths for all 63,038 battles, replayed ownership from the chronicle and checked 91,656 historical snapshots. All 1,824 age-end saves round-tripped in memory. Each 32,768-byte ledger holds 3,600 bytes of correspondence at offset 28,950 followed by 200 sighting bytes. Campaign results matched the run before private letters and winter dating.

Fixtures covered both archive endpoints, 118 pairs of choices, 45 mission thresholds, taxes, weather, occupation, interrupted marches and exile. On seed 413, continuous and repeatedly restored games matched at all 3,000 year ends across the fifteen player seats. Disk and interface tests are separate.
