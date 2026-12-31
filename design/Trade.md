# The price at the far end

Ami sells pepper cakes to Sen. A clean road pays the nursery at home. It can also feed the very army that will come back down the causeway. The stewards ask for six silver and four rice to see the consignment through. Before you pay them, check where Sen is marching.

## Reading a road

Each [basin](basin-roads.md), [western](spine-roads.md) or [eastern](tide-roads.md) charter names one place of work and one customer. The carrier begins at the district in the original charter, wherever its government now sits. A living buyer takes delivery in its current capital. After the buyer disappears, the new holder of the old capital inherits the warehouse. A shortest path follows the district roads and ferries, with ties in district order. There can be several equally short paths. The long sea passages opened by charts are military options.

Trust below 25 closes the stalls. An escort can pay arrears even during a strike. Each payment buys five trust, once per year. Trade can resume that year if trust reaches 25. The same order covers high water, troop movements, palace requisitions, short rations and false tolls. It cannot reclaim a captured workshop or force open an occupied road. Recently captured stops use the same recovery timer as construction. The free cities of Tao and Dais also lose passage through a contested intermediate stop unless they hold it, have a pact with its holder or have 60 regard there.

The duty of each group is different.

| Charter | A reason to keep the peace |
| --- | --- |
| Vassal | The Spring Keepers and Night Jury send one host every second year on clear roads with at least 40 trust. Below 40 the levy and ordinary local defense disappear. |
| Free city | At 55 trust a market at the source earns another silver. Markets also bolster the local defense. |
| Service guild | At 65 trust an open shipment replaces one soldier while the host is away. Towers let the guild shelter the neighborhood. |
| Outlaw band | At 40 trust a night boat delivers an extra rice unless the crown has taken the trade. A band at 50 can skirt passing armies. Direct war with the buyer still matters. |
| Secret society | The Gate Listeners hear alarms anywhere on their own land. At 65 trust a tower above their workshop brings one extra rice. Their network also helps shipments skirt armies at 50. |
| Household | A source with irrigation and 60 trust supplies another rice. In a strike the families keep one rice out of the kitchen. |

An open trade earns one silver. A crown monopoly takes another silver and slowly presses trust toward 37. A local license earns one rice at 50 trust and draws trust toward at least 72. A market lifts the target by five. Calm years with adequate stores allow damaged trust to recover. Occupation, unrest, requisitions and graft work against it. At 52 peace and 20 rice even a striking group can recover two trust per year. Allies, keepers and householders ordinarily defend the source and its immediate neighbors. The maximum local bonus is six, and the worst penalty is five. Losing the anchor costs the parent court the entire defense network.

The cargo itself matters to the buyer. Wet weather makes gate felt valuable. Lin's liners and Hei's quick-release toggles replace troops for different duties. Nar brings litters to a battlefield. Vel lifts the barriers during wet seasons. Oiled silk makes a voyage out of Ami more profitable. The fifteen exact delivery effects appear beside their implementation in [ferries.txt](../source/ferries.txt).

## At the turn of the year

1. Once commands are in, each AI council considers an escort. It needs at least 18 of both stores before it spends. A strike, threatened district, marching host or low trust make the spending more likely. Players keep control of their own wages.
2. The annual account includes the seller's silver, rice and host. Winter battles can then change the road or its buyer.
3. The carriers inspect every route before delivering any goods. Escorted convoys that survived the winter get through. For other convoys the state of the road after battle decides arrival. The state of trust then adjusts and the buyer receives the cargo. An open buyer cannot set off a chain of fresh decisions by feeding another seller in the same inspection.
4. The five traveling groups choose among surviving courts. Low stores attract Pona. Tuk hears of unrest, Eni of war, Suon of markets and Lei of tribute. Each year away increases a court's priority. The itinerants spread out before doubling up, and their destinations are fixed until the next winter. The first generation can petition directly in the age of Sluices. Later portraits stand for the inherited work of each company.
5. The standing army checks the new supply road. A disruption costs nine points of ration flow. A paid shipment still open on arrival contributes six supply to the barracks, independently of next year's escort.

## Replaying the checks

With the rebuilt book, link [playferries.txt](../source/playferries.txt) through the game's ordinary Humboldt linker. Give the linked program the book as its single input. It verifies 855 shortest path requests using independent distance labels, travel to all intact courts over 16 seeds, a successor at the destination, all fifteen delivery effects, escort limits, strikes, military blockades, local defense, a save under escort and a pair of matching annual replays. It then runs a 200-year campaign from each court. The player surrogate answers letters and pays escorts on interrupted routes. The other fourteen courts use the production AI.

The close-of-decade checks cover the save invariants, route forecasts and income bounds. A campaign may continue after the player's court falls. The output counts one living court for one year as one observation. These are scripted mechanics checks. The player surrogate does not pursue a conquest strategy.
