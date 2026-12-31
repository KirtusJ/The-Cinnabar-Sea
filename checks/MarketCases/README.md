# Market evidence and reruns

The [study](../Markets.md) uses [playmarket.txt](../../source/playmarket.txt) as a test entry point. It is separate from the game executable. The desk makes legal orders through game functions and sets only the two policy bytes normally controlled by the estates page. [readmarkets.txt](readmarkets.txt) groups its plain text output and compares runs in Humboldt. The Lattice results are in [Pins.txt](Pins.txt). A separate [study of endowments](services/README.md) records the later changes to payments, refunds and receipts.

## What was paired

The study draws the same thirty starting worlds in every arm, seeds 3101 through 3130. Each seed runs to the end of the 200th winter. In player arms seed 3101 sits as Yun, 3102 as Tao and so on through Ami, then repeats once. The seat is the zero-based position in the batch modulo 15. To reproduce a particular row, preserve that position. The observer instead gives all seats to the AI and follows all 15.

Letter decisions for players use the parity of the same noise sample at salt 6454 for a given seed, nation and season. When choices change the available letter, the input bit stays matched. Different political histories are allowed to emerge. The policy contrast is the entire resulting campaign, including changes to enemies and the chance of exile.

| Arm | Name | Decisions |
|---:|---|---|
| 0 | observer | Fifteen game AIs. No player. |
| 1 | match | Default subscription and shortage clerk. Use the common defensive desk below. |
| 2 | retain | Set subscriptions to zero. |
| 3 | underwrite | Increase subscriptions and lower the reserve threshold. |
| 4 | escort | Also pay for an escort when a closure can be addressed that way. |
| 5 | noClerk | Leave watch delegation on. Disable rice trading by the clerk. |
| 6 | embargo | Try one open foreign supplier at a controlled stop each year when holding 55 silver and 30 rice. Start at the traditional rival. Skip a current affront and use the ordinary order vetoes. |
| 7 | unattended | Answer mail only. Leave the default clerk and private investment on. Skip the defense and return orders. |
| 8 | expedition | Use Match, then let the marshal use spare seals. |
| 9 | retainField | Same marshal under Retain. |
| 10 | underwriteField | Same marshal under Underwrite. |

The common desk considers peace terms through `envoysAtClose` and prepares the armies through `watchBorders`. It offers relief below 57 peace, musters when threatened with fewer than 70 regulars, sends a junk with enough stores and a chart to pursue, and seeks up to two allies. On exile it attempts return at the home seat, otherwise asks for support. It never explicitly commissions a local building. Its grain and watch clerks run before remaining seals become shares. Delegated voyages are off. The marshal, when unthreatened with 47 silver and 44 rice, considers a regular muster under 66 men or a reserve call. With another seal, at least 56 silver, 49 rice and 40 regulars it calls the AI's military targeting function. A refusal costs nothing.

## Captured revisions

[Receipts.txt](Receipts.txt) gives SHA-256 identifiers for the books, woven code and recorder. Local snapshots under the E-drive workspace were kept separate from the game. A later source checkout can change the result. Use the raw text here to recalculate the exact published numbers.

- **legacy** uses the 187,517-byte book and snapshot `cheap`. It starts from the same files as `flow` and restores constant asks and bids of 15 and 16, a 26-rice sale, and the old embargo. That order allowed repeated seizures up to 29 silver, cost the target three peace and granted three fame without stopping cargo. The recorder omits the crossed-quote assertion only for that control. These are isolated counterfactuals on the then-current game. They do not simulate every difference from a previous release.
- **open** uses the same book and `flow`, with equal-sized lots, weather and route prices, plus a real embargo at a settled stop. The clerk still requires at least 19 silver. `clerk` in this directory is the `fare` snapshot with only that test changed to use the current offer. Compare observer to observer and player to the same player. The trade controls jointly change prices and embargo law, so the embargo contrast cannot separate price-mediated effects from changes to the seizure rule.
- **current** uses the 188,752-byte book. The core eight arms are `nowmarket`. `fieldmarket` adds only the marshal arms and their counters. The observer variants `neither`, `treaty` and `interdict` come from copies named `nomarket`, `treaty` and `interdict`. To disable civilian passage, restrict `homeFreight` to ownership of the origin. To disable AI toll orders, skip the call to `interdict` in `deliberate`. No other runtime changes distinguish that four-way comparison.
- **paired** gives one direction per seed, greater, equal or smaller in the second arm. `current-1-3` compares Underwrite against Match. `quote-6` compares open with legacy, both using the embargo desk. `rights-only` and `gates-only` each compare with neither. `both` compares the full observer to neither. `rights-with-gates` adds rights to interdiction. `gates-with-rights` adds interdiction to rights. Each world is weighted once and proportions are rounded to the nearest hundredth before comparing. Its fifteen courts are not fifteen independent trials.
- **current/smoke** reruns arm 0 on the 195,095-byte book and the later recorder. All eleven modes also completed a single-seed check at seed 3121. These reruns and the individual-year parity checks are excluded from the policy totals. [Rerun.txt](Rerun.txt) compares normalized fields of all 1,800 observer rows. A negative control comparing the observer to the no-interdiction branch correctly stopped at the first differing value, row 16, column 6.

- **current/clink** reruns the observer with the 196,757-byte book after the ration-roll letters. Freight reached buyers in 70.41% of attempts. The rice clerk missed none of 2,147 affordable buys. Content and logic changed together, so this check does not isolate the effect of a single letter. The same starting revision anchors the later [service comparisons](services/README.md).

## Running the recorder

These commands use the workspace layout from the study. The first argument of a campaign after the woven source is the uncompressed book. The next three are first seed, count and arm. The output paths must be writable. Vary the last number for a different desk. The commands below write only into a fresh scratch directory on E.

```powershell
New-Item -ItemType Directory -Path wake/market-review
tool/Humboldt/humboldt.exe run game/source/weave.txt =playmarket --read game/source --output wake/market-review/test.txt --steps 15000000000 --memory 900000000
pass2/third.exe run wake/market-review/test.txt work/book =3101 =30 =1 --allow functions --memory 900000000 --steps 155000000000 --output wake/market-review/match.raw.txt
```

To recalculate results using the included samples, run the following from the same workspace after creating the scratch directory.

```powershell
tool/Humboldt/humboldt.exe run game/checks/MarketCases/readmarkets.txt game/checks/MarketCases/current/match.raw.txt =0 --steps 20000000000 --memory 900000000 --output wake/market-review/match.counts.txt
tool/Humboldt/humboldt.exe run game/checks/MarketCases/readmarkets.txt game/checks/MarketCases/current/match.raw.txt =1 --steps 20000000000 --memory 900000000 --output wake/market-review/match.rates.txt
tool/Humboldt/humboldt.exe run game/checks/MarketCases/readmarkets.txt game/checks/MarketCases/current/match.raw.txt =3 game/checks/MarketCases/current/expedition.raw.txt --steps 20000000000 --memory 900000000 --output wake/market-review/current-1-8.txt
```

For the later-book verification, mode 4 compares seat identities, periods and all observed counters. The two additional marshal counters are zero on the observer in both revisions.

```powershell
tool/Humboldt/humboldt.exe run game/checks/MarketCases/readmarkets.txt game/checks/MarketCases/current/observer.raw.txt =4 game/checks/MarketCases/current/smoke.raw.txt --steps 20000000000 --memory 900000000
```

## Reading the sheets

One raw row covers one seat in one fifty-winter interval. Grouped sheets give the whole sample, periods 1 through 4 and then each nation over all periods. Counts add across the interval, including repeated exposure to a stock. Only `landed`, `legacy`, `size` and `arms` are endpoint levels. The last means steps in powder technology, while `men` counts troops. The whole-sample endpoint is the fourth close. Older observers predate the foreign-origin and expedition counters. Missing trailing fields are padded with zero in the grouped files.

In rates sheets proportions are in hundredths of a percentage point. An entry of 6961 means 69.61%. Means are in hundredths of the stated unit. An entry of 104 for `sellerAg` means 1.04 silver per account. Counts, including `bills`, `close`, `works`, `deeds`, `landed`, `legacy`, `escorts`, `clerk`, `aidCost`, `canBuy` and `missedBuy`, are unscaled integers. A calculated rate of −1 marks a zero denominator.

| Observation point | Fields and interpretation |
|---|---|
| Before the annual close | `opening` counts landed quotes after player orders. `ask`, `bid` sum quotes whether taken or not. Fair, rain, flood, sun, lean and rich pairs give counts and ask sums. Lean is below 25 rice, rich at least 95. `openpass` tests the road then. |
| Orders | `sent` counts player escorts. `bans`, `seized`, `wasOpen`, `cut` record successful embargo orders, the target's lost silver, previously open roads and immediate closures. `clerk` counts completed delegated grain trades. `needsBuy`, `canBuy`, `missedBuy` consider only delegated seals with grain enabled. The buy and sell quote sums cover executed clerk trades, excluding self-directed AI trades. A court removed between orders and accounts can contribute a trade but no stamp at tally. The reader checks the discrepancy against the number of departing courts. |
| Settlement | `bills` counts landed treasuries immediately before tally. `netAg`, `netRc` sum the posted annual change after grants and obligations. `earnedAg`, `earnedRc` apply the 0–250 limits. `overflow` and `unfunded` count units above and below them. Other stock changes, such as orders, pillage and letters, are outside this ledger. `forecastDisagree` counts a change to either expected figure between the first quote and tally. `forecastGap` adds both absolute errors. |
| Armies | `wages`, `rations`, `garrisonAg`, `garrisonRc` are account charges. `warAg` and `warRc` are combined charges in accounts with an active war. `occ` counts occupied districts per account. `expeditions` and `extraMusters` count successful spare-seal marshal orders. |
| Construction | `works` counts new recorded local works and `deeds` the subset from estate accounts. Water, Quay and Banner correspond to irrigation, market and tower. Direct costs are silver. Private costs are shares. `projectCost` sums foundation stages of 89, 169 and 249 shares. `aidCount` counts services at 42 each. `aid` counts winters with any service. `spill` counts subscription units above the selected account's remaining headroom before fame or the year's private deposit. |
| Freight | `pass` and seller receipts are sampled at the account. `receive` counts landed sellers at the post-battle road check. It equals `delivered` plus all eight failure types. Explicit toll orders take precedence. For disputed roads the breakdown is inaccessible origin, unsettled stop, then contested middleman. `barredOther` counts another seller's unloads barred by the tracked court. `guardedAlive` counts paid convoys where the seller survives to unloading. |
| Arrival | `benefit` counts immediate changes from applying cargo to the actual buyer in game order, including self-deliveries. `usefulPct` divides by successful arrivals and `realizedPct` by all attempts. `foreignOrigin`, `rights`, `released` and `usefulReleased` form a narrowing sequence from foreign control to realized benefit. |
| End of winter | `close` counts landed courts after combat, exile returns and mail. `broke` and `short` count balances below ten and `capAg`, `capRc` exact 250. `land` is measured earlier, at the account, using integrated districts. Active buildings can be fewer than the physical stock when recently taken. |

### Checks on the observer

The independent recorder mirrors the sequencing of `years`, `policyYear` and `routeYear` so it can sample before and after orders, allocation and actual unloading. The main game performs the decisions, accounting, fights and settlement. Every fiftieth winter the recorder clones the full save before closing, closes the clone through production and compares the entire serialized result. It also checks the 200th close, no 201st advance, save invariants, freight partitions, ordered and private works, and limits on deposits. The separate `everywinter` copy repeated this test on all 1,800 closes of seeds 3101–3103 in arms 0, 1 and 6. Keep the three mirrored loops synchronized if the game changes.

### Lattice review

[Pins.txt](Pins.txt) records calls and kernel outputs. The first pin set covers sale lot, observed maximum ask and minimum bid, maximum seizure, gate term, immediate closures and blocked unloads in the embargo arm, the clerk's old threshold, mature service price and campaign length. Its first five essential changes and two changed observations called for reruns. The unchanged clerk threshold deserved a separate control once prices moved. The second pin set tracks skipped affordable purchases, shipments using civil rights, AI embargoes, denied unloads, reporting periods, campaign years and storage limit.

The directed dependency map uses the following indices in order. Grain quote, gate and access rights, clerk, seller accounts, unloading, estate funding, reserves, standing forces, war, disputed route, campaign result, comparison, rendering. The first traversal starts at quote and rights. A control cuts the outgoing rights edges and seeds only that isolated node. The third traversal follows the clerk alone, the fourth follows the revised rights and clerk together. The latter reaches twelve nodes and excludes rendering. Reachability records the intended scope of regression work. It does not establish the direction or size of the effect. The paired observations do that for these seeds.
