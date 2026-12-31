# Miro's two fronts

**Miro won with 968 legacy to Yun's 852.** I lost the capital to Dais early, held on to three districts, then sailed and fought my way back. Taking the throne looked unlikely at the opening of 874. Yun led 925 to 877. By winter, Miro's host had taken Red Stair. The Chronicle and the historical atlas now agree on that date.

## The same policies before and after oaths

I chose Miro by its banner, inspected the Almanac and played the first two years on rendered frames. I completed the first campaign before looking at the combat formulas. Then I tried two alternatives. The first three rows compare the same policies in the same opening world. The earlier figures belong to the project's cb43253 baseline, before the oaths and fosterage replay.

| Run and approach | Earlier result | With oaths and fosterage |
| --- | --- | --- |
| 0. Trade, defend, never invade | Miro 728, Tao won with 853 | Miro 728 with one district and 103 voyages, Orun won with 887 |
| 1. Muster early, save for expansion | Exiled by the opening of 737, Orun won with 896 | Exiled by the opening of 721, Yun won with 879 |
| 2. Sign with Orun in 689, finance expansion with cargo | Miro won as a tributary, 947 to Yun's 888 | Miro won as emperor with 17 districts, 18 battles, 61 voyages, 3 pacts and 3 promises |
| 4. As in run 2, keep the apprentice at home | First tested with fosterage | Miro won with 1063 to Hei's 845, holding 19 districts after 24 wins and 68 voyages |

All nine surviving courts in run 2 reached 250 fame. Late in this campaign, keeping pacts active and capturing districts mattered more than holding feasts. The results reflect individual runs, and the difference between runs 2 and 4 includes many subsequent choices.

## Why the opening mattered

In 684 I sent a junk and gave relief. When Piri's rope came back empty in 685, I sent a search cutter. It charted Kite Sound while the junk was still at sea. I raised a levy and installed irrigation at Nacre Steps before the flood. The junk came home from the Isle of Eels with 37 silver.

Eight years later Piri was alive, refusing to come home. A dozen divers asked for a flag. Guarding the reef cost 10 of Miro's 24 host. Dais marched that year. In run 1 Orun also attacked. The alliance with Orun in run 2 kept the northern front quiet, but I still lost Nacre Steps in winter 694.

I replayed the dispatch by mouse. Leasing the beds and mustering twice each turn for two years held Nacre Steps with 64 host left. Then I tried guarding the reef, raising a levy and mustering once. A junk returned with 35 silver. Two more musters saved both the divers and the capital, with 43 host left.

## Couriers and apprentices

- **Hei, 704.** In run 1 I answered The Two Brass Cups both ways. Acceptance took regard from 54 to 61 and fame from 80 to 84, with a 15-year pact. Refusal left 42 regard and no pact. Neither choice consumed a seal or silver. The stale refusal receipt originally repeated Orun's conquest. After the fix the strip correctly identified Hei, and Private letters recorded the 12-point loss.
- **Yun, 697.** In runs 3 and 5 I seceded and sent gifts to the emperor. A Silk Patent arrived at 100 regard. Acceptance gave 74 loyalty as a vassal, cost the crown 7 authority and reduced projected annual income by one silver and one rice. Refusal preserved independence and cost 12 regard. The previews and receipts matched.
- **Dais, 716 to 724.** The apprentice returned with a book about the imperial lock in run 2. Keeping her home in run 4 led to the widows' claims instead. I verified the revised previews include the peace changes. In run 3 the treasury was at 250 silver, so licensing the plates correctly showed only the six peace lost on the card. In run 4 Orun's pact in 786 correctly showed no extra fame or regard at their caps.
- **Dais in exile, seed 6278.** In 715 I sent the apprentice to Dais. Yun absorbed all four districts in 721. Two years later the last boat brought her home with her master's press, the type still set for a coronation. Printing the old name added two fame per feast. Selling the type instead added two annual silver. The printing path ended in an imperial Miro win at 1048 legacy.

The two-front alert now cycles through both districts. The sailing timer and the singular district at the end are corrected, and Missions now explains when promises are checked. Losing the only port despite holding coast districts still surprised me. An explicit port mark on a district would clarify what to defend. The exile ruling preserves the printer's country in Private letters, but its permanent talent is hard to find afterward.

## Replay

Run from the Mandate root with temporary directories on E. The Humboldt driver uses mouse taps with a fresh frame after each tap, then tab, selector and permitted order actions through the game interface. It advances years through the same interface. For the new letters it checks an in-memory ledger round trip, seal use, offered terms, fosterage outcomes and the receipt against the Chronicle. It also compares the archived wording, decision and resource changes against the original dispatch. All seven full campaigns passed these checks. I opened and closed the save panel and the menu during a dispatch. These checks did not exercise OS file writes or real-time playback.

    tool/Humboldt/humboldt.exe run game/source/weave.txt =playmariner --read game/source --output work/playmariner.txt
    tool/Heliograph/bin/helio.exe run work/playmariner.txt work/game.pack =200 =2 --allow functions --steps 15000000000 --memory 1000000000

Use =0 through =5 in place of =2 to change policies. Run =105 uses run 2 after five presses of Change world seed. To render a frame append --output work/playmariner.bmp and replace the pair =200 =2 with a sequence below. The third argument supplies x-y taps or key codes prefixed with k.

| Sequence | Frame |
| --- | --- |
| =!10 =1 =320-832,320-832 | Second front centered |
| =!9 =2 =518-566,1094-42,1122-555,1143-300,760-867,1143-300,1143-300,760-867,1340-844 | Protect the divers and hold the capital |
| =!20 =1 =930-562,1340-846,750-118 | Refuse Hei, then read the private ruling |
| =!13 =3 =500-552,1089-44 | Accept Yun's patent and inspect the court |
| =!13 =3 =930-562,1093-40 | Decline the patent |
| =!40 =3 | River book at the silver cap |
| =!40 =4 | Widows' claims |
| =!102 =4 | Orun's offer at both caps |
| =!39 =105 =530-566,1340-846 | Dais falls in the public Chronicle |
| =!39 =105 =530-566,1340-846,750-118 | The apprentice and press in Private letters |
| =!39 =105 =k115,k27,k27,k27,k49,1093-43 | Save panel, menu, return, print the old name |
| =!191 =2 =1354-846,915-117 | Winter 874 in the atlas |
| =!200 =2 =477-713 | Final standings |
