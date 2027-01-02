# The Water Sits Down: trials

**These are the trials of the separate edition**, before it shared a throne with The Ash Interregnum. Rates, sizes and hashes have changed, and the question after a conquest is gone. [The trials of the joined game](TheFall.md)

Measured on 1 January 2027 from the source of that edition. What was not run or not finished is listed at the end.

## The trials of the rules

`source/playwater.txt` has 21 parts. All 74 checks in them held. They cover:

- the six offices, relighting and carrying home; the chair and its offer
- every answer at the door, and the truce among those who knelt
- an audience told true, less and more, and the loan called back in the fifth winter with half again
- a player without land, a player who is Yun, and a player who held Red Stair
- all six endings, the second pillar, and what is left twelve winters later
- the four choices at Red Stair
- the ten winters without him, which are played on a copy and leave the real ledger alone
- all eighteen finds and their prices, and the keepsakes of the first four endings
- a save and a reload at the offer, his first winter, each audience answer and each of the first three endings

```
humboldt run source/weave.txt =playwater --read source --output w
humboldt run source/busiest.txt w --output p
humboldt make p --output playwater.hb
humboldt run playwater.hb BOOK =part =1 --memory 1500000000 --steps 90000000000
```

The other tools used below belong to the workshop and are not in this repository.

## How often he comes

| Campaigns of 200 winters | He sat down | Winters |
|---|---|---|
| 160, seeds 3001 to 3160, nobody in the player's chair | 9, or 5.6% | 724 to 819 |
| 120, seeds 3001 to 3120, the computer in the player's chair, taking every find it can pay for | 13, or 10.8% | 725 to 789 |

We aimed for 5 to 10%. Both sets are small, and a person plays differently. In the 120, another court took the chair in 8. The endings were Two Hundred 7, No 1 and Agreed 1 in the first set, and Two Hundred 13 times in the second. In the first set 4.6 courts were kneeling after ten winters of him and 9.1 after thirty. Every winter of all 280 passed the ledger's own checks.

## What a manner of living under him is worth

49 campaigns for each manner, from the same 49 saves of 737 (seeds 3001 to 3032 and 3201 to 3228, without those in which the court was already gone or he did not sit down). The computer runs the court. The manner decides only what it says to the water. The collapse was set up by hand: for up to six winters authority was held at 0 and every treasury at 60 or less.

| Manner | Court has land in 883 | First place | Mean legacy | Median | Against saying no |
|---|---|---|---|---|---|
| Kneels, tells the truth | 46 of 49 | 12 | 1028 | 1085 | +110 ± 115 |
| Kneels, says less | 46 | 12 | 1023 | 1094 | +105 ± 113 |
| Kneels, says more | 46 | 11 | 1029 | 1078 | +111 ± 116 |
| Says no | 39 | 20 | 918 | 1176 | |
| Digs | 44 | 13 | 975 | 1072 | +57 ± 106 |
| The same saves, with no water at all | 41 | 6 | 875 | 1057 | -43 ± 134 |

The ± is two standard errors. Kneeling is safer and saying no comes first more often, but is likelier to lose the court. The difference in the mean is within the noise, so these runs do not show that one manner is best. Staying is not a defeat in the account. The last row did not have the six poor winters, so it is not an exact comparison.

An earlier version favored kneeling by 264 ± 131 in 46 saves. Refusing then cost half the soldiers. It now costs a third, and courts that stay free have more peace.

## Supper

24 tries, with the collapse and Qiu's leaves set by hand and everything after that by ordinary orders. The court lived long enough in 10. All 10 ended in Supper with the sixth bowl and +190 legacy. After that their rice was never under 60, and a save and reload gave the same ledger every winter.

## Finds

120 campaigns played by the computer. A court that still had land in 883 had seen between 4 and 16 of the 18. The medians by home region are River 9, Hills 8, Peaks 8.5, Coast 7.5, and Ash and grass 8. Each of the 18 was seen. The rarest was the last post, in 17 campaigns. The commonest was the boat with a candle, in 115.

## Orders at random

40 campaigns over all 15 courts, pressing orders at random and leaving a third of the finds unanswered. No broken ledger, and no order that was refused and still changed something.

A second tool pressed 15,680 orders in 7 campaigns that began with a collapse set up by hand. 1,717 were accepted and nothing failed. It does not press finds, and all 7 ended in No, so it says little about long reigns.

## Older saves

50 older saves were opened and played to 883. Each was played twice side by side, with this pack and without it. Until the first office shut, Red Stair changed hands or a find came, only the pack's own bytes differed.

Separately, seven ledgers of v1.4.0 and before were opened with `--check-save` in the new game. Five passed. Two report "Round trip differs". Both are in the old 40,960 byte format, and v1.4.0 says the same about that format.

## In the game

The Windows game from `windows/build.ps1` has SHA-256 `28AB2B09107DB788F17D5232A419E08DFE685C7E1F0619F338650E4BEB543FC3`.

| Check | Result |
|---|---|
| `--self-test` on that file: 200 winters, a save, four frame comparisons | Passed |
| Size, of 262,144 bytes each | Game 258,996, the second program 204,640, Linux game 259,502 |
| Bytes left in each build | Game 3148, Linux 2642, and the test builds: fall 2024, post 1373, mouth 1327, table 990 |
| Emperor | Accepts all three |
| `--fall-test`, which plays until he has sat down four times | Passed after 25 campaigns. The ledgers reload |
| Longest winter with an audience, which plays ten more winters | 311 ms on one busy Windows machine |
| The night post, The Ninth Mouth and The Common Table: `--below-test`, `--ninth-test`, `--ninth-branches`, `--below-people`, `-booth`, `-reunion`, `-collect` | Passed, on the final rules, just before three words and the position of one slot changed. The mouth and table tests cover the older rules, not the water |
| With the second program switched off, 6 campaigns of 200 winters against v1.4.0 | The same checksum at the end |
| The published tables of the other packs | Ran without an error at the same point, with the second program off. They cover the older rules, not the water |

## The three saves

`timelines/water/saves` holds winters 731, 740 and 751 of one campaign of Iro, seed 1011, told by `source/fallstory.txt`. `--check-save` of the Windows game passes on all three. From the first one, played on with the rules alone: with no order given he sits down in 732. With the couriers relit in 731 they shut again in 732, no other office did, and by 743 he had not come. That is one run of each.

## The words

Every function in `falltext.txt` was run on a made-up ledger: lengths, ASCII, no exclamation marks. 269 campaigns were then played and told as text, and two long reigns and every distinct line of the audiences were read. The prices in the words and in [the chapter](../docs/Water.md) were compared with the rules by reading both.

`windows/verify.ps1` passed on the same file: a campaign and its reload, a save from Iro's v1.4.0 campaign, a damaged and a cut-off save, a locked save and the opening picture, which is unchanged.

The Linux self-test passed in a Debian virtual machine: mouse and keys, 200 winters, saves, The Empire Below and The Common Table. It does not go to the pages of the water. An earlier run of it had failed at the last step, "People, back room or items readback", after the process had been sent a stop signal. The undisturbed run did not repeat that. The same test passed again on the final version, built with `checks/below/linux.sh` as it stands here.

## On Tailorbird OS

The guest was built with `tailorbird/build.ps1` and run in QEMU with emulation only.

- **The same campaign.** The trial disk played 200 winters. Its last ledger is the same as that of the Windows self-test, all 57,344 bytes.
- **The water.** A ledger of his reign, winter 751, was opened from the trial disk. Every page that it has, the almanac and the map were drawn. Six more winters were played, saved and reloaded.
- **The player's disk.** Started from the desktop, a ruling, a winter, a page of the expansion and a save. The machine was then switched off. After a new start the save was there and opened.
- **Time.** A call of the second program took 0.2 to 0.6 seconds under emulation.
- **Size.** The startup files take 64,248,320 of 66,041,856 bytes. `source/squeeze.txt` now leaves out the alpha of pictures that have none. The unpacked game pack is the same, byte for byte.

## Not run

- **A campaign in which nothing shuts, with the second program on, against v1.4.0.** Not run.
- **The question after you take Red Stair, in the running game.** It never came up in a played campaign. Its four answers held in the trials of the rules.
- **A v1.4.0 save played on inside the built game.** Not run. The 50 older saves above were played on with the rules alone.
- **A whole campaign by a person.** Nobody has played one from 684 to 883 with this pack.
