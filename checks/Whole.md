# Everything in one game

This branch joins The Ninth Mouth, The Empire Below and The Common Table from main (8179377), The Mountains Are Counting (efae877), the resculpted planet (cdd1f34) and the house books (be6f991). The last two were made from a much older main. The planet was already under the dragons. The house books were moved by hand, because their old files no longer fit.

## What was tried

| Claim | How it was attacked | Result |
| --- | --- | --- |
| Nothing of main changes while the new packs sleep | 15 courts, 200 winters, with post, writs and orders, and the seven written openings, compared with a build of main | Same checksum at 67 of 67 points |
| The packs work together | 48 campaigns in which one court tries random actions from every pack, about 17,000 accepted. Validity after each one, save and reopen every ninth winter | 48 of 48. Two failed at first, see below |
| Older ledgers open | Four from main (700, 790, 860, 875) and three from the dragon branch (700, 874, 883), played to the end | 7 of 7. Three from the first dragon commit (b3a5398) are refused, as before |
| The published tables still hold | `below`, `people` and `pocket` run again with both packs asleep | All 24 tables come out the same |
| Windows | `windows/verify.ps1` with the play, post, mouth and table builds | Every part passes. The opening frame has the same hash as on the dragon branch |
| Debian | `--self-test` under QEMU | Pass |
| It can be played | Yun by hand from 684 to 713, Nar from a saved 874 to the verdict, the openings of 715 and 881 | Every pack opens in the same campaign |
| The courts stay level | 64 campaigns without a player | [House books: balance](HouseBooks.md) |

`sh checks/whole/run.sh HUMBOLDT BOOK OUT [LEDGER...]` repeats the rules tests in about a minute. Compare `same.*` with the same program built from main.

## What broke and was mended

- **Iro's rite could make a ledger that would not open.** It charted more shores than the game allows. Computer courts did it too. It now stops at the same limit as every other voyage.
- **The program was too long.** HB03 takes 262,144 bytes and the sum was 265,545. `source/busiest.txt` now also leaves out functions nobody calls and packs pens and rectangles whose numbers are fixed. The checksums above were made with that step.
- **Five published tables came out different,** because only the dragons were asleep while they ran. `checks/asleep.ps1` now puts the house books to sleep too.
- **On screen:** the Ninth Mouth plate wrote its state under the N key. The fleet list ran a long status into the next column. After 883 the night post still asked you to choose a town. Ideas were labelled with a year, though they open with a school. A court in exile was told its account was closed.

## Size

260,207 bytes on Linux and 259,650 on Windows, of 262,144. The table test build has 343 bytes left. The next pack will need room made for it first.

## Not done

- No Tailorbird or macOS build.
- No frame rate on a real graphics card. The planet has 409,160 triangles, six times as many as before.
- Nobody has played one campaign by hand through all 200 winters with every pack.
- House books are quiet in the 881 opening. It is too short for them.

## The last look before the push

Six reviewers played and attacked the joined game on Windows and Debian. Every fault that was fixed was traced in the source first.

- **Private Letters stopped the game** once a letter about an old quarrel came up (42 of 45 scripted campaigns had one). `title()` reads two slots that the rebuilt court of the letter did not have. Fixed in `source/papers.txt`.
- **About nine turns of the globe used up the memory** and stopped the game, on main too. The ground is now drawn into the same buffers each time (`source/silk.txt`).
- **A damaged save was listed as Empty** and replaced without a question, on main too. It now says Locked or damaged and asks.
- **A good save that another program held while the game started was listed as Empty** too, and one press of Save destroyed it. The strongbox now reads the disk each time it opens, and on Windows a file that is there but cannot be opened is never called Empty. Tried on Windows with a locked, a damaged and a missing ledger, before and after the change.
- **The Tailorbird data was too large** for its partition. It is folded with `source/squeeze.txt` now. No image with this source has been built or booted.

Nobody has played all 200 winters by hand: the longest were 70 winters on Windows and 9 on Debian. Most screens of the other 14 courts have not been walked through one by one.
