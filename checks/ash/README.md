# The Ash Interregnum · Claim review

> **A record of the separate Ash edition**, made before it shared a throne with The Water Sits Down. That edition is kept in [timelines/ash](../../timelines/ash/README.md), and its sizes and hashes belong to it. [Trials of the joined game](../TheFall.md)

[Player guide](../../docs/AshInterregnum.md) · [Offline Lattice reader](lattice/Ash-Interregnum.html) · [Project](lattice/Ash-Interregnum.lattice.json) · [Packet](lattice/Ash-Interregnum.packet.json) · [Checks](lattice/Checks.json)

This preview began with the Whole Sea game at 8b6326d. The baseline was fetched before building. The simulation and desktop probes run on copies and disposable test worlds. The demonstrations use ordinary actions and the game's own save writer. No player campaign supplied for earlier reviews was used as a test fixture.

## Publication checks

The [edition notes](../../docs/Edition.md) explain the folder boundary and the trigger. The [controls](trial-import.txt) cover three release risks that the original census missed.

- On a Whole Sea save, an immediate letter could write debt or resolve before the new register had opened. Twelve of 30 replies and 18 of 30 post-tool saves failed to reopen in the prototype. The corrected build initializes the register at the first successful write. Both answers and both tool continuations now round-trip in every house. An untouched import and a refused action leave its bytes alone. [Import test](../../source/playashimport.txt)
- An opening could appear to offer a choice even if the visitation were inevitable. Starting each of the fifteen courts at the Empty Granary, the keeper arrived on the ninth winter in fifteen waiting runs. The fifteen matching ferry assemblies prevented him. All 270 intervening winter reloads agreed. [Entry test](../../source/playashentry.txt)
- The [three playable ledgers](../../docs/ash/Three-Ledgers.zip) continue under the [same game rules](../../source/playslots.txt). Dais earned the Sixth Seal in 749 and kept it. The Lin raid produced the exact bytes of the third save. Spending the Hour ended four wars, restored one house, set truces across all 105 pairs and resisted repeat use after reload.

## Where the first assumptions broke

| Question | Challenge and result | Inspect |
| --- | --- | --- |
| Is the palace really movable? | A claimant still had Red Stair hardcoded as its military target. A different event could give away a moved divine seat. The palace orders, aid, voting, map and exception for the displaced now follow the imperial district. The conquest controls exercise both residences and both regencies. | [Political controls](trial-census.txt) · [Map checks](atlas.md) |
| Can ordinary campaigns avoid the god? | 109 of 150 ordinary scripted starts had a vacancy. Three saw Nacre. A rival calendar, restored office or river assembly can avert the visit. The ordinary policy is conservative. | [Cohort definitions](census.md) · [Rollup](summary.csv) · [Campaigns](campaigns.csv) |
| Does resistance change anything? | In matched Last Witness starts Nacre ruled at the close in 9 of 15 collector runs and 3 of 15 passive runs. All 15 direct resistance runs ended the reign. These numbers supersede the earlier tuning pass in Lattice. | [Simulation](../../source/playash.txt) |
| Can you genuinely win as a tributary? | Lin, seed 1502, reached the last winter with one district and 199 paid winters. Kha led the histories. Lin earned the civic victory under Nacre, with both accords and all 12 petitions. | [Final verdict](../../docs/ash/The-Sixth-Seal.png) |
| Does the world outside court matter? | Every home route was tested across 200 winters. Each run signed 22 replies, used 40 tools and completed two accords. Other regions remain locked before Nacre arrives. Five incoming fronts and an echo on the liberated planet were checked separately. | [Roads](trial-roads.txt) · [Regional weather](weather.md) · [Input proof](win-roads.txt) |
| Does a repeated attack automatically earn the greatest item? | The original test showed it did. The revised ordeal requires three rare tools on distinct matching tides and a personal finish within 14 winters. Thirteen of 15 deliberately prepared runs won the Hour. All 15 earned the Fang. The 30 controls earned zero Hours. | [Ordeal results](ordeal.csv) · [Driver](../../source/ashraid.txt) |
| Does the prize change the world? | In Lin's 727 continuation, the Hour ends four wars and returns one exiled house to spare land. Across winning uses the counts were 54 wars and four repatriations. The simulation checks truce length for every pair, occupation clearance, reload and play past the truce. | [Cabinet](../../docs/ash/The-First-Hour.png) · [Checks](trial-ordeal.txt) |
| Can a saved timeline survive? | The census made 11,029 byte-identical reopens across 48,000 closes. A Dais ledger from 790 resumed to 883. Ten altered political records and nine altered item or route records were tested with a recomputed outer checksum. Each demonstration was generated twice and opened in the release Windows build. | [Legacy fixture](historical.zip) · [Three continuations](continuations.txt) |
| What became of the old tests? | The post fixture expected Hei to be crowned while there was no empire. The replacement checks five halls, the recorded opening of the river kitchens and the resolve gain. The Twin Rafts comparison was re-established on seed 7608, including a one-byte difference before landing. Older 7460 receipts still work. | [Windows gameplay](win-gameplay.txt) · [Six names](rafts.md) |
| Is the build playable? | The Windows portable passed its Unicode-folder, disk, bad-save, lock and opening-frame checks. The rebuilt Linux ELF and shipping tar passed an offline Debian guest run. Windows and Linux produced identical final test ledgers. | [Windows report](win-complete.txt) · [Linux portable](linux-portable.txt) |

### How to repeat the principal tests

The scripts take a Humboldt executable and build a private interpreter driver. Run from this timeline’s directory. The default import is a checked copy of Dais in 790 from **historical.zip**. The optional **--legacy** argument accepts a separate copy of the same save.

~~~sh
python -B checks/ash/run.py --hb ../Humboldt/humboldt --workers 2 ../AshCensus
python -B checks/ash/ordeal.py --hb ../Humboldt/humboldt ../AshOrdeal
python -B checks/ash/rafts.py --hb ../Humboldt/humboldt
python -B checks/ash/petition_check.py catalog/ash.txt
~~~

In the ordeal CSV policy 0 prepares the siege, 1 collects and 2 rings without following through. Dates end in **plus_one** to reserve zero for no event. Add 683 to those fields to recover the planning winter. The civic demonstration is a campaign in progress, with eight observances at the time of saving.

The 30 court petitions have 60 replies. [Testimony](testimony.json) records the checks for eight effect columns and distinct four-step totals within each tributary chain. [Arrears](Arrears.lattice.json) is the separate narrative design review. [The field companion](../../docs/ash/The-Sixth-Seal.html) includes a civic calculator and a timing planner. Its [tests](companion.txt) cover all 15 houses and compare 480 timing cases with an exhaustive search.

### Scope

- [Windows instructions](desktop.md) and [Linux instructions](linux.md) cover the x86-64 desktop builds. The desktop compilation profile supplies 384 KiB for static program code. It works on build-local copies. The standard installed tools and player save length are unchanged.
- Linux tests used an emulated Debian system with SDL's dummy driver. Physical input, audio hardware and a live desktop compositor are outside that check. The preview includes no new Tailorbird build or installers.
- The full census, optimal challenges and branch controls serve different purposes. They establish reachability, variation and reproducibility within the specified policies. They cannot provide a human encounter rate, a perfect balance guarantee or an exhaustive statement about every seed.
- Lattice stores the initial design, challenges, revisions and evidence digests. The checked status is restricted to the named observations. The software validates the graph and its source projection. Game results come from the separate executable, interpreter and save tests.
