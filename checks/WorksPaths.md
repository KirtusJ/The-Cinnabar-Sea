# Who pays for a wall

Open **Estates and arts** from Court, select the silver display or press **T**. Read the expected change in the left column. The right column lets one estate take first refusal for nine years. The marks on the left tell the clerk what to do with unused orders. Receipts, teaching and the last foreign source survive a reload. Education leads to the school laws. Select a foreign district to appoint a reader if you can reach the other court.

## The point of the experiment

A poor winter should ask whether to buy grain, give the clans a claim on the next harvest or find a safer route. A prosperous one should make a campaign possible. Having to click every stall into existence makes both winters alike.

The split between public decisions and private purses took a cue from the economy in [Distant Worlds 2](https://www.matrixgames.com/news/distant-worlds-2-dev-diary-6). Patronage changing where private money goes draws on the investment rules described for [Victoria 3](https://www.paradoxinteractive.com/games/victoria-3/news/dev-diary-71-autonomous-investment-in-1-2) and its [economic laws](https://www.paradoxinteractive.com/games/victoria-3/news/dev-diary-72-economic-law-changes-in-1-2).

Carrying provisions and messages on the same waterway owes something to the [Grand Canal](https://whc.unesco.org/en/list/1443/). Travel as a means of transmitting expertise follows the [Silk Roads](https://www.unesco.org/en/silk-roads/about-silk-roads). The gap between bringing home a foreign example and having local artisans able to use it draws on the [Japan Tourism Agency's history of regional workshops](https://www.mlit.go.jp/tagengo-db/en/R4-00129.html). All costs and rates below belong to this fictional basin.

## What happens without orders

Three estates share one hundred points of influence. Their opening shares are 42, 29 and 29. The largest depends on the realm. Changing patrons takes no seal. The new appointment lasts nine winters before it can be changed. Each estate earns its own income. The patron gets an extra share each winter, the court's subscription, endorsements and the spare seals. Scarcity pushes influence toward Water, high war wear toward Banners, healthy cargo toward Quay. A finished work builds its patron's following.

| Estate | Local work | Private price | Larger foundation | Work after the third stage |
| --- | --- | ---: | --- | --- |
| Water clans | Canals | 33 | The Long Granary | Calm the district and feed a hungry court |
| Quay guilds | Market | 37 | Hall of Impressions | Restore the local intermediary and relations with a trading partner |
| Banner lords | Tower | 41 | Bronze Arsenal | Replace manpower and relieve war wear |

A charter changes all three of money, teaching and power. A majority gives the Water clans an extra rice or the guilds an extra silver. The Banner lords need both patronage and a majority to improve the supply column through political influence alone. When an active kiln has opened, Water aims for 35 heat, Quay for 60 and Banners for 95. Its danger and the cost of changing patrons make an early appointment matter to a later choice.

Each estate seeks an eligible district of its own. It accounts for capital, land, useful traffic or a hostile frontier according to its business. Investment closes under occupation, plunder or disruption. A private tower due at a besieged district in the last winter waits with its funds intact. A ruler can still pay to commission one. With no eligible local site, foundations can advance through three stages costing 89, 169 and 249 shares. The school's rank belongs to the court. The district keeps the local benefit if it changes hands. A district can display one foundation at a time. In a small realm a later foundation may replace the local mark. At full rank the estate can spend another 42 shares on recurring assistance.

**Retain** keeps the public balance. **Match** pays one share for every complete 13 above 122, up to five each of silver and rice. **Underwrite** pays one for every eight above 62, up to ten of each. The two balances are assessed separately before the school and mandate line. Each full 24 fame beyond 122 brings a petition for one endorsement. The patron takes a share and the treasury spends one fame. Every four endorsements add a point of legacy, and each foundation stage adds six.

A clerk works through the enabled orders once, paying normal prices. Buy below 22 rice at the posted price, or sell when silver is below 19 and rice exceeds 68. Next post a watch if threatened and unguarded. Finally sail if an uncharted destination is available with at least 57 silver and 52 rice before the trip. Sailing starts disabled. Each unspent seal then becomes two private shares.

## Nine arts

The workshop schedule sees neither the date nor the age. Skill starts at a different level in each discipline. Practice depends on the activity and character of the court. Earlier skills can help with later ones. Scholarship helps copying, printing, household rolls and surveying. Knowledge travels through freight, alliances, fighting and readers. Freight and allies can teach matchlocks, field cannon and survey only once the donor has mastered the art. A campaign can bring home steel and the three powder arts. Copies use the donor's opening knowledge so that a lesson cannot leap twice around a chain of allies in one winter. Events can teach directly.

A reader needs twenty points of printing, one seal, sixteen silver, and access to the capital, trade in either direction or war. She has ten winters before her return. Discovery costs fifteen regard, at a two in a hundred annual risk in peace and seven in a hundred in war. She can bring troop returns even when the other court has no useful lesson to share. Printing, pilots and survey each add two possible charts to the first two. A captain can know a route long before the court sends a ship.

The stages reported below are none, fire pots, pots with one of the two later arms, and mastery of all three. The world can reach a gunpowder ending while particular courts still lack it. There is no date fallback. The dates, donors, institutions and coexisting techniques can differ even when two courts ultimately know the same nine arts.

## Lattice review

The review ran the Canary kernels `lattice_pins` and `canary_reach` on the dependency map below. The four lines of each case store the pin input and result, followed by the reach input and result. Each pin triplet is an old revision, a new revision and a role. Role 2 marks a rule or interface and role 1 a reference. A changed pin supplies a zero in the seed vector. Each arc points from something changed to something that must be checked. The compressed row offsets and edges are in the third line. The fourth reports distances. A distance of 4294967295 is unreachable.

| IDs | Meaning in order |
| --- | --- |
| 0 to 4 | Charter, delegation, occupation, production, rights |
| 5 to 9 | Income, grants, investment, exchange, readers |
| 10 to 14 | Arts, artillery, voyages, government, accounts screen |
| 15 to 20 | AI, save, schools, kiln, garrison, founding text |

- [The first baseline](WorksCases/A0.txt) had seventeen nodes. Six changed pins reached sixteen nodes. Occupation was outside that impact set. The separate control in the transaction suite deliberately occupies an integrated district.
- [The expanded board](WorksCases/CaseActive.txt) added schools, kiln, garrison and founding text. Nine changed pins reached sixteen of twenty-one nodes. This is why changing a payment called for a save and AI check alongside the displayed balance.
- [The reader control](WorksCases/CaseReader.txt) changed only node 9. It reached exchange and the accounts screen in one step, arts and saves in two, and artillery, schools and the kiln in three. Fifteen nodes in total were reachable. Occupation, the garrison and the founding text stayed outside this set.
- [The unchanged control](WorksCases/CaseClosed.txt) reached zero nodes.

These are review dependencies chosen by hand. The kernels identify consequences of those choices. The campaigns below test what actually happens.

## Receipts and authority

In the [transaction and observer harness](../source/worktests.txt), a Dais court on seed 311 keeps the same ruler, force and weather while moving from four to seven to eighteen integrated districts. Expected household silver moves from +9 to +11 to +19 before the rest of the ledger. Seals move from two to two to three. The base is two plus the integrated count, less one per full three beyond the fourth. An occupied district no longer pays this income, and occupation also shuts its workshop. The war tests cover a [private tower held back and released](../source/playpeace.txt).

The other fixed tests reconcile net receipts with collection, repeat a forecast without changing the save, exercise the clerk with two seals and with an opt-out, catch a corrupt influence sum, pay for a reader, copy a lesson, expire the reader, change patrons at the ninth anniversary, test subscription boundaries, and fund each foundation just below and exactly at the price of all three stages. Moving the date alone to year 182 grants neither a chart nor a firearm. Direct lessons open the intervening access even there.

The [native page harness](../source/workpages.txt) used the registered hit regions and the normal tap path for all fifteen courts. It opened 135 craft views, checked the reserve columns against net changes, exercised appointment, spending, delegation and school links, bound and reloaded the charters, and sent a Dais reader from a Miro district. [Page run](WorksCases/Cpages.txt). Synthetic late Dais pages with high heat, a completed kiln and late mastery were also rendered at 1920 by 1080 for visual inspection. These are page checks. They do not measure frame time or validate every combination of localized names.

## Following the inventions

The tuning worlds use seeds 1 through 12, 200 winters each. A row counts living courts at that observation. Death, exile and return change the denominator. Some rules outside this study were being revised at the same time. Read the changes as integration baselines.

| Build | Full powder at 175 | Full powder at 200 | What changed |
| --- | ---: | ---: | --- |
| [B0](WorksCases/B0.txt) | 138 / 144 | 136 / 141 | Arms spread so fast that the last quarter already looked settled |
| [B1](WorksCases/B1.txt) | 75 / 140 | 127 / 139 | More limited transfer of the later techniques and revised funding |
| [B2](WorksCases/B2.txt) | 43 / 138 | 127 / 142 | Crew expertise travels slowly and local Banner influence matters |
| [Integrated repeat](WorksCases/Crepeat.txt) | 96 / 142 | 128 / 138 | Replayed after further work on the surrounding campaign |

On seeds 441 through 476, [B2](WorksCases/B2-fresh.txt) ended with full powder in 374 of 441 courts. After further integration, the [same 36 worlds](WorksCases/Dfresh.txt) in a 187,523-byte book snapshot produced the following.

| Winter | Live | No powder | Pots only | Pots and one later arm | All three | Worlds with all three somewhere | Worlds with mixed stages |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 50 | 521 | 521 | 0 | 0 | 0 | 0 | 0 |
| 100 | 483 | 57 | 426 | 0 | 0 | 0 | 22 |
| 150 | 438 | 5 | 248 | 181 | 4 | 4 | 34 |
| 175 | 413 | 4 | 15 | 150 | 244 | 36 | 36 |
| 200 | 399 | 2 | 13 | 36 | 348 | 36 | 28 |

At year 200 those courts had credited 2,452 of 4,663 completed works to private money. They had received 22,493 copied lessons. Those are cumulative counts for surviving courts, so they can fall when a court goes into exile. Of 68 one-district courts, one had under ten rice, two had under ten silver and one carried at least twenty wear.

Residual risks are visible. All 399 courts knew chain pumps, printing and steel by the end. Eight worlds had converged on full powder across all their living courts. The first five disciplines usually converge much sooner. A full treasury remains quite possible. At winter 175, 40 out of 413 had 250 silver. At the close it was 97 of 399, with one at the fame limit and none at the rice limit. A court that wants to keep a large reserve can still do so.

## A defensive campaign can survive

[Five policies](../source/workpolicy.txt) took the player seat once for each realm in each of two cohorts. Seed equals the first seed plus the zero-based seat. Each policy played the same pair of seed and realm for all 200 winters. All five answered pending letters with the same seeded binary rule and let the ordinary clerk use remaining seals. Each reloaded the full campaign at winters 50, 100, 150 and 200 and checked the bytes. A 201st winter had to fail.

1. **Passive** gave no explicit orders.
2. **Steward** steered the charter, adjusted matching, enabled chart voyages, paid for relief, mustered when threatened, tried to open classrooms and examinations, held an occasional feast and tried to return from exile.
3. **Envoys** also used the ordinary counterproposal through `envoysAtClose`. This can decline expensive concessions when a court has more than two districts, low wear and little cash.
4. **Reactive** additionally called `watchBorders` for drill, rest and the response to a scouted attack. It sought a watch against an incoming force and tried to reach two allies through gifts or pacts during threats or war.
5. **Proactive** also sought those allies in peacetime.

This deliberately omits offensive expeditions against neighbors, integration by union, systematic espionage, direct building orders, optimized event choices and final score tactics. A steward can still try to regain its ancestral ground from exile. The test allows up to two explicit orders per winter. Any extra seals go through normal delegation. Pacts count signings by either partner including incoming offers. Settlements count wars closed by the scripted envoys. War winters count turns with at least one war while holding land. A survivor holds at least one district at the close, even if the court spent time in exile.

| First seed | Policy | Survivors of 15 | Exile winters | War winters | Pacts | Settlements | Total legacy |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [684](WorksCases/D684.txt) | Passive | 2 | 1,607 | 543 | 35 | 0 | 688 |
| 684 | Steward | 8 | 609 | 1,550 | 90 | 0 | 5,374 |
| 684 | Envoys | 12 | 230 | 299 | 96 | 101 | 8,676 |
| 684 | Reactive | 15 | 13 | 223 | 148 | 80 | 11,119 |
| 684 | Proactive | 14 | 134 | 154 | 410 | 55 | 11,116 |
| [2027](WorksCases/D2027.txt) | Passive | 5 | 1,431 | 607 | 40 | 0 | 2,012 |
| 2027 | Steward | 11 | 646 | 1,615 | 77 | 0 | 6,785 |
| 2027 | Envoys | 13 | 94 | 395 | 85 | 118 | 9,545 |
| 2027 | Reactive | 14 | 116 | 200 | 139 | 59 | 10,321 |
| 2027 | Proactive | 15 | 0 | 75 | 422 | 34 | 11,772 |

Ignoring diplomacy can give a misleading impression of deadlock. A quiet city winter means one district left, at war, no march or incoming threat and no battle just fought. The second table in each trace first checks the longest run across the whole world. Its last three columns isolate the player. The steward spent up to 28 consecutive winters in that state in the first cohort and **84** in the second. For player winters from the fifth consecutive one onward, a signable counteroffer in at least one war was already available in 111 of 113 and 204 of 204 respectively. These checks use the displayed proposal and its normal legal and acceptance tests. They do not assume the player would like the terms. The three policies using envoys reduced the player maxima to 5, 7 and 6 winters in the first cohort and 3, 4 and 0 in the second.

Defensive preparation helped in both cohorts. Maintaining peacetime pacts cost more orders and did not always yield more legacy. **None of these 150 scripted campaigns finished first.** This is evidence against a passive score strategy in this sample. It gives no estimate of a human's chance of winning. These are matched tests with thirty distinct realm and seed pairs.

## Running the checks

Use the variables and generated pack from [BUILD](../BUILD.md), including the linked Heliograph tool for the page tests. Keep a snapshot of the book with its matching sources. Later changes in law, AI, events or the book can alter identical seeds. The cases above are development observations.

~~~sh
for name in worktests workpolicy workpages
do
    "$HB" run source/weave.txt "=$name" --read source --output "$B/$name.txt"
done
W="--memory 1500000000 --steps 240000000000"
"$HB" run "$B/worktests.txt" "$B/book" =1 =0 =25 $W
"$HB" run "$B/worktests.txt" "$B/book" =1 =12 =25 $W
"$HB" run "$B/worktests.txt" "$B/book" =441 =36 =25 $W
"$HB" run "$B/workpolicy.txt" "$B/book" =684 =0 =5 $W
"$HB" run "$B/workpolicy.txt" "$B/book" =2027 =0 =5 $W
"$HEL" run "$B/workpages.txt" "$B/game.pack" --allow functions --allow time $W
"$HEL" run "$B/workpages.txt" "$B/game.pack" =8 =92 =0 --allow functions --allow time $W --output "$B/estates.bmp"
~~~

The last command selects Dais, kiln heat 92 and the revenue page. Replace the final zero with 1 through 9 for an art, or 99 to show a closed kiln. The synthetic image sets the winter and the balances independently. Use it to check text fit and navigation only.
