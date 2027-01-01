# What fits under a letter?

From this directory, inspect the recorded results with Python 3. Rerun them using PowerShell 7.2+ and Humboldt, pointing Game to the game repository and Out to a new scratch folder outside that tree.

```powershell
python ./verify.py
./run.ps1 -Game /path/to/game -Humboldt /path/to/humboldt -Out /path/to/trial
python ./verify.py /path/to/trial
```

The runner copies source files, builds the story book from the catalog and weaves a separate Humboldt entry point. Supply `-Book /path/to/stories` to reuse a current book or `-Refresh` to reuse an output directory. Supply `-Modes risk,wake` for a quick probe. The Python checker expects all seven tables. The test suite uses saved campaign state in memory and leaves player saves alone.

## What the clerk saw

In 722, Tao's exiles sent a letter from Peach Ford to Foldwater. Their support reached 86. Sending the neighbors' parcel with it raised that to 93. Packing a keepsake as well brought support to 100. Foldwater's dependence fell from two to zero and the recipient's peace rose from 90 to 98. The broker's route left 64 silver instead of 53 and cost six trust.

Heat makes a difference immediately. Yun carried Mothmilk to Reed Mile, came home with Secrets and had nine heat. The ordinary letter arrived. Either back room parcel was seized on the first leg. Buying a clean coat consumed that winter's market action. The following winter both alternatives arrived. At the opposite end of the campaign, a cordon after dispatch turned a successful 883 letter into a lapse. The post records code 2 for expiry, code 1 for seizure. The household remembers a failed job in both cases.

## Seven tables

Mode 0 is low-profile sealed Post. Mode 1 takes the broker's parcel. Mode 2 takes the neighbors' parcel. Each comparison begins from identical serialized state. The driver checks that a second dispatch, bad requests and conflicting market purchases leave the ledger unchanged.

* **journeys** has 96 rows from Yun 7431. Visit each of twelve origins separately, answer two invitations, wait for the keepsake and compare three deliveries with and without it. The two extra rows per origin set heat to nine deliberately. Both parcels fail and the gift remains packed. The recipient's peace is measured after the winter closes. Root Market to Red Stair with both kindnesses gained seven points, one less than the other paired increases.
* **exile** repeats those eight cases after 31 years as Tao 7431. The ordinary comparisons reach Foldwater in three legs. One extra point of support would exceed the cap.
* **counter** tests 18 deliberately inconsistent states during and after delivery, including erased or contradictory market payments. All three columns should be zero. The game rejects each through the job validator, the whole campaign validator and a serialized reload.
* **roll** revisits Red Stair after each return from Reed Mile. Both choices stay closed after the first receipt falls out of the twenty-entry journal.
* **risk** tests the seven real routes described above without setting heat by hand.
* **cohort** runs fifteen seeds (5415–5429, seat = seed modulo 15) with all three policies through 883. The courier takes each origin once, repositions by ordinary Post to the lowest unvisited station when necessary and then retires. The Post control visits matching destinations. The court chooses the first letter answer, runs questEconomy, leaves the whale alone and reloads every fifty winters.
* **wake** records four first-wake victories with at least 110 personal power by winter 707. Alternate letter answers by season parity, match the tell every bell and run questEconomy each winter. The bids column uses 1 for Harpoon, 2 for Evacuate and 3 for Ransom. The first-wake probe measures eligibility. The separate inventory trial below tests ownership and use.

## Can the broker buy a campaign?

Aggregate results over fifteen campaigns per policy. Lost counts postal losses, including any repositioning. Harm sums all stations after each of 200 winter closes. The other columns are totals across courts at the indicated dates.

| Policy | Lost | Silver after 40 closes | Trust after 40 closes | Harm | Landed at end | Final legacy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Post | 0 | 3,040 | 1,474 | 35,169 | 7 | 6,005 |
| Broker | 14 | 3,135 | 1,374 | 36,328 | 9 | 7,746 |
| Neighbors | 17 | 3,104 | 1,482 | 31,218 | 8 | 6,630 |

The broker earned eleven extra silver on each successful matched delivery. By turn 40 its courts collectively held 95 more silver than ordinary Post, and they ended with the most legacy. Before [displaced courts went home](../Whole.md#two-hundred-winters-by-hand) the same seeds gave 54 less silver, and the neighbors finished first. One small change in who sits where was enough to turn the order round. Fifteen campaigns cannot rank the three. The comparisons at individual stations isolate the immediate payoff more cleanly.

## From a wake to a usable relic

Run **items.ps1** with **-Book** set to a current compiled story book and **-Out** to a fresh directory. It uses the same legal court orders and seal budget as the wake comparison in source/playninth.txt. The three ledgers are written as Lantern.sav, Glass.sav and Crown.sav. They contain a charter and an eligible, unclaimed relic. A victory requires eight personal orders and 110 power for the corresponding piece. Personal orders can support another flag.

In [all fifteen ownership trials](items-all.csv) a purchase or reward was saved, used, reloaded and immediately requested a second time. The second request was refused. The two legendary pieces, the lantern and the tide glass worked again after twenty-five winters. The third relic is available in 868 in this trajectory, with sixteen turns still playable. The court used it, then the game ended before a recharge. The trial checks [all twelve gifts](items-gifts.csv) separately. It also [refuses records](items-damage.csv) that assert an unsupported gift, spoils or an unsupported use. The old tail mutation now runs the job and inventory validators together.

The original tuning and holdout data in checks/ninth covered six policies. The four earliest qualifying seeds above are examples. Across both datasets, 26 of 1,080 wakes met this deterministic condition. All were in the 360 attempts following the tell. The share is conditional on campaign policies. A player who never sends a crew cannot win a relic.

This is a structural save reader. It checks dates, the latest purchase, neighborhood delivery and wake receipts. Old market history cannot be fully reconstructed from one save. Only the last twenty postal journeys are retained.
