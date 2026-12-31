# Typography and Private Letters playtest

I tested the 1440 x 900 game through its production Heliograph interface. The harness finds controls in the current frame, taps their centers, and repaints after each tap. Long runs use stepYear and the same 1 or 2 key that answers a dispatch in play. This test uses in-memory save serialization. It does not open a window or write an OS save.

## Private Letters

- I completed 30 campaigns on seed 684, playing every house once with each answer preference. The first-answer runs yielded 248 private letters and the second-answer runs yielded 266. All 514 recorded rulings matched the selected option and eight recorded account changes. Serializing and reopening each campaign preserved the letters byte for byte. Reconstructed bodies matched the originals, including the sender, the ruler and the foreign host where applicable.
- I opened the empty book as Tao via Chronicle, then checked Yun's 26-page archive after the final winter. I exercised both page limits, both arrow keys, row selection, the Public chronicle and Private letters buttons, B and Esc. The serialized game was identical before and after browsing. While a ruling was pending, the strongbox and menu returned to that unanswered dispatch without altering its contents.
- I measured 15 opening profiles, 57 district panels and all 118 dispatch texts in both the large dispatch format and the narrower private page. After the chart correction I reran all 30 campaigns. The widest dynamic preview was 305 px within a 330 px allowance. No text crossed a panel boundary in these checks. Screenshot checks included a blank book, a succession, a charter, a ruling about voyages and the oldest available page.
- The 30 runs cover actual events reached in play. They do not guarantee that every rare event or every resource cap was reached. In particular, the additional seed below was needed for the patent.

## Earlier findings and retest

| Initial observation | Result after edits |
| --- | --- |
| Grant freedom omitted losses and repeated an unrelated ruling. Close tolls omitted its effect on regard. | Hover now shows the release costs of 5 authority and 16 regard. The receipt identifies Tao and Yun. Close tolls explains the 18 regard loss, target costs and 3 fame gain. |
| An Empty Cushion omitted the loss of imperial authority. | Yun in 713 showed the 11 authority loss. The escort preview showed +12 host and -10 peace. The archive matched all three effects and identified Senan as Shuying's successor. |
| A full treasury still allowed a sale for zero gain. | The sale now reports Treasury full. The serialized state, including seals and rice, was unchanged. |
| The Tao chronicle, one-year alert and ending used plural forms for 1. | The chronicle now uses a count label. The live alert read in 1 year and the ending read 1 public promise. |
| After four or five zoom-in taps the zoom pad obscured Dais or Sour Lake. At minimum zoom the Tao and Yun banners intersected after turning right. | No label intersections above the test threshold of 9 by 7 px were reported on the same zoom and rotation sweep. |
| The first Private Letters pass found an undisclosed loss of 7 authority on accepting A Silk Patent. | Confirmed the corrected rider in a fresh screenshot. Ami on seed 3593, two gifts to Yun in 684, first option through 694. The book recorded -7 authority and the new vassal status. |
| By Separate Ships initially listed the voyage and its silver cost but omitted the new chart. | Yun in 761 now sees +1 voyage, -16 silver and +1 chart before deciding. The resulting private letter names Kite Sound and its 18 legacy points. The archive check compared every recorded chart number with the actual change in charts held, then reloaded the saved campaign. |

## Reproduction

Build once from the Mandate root.

    tool/Humboldt/humboldt.exe run game/source/weave.txt =playtypography --read game/source --output work/playtypographycapture.txt
    tool/Heliograph/bin/helio.exe run work/playtypographycapture.txt work/game.pack =audit --allow functions --steps 180000000000 --memory 1000000000

Replace =audit with =books1 or =books2 to check campaigns, =browse to turn the pages, =regression for controls and capped orders, =patent to locate an actual charter or =rotate to check map labels.

For a snapshot, append --output work/playtypography.bmp and use one of these inputs. A number means a visible control, k means a key code and y means elapsed years.

- =3,1,12,760 opens Tao's empty book.
- =1,y29,601,k98 opens Yun's succession receipt.
- =1,y29,601,k98,780,762,762 tests the oldest-page limit.
- =2,7,36,36,36,4,1,402,501,313,313,y10 opens the Ami patent.
- =1,y77,600,403,k98 shows the receipt for By Separate Ships.
