# Armies on separate roads

## What was exercised

[Front tests](../source/fronttests.txt) runs the actual Humboldt campaign, order, save and battle routines. It does not launch the desktop renderer. The fixed cases fail at the first unexpected transition. The observer never orders a march, selects a regiment or answers a letter on a player's behalf.

From the development root with the packed book available, the following commands reproduce the two runs. The final argument selects the workload. Mode 0 runs only AI campaigns, mode 1 adds the fixed trials and mode 2 runs those trials followed by scripted player campaigns. A count of zero with mode 1 runs only the fixed cases.

```text
tool/Humboldt/humboldt.exe run game/source/weave.txt =fronttests --read game/source --output work/actualrelease.txt
tool/Humboldt/humboldt.exe run work/actualrelease.txt work/book =1 =256 =1 --memory 1000000000 --steps 115000000000
tool/Humboldt/humboldt.exe run work/actualrelease.txt work/book =1 =120 =2 --memory 1000000000 --steps 115000000000
```

The measured run used SHA-256 `F7AA7B1FA0487F8057F899A895FBFFE555E73CDAF54EFF02DF3D2DCD70943DD9` for the woven test and `6EA97D3ACF59025164DF8C6E062F4C347C7552E7BEF80806D9373841F530508D` for the book. Results below describe that build.

## The Dais trial

On seed 684, White Bowl has 28 regulars. The Small Heirs at Sour Lake have 25 retainers. Sending the Heirs against Pel leaves the regulars free to march against Miro. A second attack on Pel, even through a different gate, is refused. Both valid attacks together cost 44 silver, 38 rice and two seals. A refused order must leave the serialized campaign byte for byte unchanged. Recalling one army refunds seven rice and leaves the other on the road. Replaying the two battles from a save produces an identical state.

The other fixed trials check all fifteen opening sponsors, loss of the patron's seat, retaking it without free troops, a hostile charter, a newly paid tower guard, shared upkeep, reinforcement at 24 and 25 supply, separate drill and signal limits, personal orders surviving delegation, the last permissible year and court exile. A controlled three-front trial advances the date manually to isolate combat. The Pan End watch attacks Tao, the Heirs march on Pel and the regulars approach Miro. The trial checks that the right army loses troops and its files and seven modifiers reproduce the battle return.

## AI comparison

The control used the archived `v1.1.1` rules at `5752549083408ea9b3f8f33666f3e8fa2d27725e` with the single standing army and empty placeholders for the two unavailable slots. Both runs cover seeds 1 through 256 and all 200 years. Each campaign is saved and resumed every 25 years. A court-year counts one living kingdom at one winter close. A march at sea can appear at two consecutive closes. Battles count actual contacts once.

| Measured across the whole cohort | v1.1.1 | With separate formations |
| --- | ---: | ---: |
| Living court-years | 572,235 | 608,793 |
| Battles | 37,057 | 40,464 |
| Attacker victories | 16,806 | 19,135 |
| First-age battles | 6,291 | 5,952 |
| Marches still aimed at a lost gate or changed owner | 1,141 | 0 |
| Court-years with more than one incoming force | 2,176 | 2,340 |
| Threatened court-years with an army abroad | 3,212 | 2,407 |
| Court-years marching on multiple opponents | 0 | 582 |
| Campaigns containing parallel expeditions | 0 | 217 |
| Total courts surviving the final close | 2,216 | 2,413 |

Every kingdom attacked two enemies simultaneously in at least one campaign. That choice was uneven. The original imperial court did so in just three court-years, while court 11 accounted for 154. Only eight parallel court-years fell in the first age. No AI court sent three armies away together. Keeping troops home mattered more often. When an army was abroad and a warning arrived, the most pressing threat had a regular guard available 206 times, a charter guard 867 times, a tower watch 987 times and no connected force 347 times.

The first implementation charged the entire upkeep of every home formation to the court. In the first 32 seeds, the original imperial court survived eight campaigns and spent five court-years on the road. The revision shared the cost of eligible home guards with their sponsors and changed how the palace prioritizes food and expansion. In the full revised sample the original imperial court held multiple districts for 27,545 of its 41,076 living court-years and survived 108 campaigns. Multiple changes landed together, so the comparison does not isolate the effect of any one rule.

| Army | Attacks | First-age attacks | Identifiable defenses |
| --- | ---: | ---: | ---: |
| Regular | 34,911 | 5,615 | 26,240 |
| Charter | 3,524 | 329 | 5,275 |
| Tower watch | 2,029 | 8 | 4,932 |

The observer matches each contact to the previous winter's march, the attacker die, both casualty reports and the chronicle. It checks for a formation fighting twice in a winter. Both court books now retain both formation IDs. For each battle the observer compares those IDs, the previous year's departing formation, the winter rolls, the ledger scores and casualties. It found 2,305 cases where another formation would have rolled the same number. The stored IDs resolve these cases. The 4,017 engagements with no standing defender used the district watch. No encounter exceeded the four-sheet window and no formation fought twice in one winter.

<details>
<summary>Full observer output by starting court index</summary>

```text
Front trials pass
Living court years 608793 attacks 40464 wins 19135 first age 5952 survivors 2413
Marching 44494 threatened 42624 multiple incoming 2340 threatened while marching 2407
Armies in transit 38714 / 4024 / 2338 sea 7926 changed ownership 0
Nonempty rolls 607085 / 443676 / 400590 secondary camp orders 61305 signals 7372
Two or more rolls 551130 all three 293025 multiple rolls with noncapital posting 440704
At least two marches 582 triple marches 0 campaigns with parallel expeditions 217
Battles launched by slot 34911 / 3524 / 2029 first age 5615 / 329 / 8 beyond record limit 0 no guard 4017
Available defenders at warning 28076 / 5475 / 5124 / 3949 with force abroad 206 / 867 / 987 / 347
Confirmed defenders 26240 / 5275 / 4932 coincident dice resolved by register 2305
Empire alive 41076 under 22 rice 6542 over 98 silver 1657 more than one district 27545 survivors 108
First age parallel 8 capital warnings with no guard 396
Seat   /   marches in transit   /   noncourt   /   parallel court-years
0  1501  134  3
1  3459  517  42
2  2913  390  42
3  3722  468  37
4  1999  244  30
5  2950  343  24
6  3791  629  38
7  1882  368  32
8  2349  259  17
9  3359  342  16
10  2813  295  24
11  5003  1210  154
12  4027  503  51
13  3009  436  51
14  2299  224  21
```

</details>

## Player pressure and old saves

A second workload rotated through all fifteen player seats eight times, for 120 campaigns. It attempted 54,168 field commands and 54,168 national orders while the player was alive. Of those, 11,173 and 3,664 succeeded respectively. It covered 824 meals, 30 recalls and 184 regular, 125 charter and 63 tower musters. The random player issued 38 regular and 33 charter attacks. Its spending pattern did not produce a tower attack. The fixed three-front case explicitly exercised that path. This workload intentionally submits invalid input and checks feedback, prices and seals. It does not measure human playing strength.

During migration testing an old seed 1 save five years in failed to load after another court had taken an expedition's destination. The regression case reconstructs this old state and checks that the invalid march clears while its troops stay. A separate compatibility run used the archived writer to save 32 campaigns at years 0, 25, 50, 75, 100, 125, 150, 175 and 200. The player rotated across all fifteen seats and the observer, answering letters with alternating choices. All 288 original E accounts opened and round-tripped in F. They retained 236 valid marches and dropped 10 obsolete ones. The fixed suite also writes malformed records with fresh checksums, including duplicated targets, an impossible arrival, a false sponsor and soldiers assigned to the district watch.
