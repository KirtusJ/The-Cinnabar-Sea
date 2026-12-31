# Hei, the camera and the district register

Native headless Heliograph run, 1440 by 900, seed 684. The Humboldt probe in source/playbasin.txt calls the production interface. It clicks through the visible controls, repaints after each tap and sends Enter through commandKey. It uses rotateMap for a drag and zoom for the wheel. This exercise covers the rendered interface. Desktop pointer capture and window scaling need a separate test.

## The campaign under the oath rules

Two runs share the same opening on seed 684. Hei earns Lease the Piers, builds markets and irrigation at Chain Mouth and Towpath Bend, sends seven junks and charters a rescued hull. The court breaks its charter in 710. Both runs muster and send the host to Red Stair in 711. The chronicle dates the battle to the close of 712. The next playable year is 713.

- **crown** accepts Tao's pact in The Two Brass Cups, pays the arrears in Third Raft and gives relief. Hei wins 197 to 193, takes the imperial seat and opens 713 with five districts, 125 host, 93 peace, 21 silver and 20 rice.
- **replay** repeats the old clicks. Hei declines Tao's offer, collects the back tax, gives relief and buys rice. Yun wins 193 to 192. Hei remains independent with four districts, 116 host, 77 peace, 47 silver and 48 rice.

Each branch verified the two petitions, a real march against district zero, the expected result and intact game state. Both ended with eight recorded voyages and two charts. The branches change several decisions together, so their scores do not isolate the effect of a pact.

## Historical run at cb43253 or earlier

Seceding in 684 left Hei exposed. Sen took Blue Posts in 687. In the successful replay, two early levies secured Lease the Piers. I bought relief, irrigated Chain Mouth and Towpath Bend, put markets in both and sent seven junks. Chartering a rescued hull added one voyage to the ledger. I took the escort at the succession, bought rice ahead of mobilization and broke the charter in 710. In 711 I clicked Red Stair at (510,465) and ordered the attack. Dais and Tao joined Hei in pacts during the campaign. The court held Red Stair on opening 713. The old charters lapsed. Hei held five districts with 125 host, 93 peace, 14 silver, 20 rice, two charts and eight recorded voyages. The record passed intact(). Replayed successfully with the revised terrain plates.

## Camera and selection

- The original invisible army box caught the click on Towpath Bend (603,418). Registering the visible diamond fixed it. The latest plates passed 57 of 57 center taps at the opening lens, 1327. The underlying terrain alone missed one center, where the marker handled the click correctly.
- The district arrows cycled all 57 entries and wrapped. Center district put each within six pixels of the target on both axes. All 57 centered clicks selected that district.
- Centering Chain Mouth at 2300 produced 22 unobscured label centers. At 4060 there were eight. Taps on the Towpath Bend label at (436,398) and (377,345) opened district 15. The screenshots and panel text agreed.
- At 645 all 15 court banner centers remained clickable. Large banners covered 11 projected district centers and received those clicks. Zooming in or using the district arrows reaches the covered districts. Near the horizon some banners can overlap, for example Suy and Hei after a horizontal rotation of 1770 from Home.
- The 128-action stress pass combined drags, wheel events, arrow keys, hover, taps and map mode changes. Home restored the initial view. Comparing the bound records before and after found no changes.
- A tiny drag of -7 from the starting yaw of 6 originally flipped all the figures by half a turn. A fresh render with signed angular differences and the revised plates confirmed the fix.
- The historical build dropped the former capital's marker and label. Under the oath rules, centering on Red Stair in 713 and tapping (748,437) or (748,455) selects Chain Mouth. The marker now registers district control 114.

## Reproduction from the game directory

With the two compiler front ends available on the path and the pack and scratch directory supplied locally, use the following commands. Replace game.pack with the pack location when needed.

~~~text
humboldt run source/weave.txt =playbasin --read source --output playbasin-link.txt
helio run playbasin-link.txt game.pack "=205 1 tour stress" --allow functions --steps 300000000000 --memory 1000000000
helio run playbasin-link.txt game.pack "=205 1 sweep far sweep home 205 27 sweep near sweep" --allow functions --steps 300000000000 --memory 1000000000
helio run playbasin-link.txt game.pack "=replay log history" --allow functions --steps 200000000000 --memory 1000000000
helio run playbasin-link.txt game.pack "=crown log history 401 27 t748,437 log t748,455 log" --allow functions --steps 200000000000 --memory 1000000000
helio run playbasin-link.txt game.pack "=205 1 d-7,0 bmp" --allow functions --steps 15000000000 --memory 1000000000 --output playbasin.bmp
~~~

The numeric inputs identify the rendered control to click. The crown route depends on this seed, calendar and balance. A future balance change can alter its result.
