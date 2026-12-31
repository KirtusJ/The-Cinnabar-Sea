# Did the help arrive?

A late review of the [market study](../../Markets.md) separated paying for an estate service from delivering anything useful. A full granary at peace can be a fine reason to leave the 42 shares on deposit. A full estate bank is a reason for the treasury to keep its money.

## Three isolated variants

The 196,757-byte book was frozen for this comparison. Each variant ran 30 seeds in five arms, following the [same protocol](../README.md). Only the two payment decisions below differ in the runtime. The full observer is arm 0. Values in this table are sums across its 30 worlds.

| Rule at the time of the trial | Paid | Changed recipient | Empty payments | Public grants | Public shares lost at cap | Multiple services in one court and winter |
|---|---:|---:|---:|---:|---:|---:|
| [A, pay at maturity](A0.txt) | 8,483 | 7,178 | 1,305 | 219,603 | 1,054 | 176 |
| [B, defer an empty payment](B0.txt) | 7,759 | 7,759 | 0 | 219,442 | 10,586 | 209 |
| [C, defer and cap subscriptions](C0.txt) | 7,772 | 7,772 | 0 | 211,016 | 0 | 229 |

In A, 418 Water, 884 Quay and three Banner payments spent 54,810 shares without changing a recipient. Of all payments a further 41.61% delivered only part of the nominal benefit. Paying 42 shares to raise trust from 99 to 100 belongs in that second category. A receipt should show one.

In B an estate holds the money until an actual benefit can land. This raises useful services in [29 paired worlds](B-A-0.txt) but the treasury keeps writing checks. In the defensive Underwrite arm [17,283 of 69,758 public shares](B3.txt) failed to fit, a loss of 24.78%. The same arm under C paid [52,801 shares](C3.txt) and lost none. The worlds diverge as a result of these changes. The difference in public spending between two runs is not a direct refund.

C gives silver first claim on the selected estate's free room, then rice. It never transfers the excess claim to another estate. Public grants that cannot fit stay in the treasury. The [paired observer](C-A-0.txt) improved useful services per hundred active accounts in 26 seeds and lowered them in four. Neither the grant cap nor a payment check guarantees a better campaign. Stocks, local demand and investment choices still matter.

| Player desk | Empty payments in A | Useful deliveries in A | Useful deliveries in C | Grant loss in B | Grant loss in C |
|---|---:|---:|---:|---:|---:|
| [Match](C1.txt) | 302 | 1,191 | 1,265 | 3,150 | 0 |
| [Underwrite](C3.txt) | 772 | 1,483 | 1,520 | 17,283 | 0 |
| [Match and campaign](C8.txt) | 14 | 942 | 957 | 34 | 0 |
| [Underwrite and campaign](C10.txt) | 108 | 1,304 | 1,399 | 731 | 0 |

The defensive Underwrite desk repeatedly reached the manpower ceiling. Banner alone accounted for 342 empty payments there. When that desk used spare seals for campaigns and musters, the corresponding figure fell to 20.

## Checking the production receipts

[D](D0.txt) is a separate check on the later 196,761-byte book with the receipts, corrected service checks and cap in place. Additional changes to letters, exile and other content preclude attributing D minus C to the receipt code. D uses the same 30 seeds for each of five arms. The observer follows every court. Player arms count only the seat under test.

| Production sample | Active accounts | Verified payments | Public shares posted | Zero-gain payments | Uncredited public shares |
|---|---:|---:|---:|---:|---:|
| [Observer](D0.txt) | 81,024 | 7,664 | 204,115 | 0 | 0 |
| [Match](D1.txt) | 5,817 | 1,299 | 34,522 | 0 | 0 |
| [Underwrite](D3.txt) | 5,616 | 1,545 | 53,540 | 0 | 0 |
| [Match and campaign](D8.txt) | 5,777 | 971 | 15,930 | 0 | 0 |
| [Underwrite and campaign](D10.txt) | 5,657 | 1,351 | 34,145 | 0 | 0 |
| **Total** | **103,891** | **12,830** | **342,252** | **0** | **0** |

For each payment the recorder took balances immediately before and after the estate's investment, then checked the latest slip for the actual gains, winter and counterparty. Within the observer alone, 211 court-winters had multiple payments. A single shared slot would have hidden 212 services. Separate Water, Quay and Banner slips preserve all three.

Private accounts still have finite capacity. In the production observer 5,553 fame endorsements, 2,960 spare-seal shares and 8,600 routine deposit units exceeded the banks' room. Fame still counts toward Legacy. These figures track contributions above the account limit, not silver or rice deducted by the treasury. A defensive Underwrite player can still run into a full private bank. It happened in 5.53% of the three-estate observations in D3.

## Reproduction and interpretation

[checkmature.txt](../../../source/checkmature.txt) is the small independent production fixture. It covers all 251 balances under three grant laws for all 15 courts, including repeated quote reads, as well as near-full recipients, same-winter services, a home buyer and invalid receipt data. Its [probe output](Probe.txt) records the results. The `wake/service-review` scratch paths below assume the study workspace on E.

```powershell
New-Item -ItemType Directory -Path wake/service-review
tool/Humboldt/humboldt.exe run game/source/weave.txt =checkmature --read game/source --output wake/service-review/probe.txt --steps 15000000000 --memory 900000000
pass2/third.exe run wake/service-review/probe.txt work/book --allow functions --memory 900000000 --steps 155000000000 --output wake/service-review/results.txt
```

[playendow.txt](playendow.txt) is the longer recorder for D. To run it in isolation, copy the source modules into a new scratch directory, add that file and weave the `playendow` entry point. The arm numbers and arguments are the same as for `playmarket`. A through C used the older recorder shown by [recorder.diff](recorder.diff), with no expectation that the under-development slips already exist. The [A to B](AB.diff), [B to C](BC.diff) and [C to D](CD.diff) comparisons document the changes to industry alone. See [snapshot identifiers](../Receipts.txt).

[Lattice checks](Pins.txt) follow changed payment eligibility and grant limits through balances, gains, receipts, the folio, the desk and comparison. The recorder checks the underlying data. The graph deliberately leaves visual layout outside this test.

The following commands read the supplied samples without running the game.

```powershell
tool/Humboldt/humboldt.exe run game/checks/MarketCases/services/readendow.txt game/checks/MarketCases/services/D0.raw.txt --steps 20000000000 --memory 900000000
tool/Humboldt/humboldt.exe run game/checks/MarketCases/services/readendow.txt game/checks/MarketCases/services/A0.raw.txt game/checks/MarketCases/services/C0.raw.txt --steps 20000000000 --memory 900000000
```

Each group file gives the total, the four fifty-winter intervals and the court totals. Pair files such as C-A-0 count seeds higher, equal and lower in C against A. Rates and means use hundredths. A rate of −1 means no exposure. `held` counts times a qualifying payment was deferred. The same shares can be held several years. Multiplying that count by 42 would count the same money repeatedly. `overwritten` counts what the old single-slot display would miss. The six realized fields record peace, rice, trust, regard, manpower and reduction to war wear. Full bank rates use three accounts per court. The checks use the same four save-equivalence closes per campaign as the [main study](../README.md).
