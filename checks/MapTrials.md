# Map trials

## Reproduce the desktop input tests

[playlens](../source/playlens.txt) drives the production interface and Heliograph's native 1920 by 1080 frame buffer. It finds the centers of registered buttons and checks the result of hit, track and tap after painting. The tests also send keys, zoom, drag and read back the campaign. The clock in this driver is deterministic. These tests measure correctness. The Linux window, actual wheel cadence, presentation latency, saving to disk and fullscreen transitions need separate desktop trials.

Run from the game checkout with a current game.pack and a Heliograph build containing the game's lens kernels. Use the paths from [BUILD](../BUILD.md). In each example the extra arguments go after game.pack. Use a separate process for each sample to reset the step budget.

~~~sh
"$HB" run source/weave.txt =playlens --read source --output "$B/lensqa.txt"
"$HEL" run "$B/lensqa.txt" "$B/game.pack" --allow functions --allow time --memory 1000000000 --steps 15000000000
"$HEL" run "$B/lensqa.txt" "$B/game.pack" =wheel =4 --allow functions --allow time --memory 1000000000 --steps 15000000000
~~~

| Arguments | Exercise |
| --- | --- |
| None | Orun's road, 102 wheel and hover frames, then return to the title to play Dais |
| =camera | Court picker, from minimum to maximum zoom and back |
| =camera =0 through =4 | Same sweep with the Army tab active in each map mode |
| =wheel =0 through =4 | Actual wheelTarget and wheelFrame under a simulated one megahertz counter |
| =anchor | Track all 57 district centers through a three-step wheel movement in both directions |
| =rough =684 | Rapid taps, pans, hover, tab changes and batches of five zoom commands |
| =roads =0, =5, =10 or =15 | Five consecutive desks per run, including the gallery and supply road |
| =signal =0, =1 or =2 | A march from Guest Rim under Hold, Flank or Breach |
| =prepare =1 or =2 | Wait one or two years before starting that march under Breach |
| =still =1430 | Render the Breach replay at 1,430 ms. Add --output and a BMP path |
| =8 =50 | Dais through Sluices. Replace 8 with any court number 0 through 14 |

## Camera and clipping

The opening and five in-game sweeps produced 8,622 visible district centers over 216 frames after the camera update. All 8,622 underlying map picks were correct. The actual clickable object can differ where a foreground unit or control covers a center. We counted one such case on the court picker, 25 in each of the four ordinary campaign views and 97 in the delivery view. Clicking the name or exposed district remains useful at those points. No two army nameplates overlapped in the sweep.

For each of the five campaign modes the driver queued pairs of wheel inputs at ten changing positions. It reversed three trajectories before they reached their destination. Each clock increment represented 16,667 microseconds. Across the five modes, 165 partial frames matched a full repaint from clean wallpaper in all 8,294,400 color bytes and all active hit records. The camera reached its computed target without overshooting. An active drag cancelled the glide and a modal window refused the wheel.

Zooming in three detents from overview at each of the 57 district centers retained every underlying district pick across 342 intermediate and final projections. The largest position change along one axis was three pixels. Zooming out three detents from the same starting view pulls the map back toward the center when the pan limit narrows. Over another 342 projections the largest shift was 165 pixels. Pointer anchoring is thus strongest on approach. The anchor test checks the projection at every step and paints a subset of the paths.

The six rough inputs used seeds 3, 5, 8, 684, 1234 and 4096. They covered 480 frames with 2,400 queued zoom commands, including zero detents, and checked that the campaign remained valid.

Three defects were found and rechecked.

- Orun's trade view allowed a clipped visitor to intercept inspector clicks. The first 51 frames found 15 such hits, including resident 1092 at (1506, 689). After the registration and hit-test fixes, 102 frames found zero.
- The historical atlas cut off the southern coast and retained the currently selected supply road. Orun, then Show Supply Road, then Y now shows the whole coast above the timeline without the live route. Leaving the atlas restores the same road.
- Miro's flanking spear crossed a second district caption during the Nacre Steps replay. The district name now appears once in the header. The 1,430 ms frame is clear.

## The price of a signal

Under seed 684, Dais mustered in 684, stationed at Guest Rim, chose Miro's Nacre Steps, read the war council, sent the host and advanced two winters. The driver tried a second camp order and a second signal, verified that neither changed the save, then followed the attack. Miro held in every immediate assault.

| Dais | Miro | Dais lost | Miro lost |
| --- | --- | ---: | ---: |
| Hold | Hold | 18 | 7 |
| Flank | Hold | 22 | 7 |
| Breach | Flank | 25 | 9 |

The Breach replay showed 42 attackers against 40 defenders, with final scores of 55 and 71. The driver checked ten moments from 0 to 2,700 ms, restarted playback, opened all records, replayed the latest battle, visited its district and returned to field orders. The save stayed byte-identical. The three approaches share one starting seed. They do not estimate the win rate of a stance across the campaign.

Waiting at Guest Rim changed the war. After one year of preparation Dais started out in 685 with 42 troops and 89 supply. The winter of 686 brought two reports. Miro stopped the attack on Nacre Steps, costing Dais 24 troops against Miro's 10. In the same winter Pel took Sour Lake behind the army, costing Dais another 11 troops against Pel's 14. Both reports replayed and led to the correct districts without changing the account. With a second year of preparation the army fielded 56 troops in 686. Miro still held in 687, this time at a cost of 26 to Dais and 10 to Miro.

All 20 desks opened the corresponding resident or traveller, including figure selection, rotation, next and previous figures and the appropriate host's supply road. A second request for the same escort left the account unchanged. The player could return from the atlas to the same route.

## Fifteen courts

One opening per court, all at seed 684. Every five years the player tried to change posture and reinforce a branch when legal. Other state orders were deliberately left to separate tests. At each local petition the driver read back a pending save, tried unrelated hotkeys, opened storage and returned, then clicked a choice. The path digits are the three choices in order, with 0 for the first option. The choices use the court number's low bits first. The third decision grants a local license on 0 or a crown monopoly on 1.

| Court | Rulings | Visitors | Field letters | Camp orders | Path | Trust at year 50 |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| Yun | 18 | 3 | 0 | 10 | 000 | 64 |
| Tao | 16 | 4 | 0 | 10 | 100 | 68 |
| Lin | 19 | 5 | 0 | 10 | 010 | 83 |
| Sen | 17 | 4 | 0 | 10 | 110 | 78 |
| Hei | 18 | 3 | 0 | 10 | 001 | 30 |
| Orun | 20 | 4 | 0 | 7 | 101 | 19 |
| Kha | 15 | 4 | 0 | 10 | 011 | 14 |
| Miro | 10 | 2 | 2 | 6 | 111 | 29 |
| Dais | 10 | 1 | 2 | 5 | 000 | 94 |
| Pel | 15 | 3 | 0 | 10 | 100 | 45 |
| Nar | 16 | 4 | 0 | 10 | 010 | 58 |
| Vel | 14 | 4 | 0 | 10 | 110 | 94 |
| Suy | 17 | 4 | 0 | 10 | 001 | 20 |
| Iro | 19 | 4 | 2 | 10 | 101 | 43 |
| Ami | 9 | 1 | 2 | 3 | 011 | 68 |

The samples span 750 court-years, 233 rulings, 50 visits and eight military letters. All 15 local chains resolved, covering the eight paths across the sample. Pending petitions and the end-of-age saves reproduced the full account, including the company, cargo and household bytes in g[12]. Enter, Army and Trade could not bypass a decision. The sampled headlines, body paragraphs, choices and effect lines fit their text budgets.

A quiet opening gives a very different view of the armies. Only Miro, Dais, Iro and Ami received military letters in these runs. A player who spends seals on diplomacy or attacks will see different pressure and timing. The sample is one seed per court and cannot establish how frequently a specific story appears.
