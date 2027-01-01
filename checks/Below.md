# The Empire Below · Adversarial claim review

## Can the post change who rules, even after you lose your last district?

**Yes in these campaigns.** A courier with no territory kept earning money, gathering support and building halls. Tao returned to Peach Ford without a battle. Hei replaced Yun by a vote. This is a way back into the game, with no guarantee of keeping power or winning the final tally.

The tests below separate the effects of a single order from longer policy runs, synthetic access tests and checks of the applications. The [paired decisions, scripts and raw campaign results](below/README.md) explain how to replay the comparisons.

### Could the new openings simply award a win?

Each pair starts with the same court and seed. Both branches use ordinary campaign history. In the [winter records](below/events.csv) Tao on seed 7431 is landless before the decision in 720. Omitting the assembly left Tao in exile through 725. Calling it returned one district. Hei on 1027 won five winters on the throne beginning in 731, then fell to Suy in 736. Leaving the halls quiet kept Yun on the throne in 731. The [strong emperor trial](below/veto.csv) refused a challenge with five and six halls. Seven sufficed.

One hand-picked game says little about overall balance. Across 45 paired starts, an assembly raised cumulative time on the throne from 33 to 181 winters. The final legacy score rose on 16 starts, fell on 14 and tied on 15. Even sealed post alone delivered 912 letters in winters the player finished in exile. These results cover the published policies and seeds. The tests used the first court reply and left the whale alone.

### Can couriers ignore the empire?

Closing the pepper cut diverted Yun's bag and removed trade from that link for six winters. Of 132 directed station pairs, the closure raised quoted costs for 28 ordinary routes and 46 low-profile routes. A separate solver checked [5,544 journeys](below/routes.txt) at the game's quoted prices. It verifies routing for that winter, leaving the fairness of the prices and future congestion open.

Mothmilk carriers switched to lower exposure and lost fewer bags on 44 of 45 matched starts and as many on the other. They made more deliveries in 32 games and fewer in 12. Severe dependence still occupied 41.92% of station observations under that policy. Clinics and passage reduced it to 2.14%. Route choice helps a smuggler. The cargo itself shapes what happens to the receiving towns.

### Is a petition just a button that chooses a law?

A counting error in development skipped the fifteen office votes at a change of age. The close now counts a filed petition before locking the record. We tested three pledges for all 15 courts, each with four hearings in 733, 783, 833 and 883. Seeds were 4872 plus the court index. A second run kept each pledge but directed shipments toward another bloc.

| Script | Campaigns | Hearings | Pledge carried | Palace | Benches | Exchange |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Ship to support your pledge](below/votes.csv) | 45 | 180 | 180 | 60 | 60 | 60 |
| [Ship for a rival cause](below/opposed.csv) | 45 | 180 | 0 | 61 | 60 | 59 |

These were extreme strategies designed to test both directions. Ninety campaigns closed 18,000 winters with a reload at every hearing. In [four controls](below/control.txt) the court filed late or skipped petitions entirely. Even 50 Palace deliveries passed no law without a petition. The [independent counter](below/count.py) checks the exported totals, keys, winners and Exchange recipients. It cannot infer individual ballots from the totals.

### What can the register forget?

[The letter trial](../source/playhearing.txt) ran both choices for two letters at each of twelve stations from matching departure states. The market tests used constructed end positions to exercise each town's favor, refusals and reload. A separate uninterrupted Yun run passed through all 200 winters. The 20 most recent receipts no longer dated any of its 24 personal letters. The archive preserved the eighteen sealed letters and six sales. The browser reader showed those decisions without inventing dates.

We corrected a mismatched point of departure, an unearned hall and an excessive payment that originally escaped validation. All [25 inconsistent records](below/malformed.csv) were refused on the last run. Fourteen synthetic legacy positions from two earlier editions loaded and serialized byte for byte. The 480-byte postal area was empty in those files and in sixteen fresh starts, including the observer. A [mixed campaign for each court](below/grand-tour.txt) closed 3,000 winters with a round trip every twenty.

The 360-campaign comparison closed 72,000 winters and scheduled 1,440 serialization round trips. Its 108 snapshots matched the winter record. Disk failures, truncated files and checksums were tested separately on Windows. These checks do not certify every possible save. Keep copies of older ledgers.

## Repeat the tests

From the source root use PowerShell 7.2+, the matching Windows Humboldt checkout and Python 3. Choose fresh output directories. The full campaign matrix can take several minutes.

~~~powershell
python -B checks/below/cartography.py "$HOME/Humboldt/humboldt.exe"
./checks/below/hearings.ps1 -Out ../hearing-proof
python -B checks/below/count.py ../hearing-proof
./checks/below/run.ps1 -Snapshots -Out ../route-proof
python -B checks/below/verify.py ../route-proof
python -B checks/below/oracle.py ../route-proof
~~~

[The hearing runner](below/hearings.ps1) rebuilds its own book and uses synthetic fixtures in legacy.dat. Run the three Python checkers on checks/below to read the supplied tables without a new simulation. See [the build instructions](../BUILD.md#the-empire-below) for common tools.

## Native applications and art

These results describe the first postal build. [The Common Table](CommonTable.md) adds the ninth tab, a fourth opening and separate diagnostic builds. The [current Windows procedure](../BUILD.md#the-common-table) selects the postal drive with **-Suite post**.

[Linux build script](below/linux.sh) · [Debian notes](below/Linux.md) · [Tailorbird trial](below/Tailorbird.md) · [Reader checks](../docs/letters/Checks.json) · [Studio](../art/below/README.md)

- **Windows x64.** The packaged game passed the postal, two Ninth Mouth and 200-winter native trials. The postal trial exercised eight tabs, a dispatch, a debt, a save in transit, three openings, Tao's return and Hei's coronation. The verifier also checked frame output, input, resize, write failure, checksum rejection and truncation. All seven example ledgers reloaded in a separate directory.
- **Linux x86-64.** A second build made entirely under Debian 12 reproduced the executable. Both checks ran under QEMU with SDL's dummy display, including a 200-winter campaign, night dispatch, receipt and reload. A live Linux desktop remains untested.
- **Tailorbird OS.** The QEMU player reached the night map with a letter in transit. A separate diagnostic image passed five checks including the 200-winter baseline, byte comparison with the Windows ending, the earlier whale chapter, a sealed letter and the reopened receipt. Physical hardware remains untested.
- **Blender 4.5 LTS.** Four illuminated views came from the original canal model. The four packed BGRA plates match the source renders. The separate six-second camera shot uses 96 Cycles frames. The desktop scenes in the gallery are rendered by the game using scripted positions.
- **The Empty Address.** The browser probe checked all 48 outcomes, seven endings, ten imports, the completed archive, damaged or inactive records and 735 layout checks at fifteen widths. These are browser checks, with no physical phone test.

**Shared baseline.** The reference 57,344-byte ending on all three platforms has SHA-256 7FAA1DD321AD68B832F468A1CA81A4436B7E193C85F4A417A1B2D87A1D9FF58E. The campaign book and executable hashes are separate. The [Lattice report](below/lattice/Empire-Below.html) traces decisions to tests. Its packet check establishes citation consistency. The gameplay evidence comes from the runs above.
