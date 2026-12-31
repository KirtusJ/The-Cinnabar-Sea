# The petitions of the first age

At Orun in 700, Ulu brought the final offer in *The Road in Fine Coats*. The contract named Kha, but Yun had already taken its seat. An early playthrough still paid Kha the diplomatic benefit. After the customer lookup changed, the same decision credited Yun. The courier in 714 found Yun too. To replay this case, take court 5, path 6 and seed 2395 in [playseals](../source/playseals.txt).

## How to run

Use the Humboldt command and build folder from [BUILD](../BUILD.md). Run from the game root. The packed book includes all three sets of seats and petitions and the five travelling companies.

```sh
"$HB" run source/library.txt catalog/basin.txt catalog/spine.txt catalog/tide.txt catalog/accounts.txt --read catalog --output "$B/book"
"$HB" run source/weave.txt =playseals --read source --output "$B/seals.txt"
"$HB" run "$B/seals.txt" "$B/book" --allow time --memory 1000000000 --steps 15000000000
```

The eight paths per court read the high bit first. Zero chooses the first ruling and one chooses the second. Seeds are 684 plus 17 times the court number plus 271 times the path number. The player script alternates between trading alliances, exploration and armed independence. It also responds to marches, pays for escorts, trains troops and reclaims lost districts. Each order goes through the production rules. Outcomes can change when the AI, the letter priorities or the catalog change.

## Playtest snapshot

This sample was taken after the customer and trust record fixes, before additional tactical dispatches. The test ran the calendar and memory ledger directly in Humboldt. Desktop input, rendering, disk I/O and the tactical dispatches are outside these results.

| Check | Observed |
|---|---|
| Campaigns reaching the end of Sluices | 120, with 17 player exiles |
| Resident letters reached | 105 of 105, across the 15 courts |
| Three-decision paths completed | 120 of 120, split evenly between local licenses and crown monopolies |
| Itinerant encounters | 471, covering all 75 visitor and host pairs |
| Effects compared against an independent table of costs and benefits | 220 of 220, including five alternate visitor decisions from reloaded states |
| Pending petitions saved and replayed | 831, each identical after the same answer |
| Archive checks after the change of age | 831 entries with their choice, actual buyer and trust change preserved |
| Full campaigns extended through winter 883 | 15, preserving their 107 early entries after the final reload |
| Active decisions in the first age | 4,385 state orders, including 110 invasions, plus 1,468 field orders and 416 escorts |

The first hearing fell in 686 to 688, the second in 688 to 693 and the final hearing in 693 to 702. Local pressure advanced 24 hearings. Other business deferred 36 past the scheduled date. Eleven reached court after the resident's home district changed hands. There were 22 short payments. The test accounts for the cost to public peace and the storage limits.

Across 37 petitions with a displaced buyer, seven involved a choice affecting diplomatic regard. Every one used the living buyer. No played case involved a domestic transfer, so two separate fixtures give Yun every district of Hei and apply both choices on the same petition. They verify that the economic effects still apply and the diplomatic matrix stays unchanged.

The sample checks the fixed three-decision structure in detail. It cannot establish that every seed leaves enough time to hear all three petitions. A court that falls early may never see its final letter.
