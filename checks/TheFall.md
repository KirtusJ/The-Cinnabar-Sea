# The joined game: trials of v1.5.0

Measured on 1 January 2027 from this source. [What was joined and how](../design/Two-falls.md)

The two editions were tested on their own before: [Ash](ash/README.md), [Water](Water.md). Those pages are records of the separate builds. This page is about the game that has both.

## The shared seat

`source/playfalls.txt` tries each promise of [the design](../design/Two-falls.md). All 11 held. It also plays campaigns without a player and checks the ledger every winter.

| Campaigns of 200 winters | Throne vacant at some time | Nacre came | The water sat down | Both |
| --- | ---: | ---: | ---: | ---: |
| 160, seeds 3001 to 3160 | 151 | 7 | 8 | 0 |
| 320, seeds 5001 to 5320 | 303 | 13 | 22 | 0 |
| **480** | **454** | **20 (4.2%)** | **30 (6.3%)** | **0** |

In the second set the seat was empty for 15.6 winters on average. No ledger broke. Nobody played these courts, so they say little about how often a person will meet either of them.

```
humboldt run source/weave.txt =playfalls --read source --output w
humboldt run source/busiest.txt w --output p
humboldt make p --output playfalls.hb
humboldt run playfalls.hb BOOK =rules --memory 1500000000 --steps 900000000000
humboldt run playfalls.hb BOOK =5001 =40 --memory 1500000000 --steps 900000000000
```

## The rules of each story in the joined game

| Trial | Result |
| --- | --- |
| `playwater`, 22 parts | 74 of 74 held |
| `playash =controls` | Passed. Two residences, two regencies, a move of the seat, a vacancy, 10 invalid ledgers refused |
| `playashentry` | Passed. 45 openings, 15 visitations in the ninth winter, 15 ferry vetoes, 270 reloads |
| `playashimport` | Passed. 15 older starts, 30 immediate replies, 30 tool uses |
| `playslots`, the three Ash ledgers played on | Passed |
| `playroads`, 200 winters for each of the 15 courts | Passed |
| `playraid`, 5 seeds for each policy, 3 long sieges | Passed |
| The published tables of `below`, `people`, `pocket`, items and the hearings, with both falls asleep | Unchanged. In `below/results.csv` all 361 rows agree except for the checksum of the whole ledger |

## Older saves

37 saves of v1.4.0 campaigns (21 winters of one campaign of Hei and the example campaigns) and the three Ash ledgers pass `--check-save` in the new game and are not changed by it. The saves of the separate Water edition open, but report "Round trip differs", because their news is given new numbers. [Why](../design/Two-falls.md#the-ledger)

## Windows

`windows/build.ps1`, twice in separate folders, gave the same program:

~~~text
E448E127460FC3A2612182D727086A162CC5E6F63B734C29870ECD01A720A5EC  The Cinnabar Sea.exe
~~~

| Check | Result |
| --- | --- |
| `windows/verify.ps1` with the mouth and table builds: a campaign and its reload, a damaged save, a cut-off save, a locked save, the opening picture | Passed. The opening picture is the same as in v1.4.0 |
| `--below-test`, the night post | Passed |
| `--fall-test`, which plays until he has sat down twice | Passed after 60 campaigns. Longest winter with an audience 39 ms |
| `--ash-test`: openings, orders, witnesses, customs, the last page and the drowned bell | 7 of 7 passed |

The first run of `--ash-test` on the joined game stopped at a street calendar. Water's page had opened over it. The game does the same for a player, one page after the other, so the test now closes the page.

Reading the joined source turned up one fault that no test had caught. Without an Emperor, the quiet page of a finished whale hunt still promised to free the vassals. It now says the same as the hunt itself.

## Linux

`checks/below/linux.sh` was run from start to finish in a Debian 12 virtual machine. A second build, compiled on Windows and only linked in Debian, gave the same file:

~~~text
cfcbada42ba08f81f79c0544ad372d62617ce8a00c66348626b0603750311d66  Cinnabar
~~~

With the dummy video driver `--self-test` passed: mouse and keys, 200 winters, saves, the night post, the common table, and Ash with its three openings, roads, relics and a reload. The winters also run Water's program. Its pages were not opened in this test.

## Tailorbird OS

Run in QEMU with emulation only.

- **Trial disk.** 200 winters, the whale, the night post, the items and the common table. Every page of the water and six winters under it. Every page of the Ash, one order through the third program compared with the same order without it (the same ledger), and an opening. All passed.
- **Time.** A page of the third program took 0.35 to 0.65 seconds as a rule, and up to 3.8 when the computer was busy.
- **Size.** The startup files take 65,080,832 of 66,041,856 bytes.

| Program | Bytes | Limit |
| --- | ---: | ---: |
| The game | 255,216 | 262,144 |
| Water | 223,491 | 262,144 |
| The Ash pages, post, dragons, crown and guide | 251,906 | 262,144 |

**The player's disk** has SHA-256 `D88EADB2EABDF1BC2326AAF8F3D70959BD75C4FF848EB266F8B46DDBA7C69789`. Started from the bird menu, the second opening of Ash, a save, then the power cut. After a new start the save was there, opened, and showed the same court and the same debt.

## Not done

- **Nobody has played a whole campaign of it.** The computer has played hundreds.
- No real graphics card was timed, and no physical machine runs the Linux or Tailorbird build.
- The 240 campaigns of the [Ash census](ash/census.md) and the 120 finds campaigns of [Water](Water.md#finds) were not repeated. Their numbers belong to the separate editions.
- There are no packages of v1.5.0 yet. The installers on the release page are v1.4.0.
