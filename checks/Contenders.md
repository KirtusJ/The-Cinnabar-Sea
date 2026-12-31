# Claim review for the three petitions

## Reproduce

Weave [playwarrants](../source/playwarrants.txt) against the same source tree as the desktop and run it with the current book followed by the three inputs below. Each run is deterministic for its source snapshot, book and seed. These snapshots were taken during concurrent development. A later war, industry or letter revision can change a seed's outcome.

| First seed | Count or spring | Mode | Output |
| --- | --- | --- | --- |
| 1 | 0 | 0 | Staged tests only |
| 1 | 48 | 1 | Full observer cohort, origins and settlements. Mode 0 suppresses individual stories. |
| 1 | 2 | 2 | Two seeds across all 15 playable courts in each of two policies |
| 1 | 0 | 3 | Lattice pin input rows for all three chairs |
| 1 | 95 | 4 | Yun expedition trace. RESTORED requires prior loss of every district and a later oath. |
| 25 | 884 | 5 | Binary spectator state after winter 883. Direct output to a separate file. The number denotes the following spring. No playable year 884 exists. |

For example, with the executable paths and output directory set for the build, the observer sequence is

```sh
"$HB" run source/weave.txt =playwarrants --read source --output "$OUT/warrants.txt"
"$HB" run "$OUT/warrants.txt" "$BOOK" =1 =48 =1 --memory 1000000000 --steps 115000000000 --output "$OUT/claims.log"
```

Mode 5 first reloads and verifies the exact save bytes. The test modules stay outside the game payload. The production module uses a 54-byte reservation at offset 24522 and eight already reserved bytes in each of 15 throne records. Old saves begin with those bytes zeroed.

## Can the protector be stopped?

In a staged peaceful court the agenda remains closed. A paid commission for Hei can win the first chair. The funded war test checks the regency transfer, one usable reserve, conversion to a pact without duplicate aid, and a strong crown shutting down the toll and attack. A weakened, deliberately exposed lock still needs a real paid march after the contender leaves the bond. No council vote transfers a district.

Other fixtures cover a duplicate order with byte-identical state, spending and cooldowns, honest withdrawal, betrayal and refusal to readmit a recent traitor, 3/5/7 lobbying, old signatures through succession, a five-entry settlement window, a peaceful concession, port relief and expiry, refusal to invent a maritime claimant, and distinct offices after a staged last-winter capture. Malformed ledgers with duplicate leaders, duplicate founders, a score above 100, a nonexistent name or a commission dated too far ahead are rejected. A separate staging of the Oath buys an expedition, lands Yun in favourable circumstances and requires two sponsors and the ordinary authority, peace and silver tests. Another loss voids the coronation.

## Can money buy the crisis?

The paired controller answers letters, seeks relief under 53 peace, musters under 40 troops and petitions or attempts a homecoming in exile. Its second policy also spends real seals on becoming a candidate, backing an existing position, seeking unity or pledging. Neither policy attacks on the map. Both leave spare seals to domestic administration. This isolates the value of office seeking for a narrow controller. Human strategy and difficulty require a wider test.

| Sample | Paid campaigning | Meetings chaired / opened | Settlements won by chair / all | Player alive at close | Legacy wins |
| --- | --- | --- | --- | --- | --- |
| B6 flat +7 | No | 7 / 76 | 0 / 72 | 14 / 30 | 0 |
| B6 flat +7 | Yes | 47 / 96 | 42 / 88 | 15 / 30 | 0 |
| B7 backing matters | No | 7 / 75 | 0 / 70 | 9 / 30 | 0 |
| B7 backing matters | Yes | 46 / 100 | 36 / 93 | 14 / 30 | 0 |

The world and book were held fixed across B6 and B7 except for the lobbying change and accompanying assertions. Every rival also pays the new influence rate. Conditional on pursuing office it remains powerful. A broad delegation still gets the original return. This small sample gives no estimate of an optimal player's win rate.

## Where the old dynasty really came back

The B8 expedition trace covered seeds 1–95. Two had a complete sequence of dispossession, return and a new oath. The ceremonial renewal of a house that never left is excluded. A previous version made exiled rulers effectively immortal. The names now change abroad.

**25. The long argument.** Liang of Hei opened the Guard petition in 699. Vel won that meeting. Tao unseated Senchi of Yun in 758. Exiled at Orun, Sola sent an expedition in 803. It failed. Lin took the city from Tao in 829. Nar then won the Hearth Oath in 839. Ahu's expedition from Orun had 109 local backing in 844, including 12 from the Oath. It landed in 845. Seven sponsors could vouch for the return, but authority was only 33. Yue took the oath in 877 with three sponsors. A negotiated council followed in 879. The desktop ending function on the reloaded final save returned **The Empire restored**, with 84 authority and 74% of posts filled by examination.

**57. The single place setting.** Hei took the stair in 785. Ku sent an expedition from Lin in 816 without the Oath bonus. Ruan held the gates the next winter with 22 authority and one sponsor. The coronation came in 843. At that point three courts would vouch for Yun and nobody owed it tribute.

**38. The wrong signature.** Chao of Lin opened the Guard petition in 846. By the 881 settlement a different ruler, Nuo, signed for Lin. The seat transferred from Hei to Lin in the final winter. On the reloaded final state the desktop reported **Lin holds Red Stair by force**. The founding signature and the signatory stayed distinct.

## How often the rest of the world mattered

B9 ran all 200 winters for seeds 1–48 with 384 bind, reload and byte-comparison cycles. B10 reproduced the same output byte for byte after adding the testing modes for tracing and snapshot capture. There were 110 openings, 102 closures and eight live contests at the cutoff. Of 102 closures the Guard won 38, the Oath 26, the Compact 26, nine ended with a negotiated clause, and three dissolved. Of 110 starts Hei opened the Guard 45 times, Lin opened the Oath 70 times and Vel opened the Compact 65 times. Original Liang led the first Guard in eleven worlds. The founding chairs are tendencies. None is mandatory.

The seat changed hands 17 times, eight in the last age and one in winter 883. Yun still held the throne in 39 worlds and led Legacy in eight. The reported restored count in mode 1 includes renewals. Use mode 4 for a true post-exile coronation. Free-port winters count eligibility even when a court owes no tribute. Hostile-office reserve counts measure available aid, never casualties or victorious campaigns.

## Branch controls

[Canary Lattice outputs](ContendersPaths.txt) cover 18 live hearing routes, from the opening through both reply options and all three rulings. All 54 expected IDs agreed. A deliberately misdirected Guard reply flagged one essential pin. Graph reach over the observed edges found six nodes for each opening, its own two replies and three possible codas plus the opening itself. That checks event routing under staged preconditions. It does not prove that every letter arises in an unassisted campaign.

[Raw observations](ContendersObservations.txt) preserve the samples and source fingerprints. These checks call rule and ending functions directly. They make no claim about frame timing, visual fit or the pleasure of a human campaign.
