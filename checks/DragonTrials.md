# The Mountains Are Counting: trials

Measured on 31 December 2026 on the branch `feature/mountains-are-counting`.

```
humboldt run source/library.txt catalog/basin.txt catalog/spine.txt catalog/tide.txt catalog/accounts.txt --read catalog --output book
humboldt run source/weave.txt =playdragons --read source --output pd.txt
humboldt make pd.txt --output pd.hb
humboldt run pd.hb book =POLICY =FIRSTSEED =COUNT --memory 1500000000 --steps 90000000000
```

Thirty campaigns for each policy, seeds 201 to 230, 200 winters each. Every year the ledger is checked with `intact`; every 40 years it is written and read back.

| Policy | Names given by us | Leaves | Sworn at the end | Legacy, landed | Iron / Lanterns / Salt / Two hundred |
|---|---|---|---|---|---|
| 0 never goes up | 0 | 0 | 0 | 701 | 0 / 0 / 0 / 30 |
| 1 prays when rice is low | 12.8 | 0 | 0 | 807 | 23 / 0 / 0 / 7 |
| 2 listens, then Lanterns | 0 | 15.0 | 1.1 | 1011 | 0 / 30 / 0 / 0 |
| 3 fights everything | 0 | 14.4 | 1.1 | 964 | 27 / 0 / 0 / 3 |
| 4 prays, then Salt | 12.7 | 0 | 0 | 860 | 0 / 0 / 30 / 0 |
| 5 fights, forgets Buzhou | 0 | 14.4 | 1.1 | 894 | 0 / 0 / 0 / 30 |
| 6 listens and prays | 9.8 | 15.0 | 1.2 | 881 | 0 / 30 / 0 / 0 |

- Only 11 to 16 of 30 courts still hold land in 883 under these simple policies, so legacy averages are noisy.
- Before the last change, 19 of the 30 courts under policy 2 ended in Iron. All 19 were in exile and could not pay to listen. In exile you now pay what you have, and all 30 reach Lanterns.
- A court that never climbs a mountain is found every time. The other courts alone do not stop her.

`source/olddragon.txt` opens older ledgers and plays them to the end. Seven were tried: three from main at 73ae5d7 (700, 860, 875) and four from main at 8179377 with the night post running (700, 790, 860, 875). All stay 57,344 bytes and reach an ending. Dragons whose year has passed stay asleep. She does not.

## With The Empire Below

Main moved to 8179377 while this was built, and both expansions used the same 480 bytes of the register. The mountains now have bytes 14400 to 14879, book slots 36 to 43, news codes 111 to 116, button ids from 2600 and the key D. Those bytes were empty in all 45 ledgers we have that no dragon had touched. Ledgers written by the first commit of this branch (b3a5398) keep dragon state in the old place and cannot be opened.

- **Nothing of main changes while the mountains sleep.** With every dragon asleep, 15 courts played for 200 winters with post, writs and orders, and the seven written openings, give the same checksum as main at 67 of 67 points.
- **The published tables come out again.** `checks/below`, `checks/people` and `checks/pocket` now run with the mountains asleep (`checks/asleep.ps1`) and reproduce all 24 tables. `-Awake` runs the same scripts with dragons. Then the votes still carry 180 of 180 pledges with other tallies, and `items.ps1` stops, because its fixed recipe for seed 708 no longer reaches the gate by 766.
- **The dragon table above** is the same before and after the move, in every figure.
- **Windows:** the play, post, mouth and table builds pass `windows/verify.ps1` or its separate drives. The reference hash of the opening frame is new, because the map is.
- **Linux:** `--self-test` passes in Debian under QEMU, with the post and the Common Table.
- **Size:** 257,574 bytes on Linux, 257,008 on Windows, of 262,144. That was before the house books. The present figures are in [Whole.md](Whole.md).

The map may not be wider than 15,500 units. The tips of her horns were 15,503 and have been cut.

Not done: a macOS or Tailorbird build, frame-rate measurements on real graphics hardware (the world has 409,160 triangles; main at 8179377 has 68,212), and a full campaign played by hand.
