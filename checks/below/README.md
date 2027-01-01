# What a stamp can buy

**The Empire Below · Controlled campaign trials**

Hei held the empire for five winters on the strength of five passenger runs. In the sixth, Suy took the throne and Hei lost its last district. The same five deliveries without a vote left Yun on the throne. Both games ended winter 736 with Hei landless.

## Three decisions to replay

Each comparison uses the same court, seed, first answer to every pending court letter and ordinary winter closes. During these short branches, leave the other court orders unused. The two later starts advance from spring 684 using the game's existing campaign routine, nPassage. [The winter record](events.csv) follows each pair for eleven winters.

| Court | What to do | What changed |
| --- | --- | --- |
| Yun, seed 7431, 684 | Send Post to Root Market. Repeat after closing the Reed Mile–Root Market canal, link 11. | Both letters arrived in 685. Closure sent the courier through Chain Mouth and its tunnel instead of Reed Mile. The canal lost all traffic for six winters, then reopened. |
| Tao, seed 7431, 715 | From exile, carry Passage to Reed Mile, Root Market, Chain Mouth, Foldwater and Slack Isle in order. Request the assembly in 720. | Tao regained one district in 720 and still held it in 725. Skipping the vote left Tao landless throughout. |
| Hei, seed 1027, 726 | From Reed Mile carry Passage to Root Market, Slack Isle, Foldwater, Chain Mouth and Red Stair. Request the assembly in 731. | Authority was 11 at the end of 730. The five halls sufficed. Hei displaced Yun, then fell to Suy in 736. |

**Is the diversion a real shortest path?** [The native router](network.txt) quoted both routing modes for all 132 ordered town pairs on Yun's seed 7431. We tested opening traffic, all 18 possible single-link closures, imperial tolls and one winter of traffic. [An independent checker](oracle.py) found that all 5,544 [quoted journeys](routes.txt) used available edges, visited no station twice and matched the minimum total quoted cost computed by Floyd–Warshall. The checker takes the game’s edge weights as given. Closing link 11 raised the cost of 28 ordinary and 46 lower-exposure journeys. Recalculation next winter can still change where a courier actually goes.

**What if the crown is strong?** Fresh Tao, seed 7431, carried Passage to Reed Mile, Root Market, Slack Isle, Foldwater, Chain Mouth, Red Stair and Goat Track. An earlier build let any landed challenger call the vote with five halls. The [revised rule](veto.csv) blocked Tao at five halls and 77 authority, then at six and 79. Seven halls allowed a vote at 81. By spring 692 Tao ruled with 14 authority.

## One letter, two buyers

[The cargo comparison](branch.csv) follows Yun, seed 7431. Use the ordinary route to Reed Mile, back to Red Stair, then back to Reed Mile. Send a single kind of parcel throughout each branch.

| First winter | Payment less purchase | Heat | Imperial authority | Reed Mile harm | Holder peace |
| --- | ---: | ---: | ---: | ---: | ---: |
| Deliver sealed | 5 | 0 | 75 | 1 | 63 |
| Sell the same letter | 18 | 4 | 67 | 1 | 63 |
| Carry Mothmilk | 18 | 5 | 71 | 5 | 56 |

The second Mothmilk shipment and the third sale of secrets were seized. On the Mothmilk route, [paying to clear heat](market.csv) before each of the last two closes cost 22 silver and got all three cargoes through. Yun finished with 136 silver and 64 peace at home. Leaving heat alone gave 132 silver and 72 peace.

The same [market trial](market.csv) lends 20 silver to Tao in exile in 715. Leaving the loan alone let the lender collect 27 in 717. Buying two pairs of stamps at 11 each left only 23 to collect. The lender emptied the treasury and voided the stamps. Peace fell from 15 to 3 and trade trust from 97 to 77. The driver checks the limit of one bargain each winter and rejects overlapping loans.

## Forty-five matched starts

[The table](results.csv) reports eight policies per seed from 3105 through 3149, with three seeds per starting court. Every run advanced through all 200 winters. The player answered court letters with the first option, used the existing questEconomy routine, and sent no crews against the whale. Each commissioned policy opened the post at the start. No player street purchases were made in the long runs. The street tests above isolate those decisions.

| Policy | Deliveries | Seized | Net courier silver | Station distress | Winters on throne |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 · Original campaign | 0 | 0 | 0 | — | 33 |
| 1 · Open post, dispatch nothing | 0 | 0 | 0 | 7.20% | 33 |
| 2 · Sealed post | 3,497 | 0 | 11,150 | 7.34% | 33 |
| 3 · Mothmilk, ordinary route | 2,417 | 2,157 | 9,048 | 40.77% | 33 |
| 4 · Mothmilk, lower exposure | 2,591 | 1,827 | 12,678 | 41.92% | 33 |
| 5 · Clinics and passage | 3,513 | 0 | 4,715 | 2.14% | 33 |
| 6 · Same, request assembly | 3,503 | 0 | 4,917 | 2.12% | 181 |
| 7 · Secrets, then ordinary post | 3,297 | 451 | 19,901 | 7.42% | 33 |

- **The underground helped carriers.** Lower exposure increased tunnel use and reduced seizure counts on 44 of 45 starts and left one level. It delivered more Mothmilk on 32, fewer on 12 and the same number on one. Station distress was higher on 25 of the 45 lower-exposure runs. The advantage for carriers did little to protect the towns.
- **Post work continued in exile.** The sealed service delivered 912 letters in winters the player ended without land. A parcel still on the road at winter 883 would count as expired, outside both the delivery and seizure columns. None did.
- **Capture and survival diverged.** Assemblies produced 41 coups, three endorsements and one restoration. Comparing policies 6 and 5, final legacy rose on 16 starts, fell on 14 and tied on 15. The campaign tallies show a route to the throne. They do not prove an advantage at the final reckoning.

**Reading the numbers.** Counts and silver are totals across each policy's 45 games. Net courier silver uses actual payments credited after the treasury cap, less parcel purchase costs including seized cargoes. Ordinary taxes, tolls and other court transactions fall outside that figure. Station distress is the fraction of 108,000 end-of-winter station observations with harm at least five. A station may have just recovered by one point after the annual harm check. Throne time counts the player's winter closes as emperor.

The intended address advances five stations per dispatch from the seed modulo twelve. If the courier is already there, the next station is tried. Route lengths and captures change departure dates and subsequent addresses. Clinics serve destinations with harm at least four. Other civilian deliveries carry passengers. Civilian and Secrets policies fall back to Post if the requested parcel cannot be sent. Policy 6 requests its one assembly at the first opportunity. The comparisons cover these scripts and starts only. Seed 3105 and the short branches also served during development.

## Reproduce

Run PowerShell 7.2+ from this directory with the expanded game source, a Windows Humboldt checkout and a new output path. The default trial builds its own book. Supply an existing matching book with **-Book** if desired.

~~~powershell
./run.ps1 -Game ../.. -Humboldt "$HOME/Humboldt/humboldt.exe" -Snapshots -Out ../pressure-proof
python -B verify.py ../pressure-proof
python -B oracle.py ../pressure-proof
~~~

Replace **../..** with the game source root. The [driver](run.ps1) makes a private source copy. It writes the six CSVs and optionally 108 ordinary game ledgers for the three paired decisions. Each branch has an opening, six pre-close positions and eleven winter closes. The **ready** files already contain that year's orders. Back up your own game before trying any generated ledger.

Run **python -B oracle.py** here to check the quoted journeys. Run **python -B verify.py** here to check the included CSVs with standard Python 3. The [checker](verify.py) checks matched keys, outcomes, count bounds and summaries. With snapshots available it also compares the saved register and campaign values to the winter record. Replaying the simulation requires the separate Humboldt run above.

The [long-run driver](pressure.txt) checked ledger fields after every winter and restored a serialized game every 50 winters. That covers 72,000 closes and 1,440 round trips. [Twenty-five invalid states](malformed.csv) were tested by changing single in-memory fields, including deactivation during a journey and after delivery. Three initially passed, a mismatched departure, an unearned hall and an excessive Post payment. After correction all 25 failed both the postal validator and the full field check. These were in-memory tests, separate from file checksum checks.

## Run identification

The final simulation driver produced SHA-256 **8A41BEF4FEDE05AD2EEE8D872537D5B4257630B82F8F66099F03DF76B7654887** for pressure.hb. The 360 campaign records in results.csv produced **92EF9C4B49B94964A5E2DAF0BA07E5A83EC62E8922E8F56289E0318EE8E54474**. Both were measured again when [displaced courts began to go home](../Whole.md#two-hundred-winters-by-hand). In the release before that, comparing every field with the earlier run after adding the permanent letter album showed a change only in ledger_check. All measured campaign outcomes stayed the same. See [the build review](../Below.md) for desktop input, art, hearings and packaged checks.
