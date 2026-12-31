# Banners at Supper · Release review

## Which army can I spare?

As Dais in 684, click Nacre Steps, then press **5**. Switch between the Veils of White Bowl and the Small Heirs with **[** and **]**. The target stays put. The Veils have 28 regulars. The Heirs have 25 troops of their own, a district to defend and a charter to lose. The tower needs a patron and paid recruits. Send the Heirs away and the Veils can still fight at home.

[![Dais compares the Heirs with Miro at Nacre Steps](../docs/plates/Orders.png)](../docs/plates/Orders.png)

The old grid put choosing a formation, changing its makeup and sending it across a border on roughly equal visual footing. The roster now reads like a roll call. The small plus signs transfer troops. An underline marks the selected signal. The red banner spends a seal on the march. A captain can handle the signal. Connected defenders respond automatically. Read the return when you want to see how the battle went. The replay can wait.

Open **Court → Hold feast**. Oto has put a bird carved from salt beside hot soup. Give the first bowl to the Heirs to help keep their charter in good standing. Feeding the soldiers sends supplies to the company nearest contact. Toast the visiting buyer to improve relations. Seat someone else within four years to call in a favor. Leaving spends nothing.

[![The Salt Crane and the first bowl](../docs/plates/Supper.png)](../docs/plates/Supper.png)

## What failed during development

* Charging every soldier's full upkeep to the palace kept Yun at home. In an early 32-world sample the palace spent just five court-years on the road. Sponsors now pay part of the cost of eligible home troops. The AI also weighs food and expansion differently. The [campaign comparison](FrontTrials.md) measures the combined changes.
* A battle die can belong to several armies. In 2,305 encounters the die alone was ambiguous. Both courts now keep the ordered pair of officers on each return. The observer cross-checks the earlier march, casualties and reports. No formation fought twice in one winter in the final run.
* A target could change hands while a march was on the road. The previous release left 1,141 such stale orders across the sample, including lost gates. The new run left zero.
* Keeping the cursor fixed while zooming out could move the anchored point by 165 pixels. After changing the camera clamp, the worst measured displacement was two pixels out and three in across 342 probes per direction.

## Campaign evidence

| Question | Observed on the release rules |
|---|---|
| Does an AI ruler actually open a second front? | Yes in 217 of 256 campaigns across 51,200 winters. Every kingdom did so somewhere in the sample. Only eight of 582 simultaneous court-years fell in the first age. No AI ruler opened three fronts together. |
| Who stayed home? | Of 2,407 court-years with an army away and an incoming threat, regulars could answer 206, charter troops 867 and tower watches 987. In 347 there was no connected standing force available for the most pressing threat. |
| Do the new armies fight? | Of 40,464 battles, 3,524 were launched by charter troops and 2,029 by a watch. The rest were regular attacks. Defending a home district is the more common early job for a second command. |
| Can I exploit a refused order? | The fixed Dais case compares the campaign byte for byte after an illegal second attack on the same opponent. A separate trial forces three fronts. Another 120 scripted campaigns attempted 108,336 orders, including refusals. |
| Does a feast matter? | All 45 first bowls and 135 return combinations went through the game. In 34 paired marches, feeding the troops improved all 34 forecasts and changed two defeats into victories. The comparison branch left the seal unused. Other expenditures may do better. |
| Are older saves usable? | Tested 288 E saves and opening and completed D saves. The E migrations retained 236 valid marches and dropped ten obsolete ones. Keep an old slot for an older executable. |

The AI tests use the running rules in an observer, with save and resume throughout. See [the exact workloads](FrontTrials.md), [feast tests](Banquet.md), [fifty years in every seat](high-table-ages.txt), [Lattice dependencies](Board.md) and [arithmetic checks](../proof/README.md). Scripts can detect a lost army or a wrong expenditure. They cannot tell us how often a new player will notice a patron's motives.

## Window and input tests

[The UI review](CourtUI.md) compares the placement of map tools, time and military information with EU4. It also records the independent games whose published control schemes informed negative tests. All 195 court and tab centers resolved correctly and all 360 order descriptions fit. Injected accidental invasions and camera drift both tripped the checks. Eight runs of 80 erratic input bursts produced no overlapping army nameplates.

At two tested map settings the geometric picker found all 1,437 visible district centers in each run. Foreground controls or figures owned 27 and 97 of those clicks respectively. Aim beside a marker if it covers the district you need. This remains a limitation.

On a Linux X11 desktop, F11 took a 1228 × 690 window at (26, 55) to a fitted 1280 × 800 display with bars, then restored the original rectangle. The run opened and dismissed [the supper](x11-table.png), sent [a charter formation](x11-charter.png) to Nacre Steps and loaded the save in a fresh process.

## Frame budget

Three runs of the native Linux executable, 1920 × 1080 render and output, Debian 12 under WHPX with two virtual CPUs, 2 GiB and SDL2 on Xvfb. The [log](frames-120.txt) includes the executable hash, distributions and separate draw and present times. The sweeps follow warm-up.

| Workload | Within 16.67 ms | Slowest |
|---|---:|---:|
| Standing army | 1,069 / 1,080 | 44.818 ms |
| Caravans | 697 / 720 | 34.258 ms |
| Changing pointer position and reversing wheel zoom | 712 / 720 | 38.414 ms |
| All | 2,478 / 2,520 | 44.818 ms |

There were no frames of 100 ms or longer in this sample. The virtual display measures work through SDL presentation. It cannot demonstrate locked 60 Hz on a physical display or measure input-to-photon latency.

## Scope

There are up to three sponsored commands per kingdom, one expedition per opposing court at a time. Each engagement resolves one attacking company against one defense. No combined stack battles. A tower does not supply free recruits. The game is silent. The [assembly and test guide](../BUILD.md) describes the executable and independent test entry points.
