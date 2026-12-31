# Miro's two fronts

The court of pearl divers won as a tributary. Winter 883 ended with 947 legacy for Miro and 888 for Yun, which still held Red Stair. The distinction between holding the throne and winning was easy to see in Final standings.

## What happened

I chose Miro by its banner on the western edge. I read its ideas, the Almanac, the accounts and the sailing tables, and played the opening by mouse on rendered frames. I finished the first campaign before looking at combat formulas. I then compared three campaigns on the same default world. These are observations from a development build, not a survey of world seeds.

| Approach | Result at winter 883 | Turning point |
| --- | --- | --- |
| 0. Sail whenever possible, defend, never invade | Miro 728, Tao 853 | One district by 704. Miro still led in 744 and ended with 103 voyages, 3 promises and no battles won. |
| 1. Muster early and save for expansion | Exiled in 737, Orun won with 896 | Orun and Dais both marched in 693. In 695 they took Blue Basket and Nacre Steps, the capital and only port. |
| 2. Give Orun a gift and sign a defense pact in 689, then finance expansion with cargo | Miro 947, Yun 888 | Only Dais attacked in 693. The surviving three districts supported a recovery. Miro reached 15 districts in 810 and finished with 17, 25 battles won, 62 voyages, 3 pacts and all 3 promises. |

Every surviving court in the winning run reached 250 fame. At that point, spending rice on fame alone had little value. The last two districts and keeping the pacts active both mattered. The Houses map revealed how far Miro had spread into the east. The adjacent blue-green colors of Lin and Miro were easiest to distinguish by their dark district borders.

## The choice that made me replay

In 684 I sent a junk and gave relief. When a diver's rope came back empty in 685 I sent a search cutter. It charted Kite Sound while the junk was still at sea. I raised a levy and installed irrigation at Nacre Steps before the flood. The junk came home from the Isle of Eels with 37 silver.

Eight years later Piri was alive, refusing to come home. A dozen divers came asking for a flag. Protecting them cost 10 of Miro's 24 host. Dais marched that very year. In the winning campaign I lost the capital, then won the game from a relocated court.

I replayed the dispatch by mouse. Leasing the beds and mustering twice in each of the next two turns held Nacre Steps with 64 host left. I then sent the guards again, raised a levy and mustered once. A junk returned with 35 silver. Two more musters the next year saved both the divers and the capital, with 43 host left. The Chronicle recorded the choice and the reversal.

## Controls and visual checks

- Originally the attack strip only named Orun. Dais was approaching the capital behind the Miro banner. On a later build I verified the updated strip counted two fronts. Two taps focused Blue Basket and Nacre Steps in turn. I also verified the corrected singular district on the loss screen and the sailing timer reading "Due this year".
- Right after fitting out the cutter, Missions showed 1/1 voyages and 87/86 peace, neither marked Kept. The first promise counted at the close of 685, the second at the close of 688. A hint that only the next promise is checked each year would explain why I still needed to restore peace.
- Having coastal districts without a port was surprising after losing the capital. An explicit indication of which district is a port would help players choose what to defend. The sailing page originally called the court Inland.
- The price and available seals were clear. The personal follow-up dispatch and the independently timed return of the junk made the 693 decision worth revisiting. No crashes occurred. These checks did not exercise OS window, persistence or timing controls.

## Replay

Run from the Mandate root with temporary directories on E. The Humboldt driver replays the first two years by tapping actual controls and repainting. Subsequent orders use the game tabs, selectors and permitted order actions. It takes the first choice on later dispatches, and advances years through the interface. It never edits game state.

    tool/Humboldt/humboldt.exe run game/source/weave.txt =playmariner --read game/source --output work/playmariner.txt
    tool/Heliograph/bin/helio.exe run work/playmariner.txt work/game.pack =200 =2 --allow functions --steps 15000000000 --memory 1000000000

Replace the last argument before --allow with =0 or =1 for the other campaigns. For a screenshot append --output work/playmariner.bmp and replace the pair =200 =2 with a sequence below. The optional third argument sends real mouse taps in x-y pairs.

| Sequence | Frame |
| --- | --- |
| =!10 =1 | Two simultaneous fronts |
| =!10 =1 =320-832,320-832 | Second front centered |
| =!11 =1 =1340-844 | Both losses in the Chronicle |
| =!9 =2 | Piri's return |
| =!11 =2 =1340-844 | Loss of the capital on the winning path |
| =!9 =2 =933-564,1094-42,1143-300,1143-300,760-867,1143-300,1143-300,760-867,1340-844 | Lease the beds and hold the capital |
| =!9 =2 =518-566,1094-42,1122-555,1143-300,760-867,1143-300,1143-300,760-867,1340-844 | Protect the divers and hold the capital |
| =!200 =2 =477-713 | Final standings |
| =!200 =2 =710-703,880-105 | The final Houses map |
