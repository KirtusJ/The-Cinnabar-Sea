# Four homecomings

In one campaign Yun lost Red Stair in 785. Dais found desks for the children. By 812 they were guests of Hei. In 819 the exiles had 89 signatures and 87 silver, enough to hire three fleets. The shore still looked impossible. The following spring the report changed to “A contested landing.” They went home that winter.

They lost the seat three more times. The fourth landing, in 880, lasted through the final reckoning. The impatient court forked from the same first loss sailed sixteen times, returned just once and finished on the water. The difference between knowing a good place to land and keeping it is the strongest argument for playing out an exile.

## The test

[The Humboldt trial](../source/playboating.txt) answers letters with a seeded choice and otherwise neglects the opening. Ordinary delegation and all rival courts keep working. Seats rotate from Yun every fifteen seeds. Of 75 openings, 58 lost their last district with at least one spring left. Every house appeared at least once. Each of those saves went through seven continuations to the close of 883. Every branch used the same mixed clerk from [helms](../source/helms.txt) while back on land. Later displacements count too.

A player can use *Find a foothold* to identify the best eligible district. The policies use that service and the displayed forecast bands. None reads the winter roll. Active courts sell plate when cash is too short to sail and look for shelter when homeless. The patient captains wait for at least a contested landing. Bench changes are attempts subject to cash, a protector, district ownership and the seven-winter term. Some courts reach home before changing government.

| Mode and policy | Returned at least once | Median winters to first return | Successful landings / departures | Landed at the end | Manual exile orders |
|---|---:|---:|---:|---:|---:|
| 0 · Answer mail only | 0 | — | 0 / 0 | 0 | 0 |
| 1 · First legal fleet | 51 | 12 | 106 / 593 | 21 | 1,981 |
| 2 · Teach abroad | 58 | 9 | 175 / 390 | 35 | 1,850 |
| 3 · Send runners | 58 | 9 | 194 / 454 | 27 | 2,217 |
| 4 · Try ferries from winter 13 if school fails | 58 | 9 | 176 / 375 | 33 | 1,814 |
| 5 · Wait on household boats | 58 | 11.5 | 212 / 456 | 28 | 2,364 |
| 7 · Teach abroad and delegate printing | 58 | 9 | 176 / 389 | 33 | 1,219 |

Medians include successful courts only. A court can recover in the final winter. Repeated returns also count repeated losses. The 212 successes for household boats include 184 subsequent expulsions. The first 30 seeds gave 24 displacements. The next 45 trials gave 34, including three impatient courts that never returned. The two samples share rules and policy assumptions. They measure a response to a deliberately weak opening, with uneven time remaining and only one loss for Nar. They cannot establish house balance or a player's chance of winning.

## Where the player still matters

Mode 2 spent 829 of its 1,850 orders printing names. Mode 7 issued 1,018 orders and changed its standing instruction 201 times. Counting each toggle gives 34% fewer explicit instructions. Both protect 26 silver. Manual clerks print until support reaches 100. Delegates stop ordering at 85 and leave the final seal of the game alone. The different stopping rules can shift later events.

The stricter test replayed each of the 3,399 exile winters in mode 7 with that switch off and the *same* rule implemented through manual orders. After restoring the switch to its proper state, all 3,399 saves matched byte for byte. This included 801 print orders. A standing instruction can remove those clicks without giving the government an extra seal.

A useful warning came from Yun in seed 466. The school waited 45 consecutive winters without spending a seal by hand. The clerk could still change retinue, seek help or push support past the automatic cutoff. No branch in this sample exhausted every route checked in a spring. That check looks for a plausible landing, printing, emergency plate, a government change at home or another willing protector. An available order can be a poor decision. An answered letter interrupts the separate count of winters stranded. Long silences still deserve a human playtest, especially on the single imperial shore.

| Report at launch | Winter successes | Departures |
|---|---:|---:|
| No opening today | 3 | 152 |
| Little hope | 35 | 274 |
| A contested landing | 861 | 2,049 |
| A good prospect | 140 | 182 |

The first line matters because conditions can change by winter. The fleet checks the holder and the shore again after troop movements and battles. A district that changes hands costs the fleet four silver to turn back. A failed assault loses the full 26 silver, 23 support and four winters to regroup. Report bands are descriptive. Departures within a single save share opponents and a political history.

## Controlled checks

Each of fifteen forced losses also runs the following tests independently of the campaign figures.

* The school requires a protector. Six lessons produce twelve pupils, a pupil can finish a known foreign art from 99, and bringing the pupils back restores a school and eight peace. A second expulsion starts with a clean retinue.
* The imperial sponsor restores the ordinary charter or the march of Lin, Orun or Nar. Yun can recover the crown. An eligible foreign sponsor receives a pact.
* At eleven runners the shore stays obscure. At twelve it becomes visible. Their strength follows the chosen shore. The landing costs nine peace and idles works for six years. Ferries retain six silver when upkeep would otherwise consume it. After seven winters even an impoverished court can disband.
* The landing alert changes at 82. A single seal buys a single expedition. The withdrawal and defeat fixtures each resolve twice to catch duplicate costs or refunds.
* Printing can be switched without a seal. It requires a spare seal, 32 silver, fewer than 85 signatures, no fleet in transit and another year to come. One test leaves a self-supporting household without a protector, spends six and receives two in donations.
* A valid checksum cannot rescue an invalid government, impossible term, malformed shore, surplus runners, invalid switch or lingering instruction in a landed court. The campaign checks save identity at displacement, departure, return and final tally.

The 90 Lattice comparisons cover pupil count, oath, school peace, both sight thresholds and ferry peace across the 15 courts. All matched. Changing only Tao's expected oath produced a single essential disagreement at zero-based index 7.

A separate Heliograph test exercised the 15 displaced courts through the centers of their on-screen controls at 1920 × 1080. It selected school, ferries, disbandment, the suggested shore and both states of automatic printing. A second pass selected the proposed district for all 15 courts, launched one fleet each from 52 silver, toggled printing after spending the seal and reloaded the account. No duplicate launch exposed a second charge. Sampled frames showed no clipping. This was a scripted UI check, outside the campaign figures and the Linux display driver.

## Reproduction

Use the book and command variables from [BUILD](../BUILD.md). The historical campaign sample above used the integration book beginning `1fb09c00b442` and seed 1 for the opening story. Policy, catalog and rival changes can change both the displacement sample and the winners.

~~~sh
"$HB" run source/weave.txt =playboating --read source --output "$B/boats.txt"
run_exile_trial() {
    "$HB" run "$B/boats.txt" "$B/book" "$@" --allow functions --memory 900000000 --steps 150000000000
}
run_exile_trial =1 =1 =9
run_exile_trial =1 =30 =6
run_exile_trial =441 =45 =6
run_exile_trial =1 =1 =17
run_exile_trial =0 =1 =8
run_exile_trial =1 =1 =8
~~~

The three arguments are first seed, count and mode. Mode 6 runs all policies. Add ten to a single policy to print its spring log. Mode 9 runs controlled checks. Mode 8 emits the argument to Canary Lattice's `lattice_pins` with first seed zero for agreement or one for the deliberately wrong oath. Inspect `a2` for disagreements. The `lost` column counts winters from 684, `first` counts winters since loss, and zero in `first` means the court never returned.

## Later integration check

After further changes to the economy, rivals and catalog, the book beginning `bb52354061fa` gave 12 losses from seeds 1–15. Across 84 branches, the first legal fleet policy returned in 10 cases and held land at the end in three. The automatic school returned in 12, held land in 11 and took a median of eight winters to return. Its 428 repeated winters matched exactly, including 134 print orders. These are separate integration results. The campaign outcomes are useful for comparison, while the structural checks are intended as regression tests.
