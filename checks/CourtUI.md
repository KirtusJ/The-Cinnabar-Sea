# Court and field review

## Questions for the player

* Who rules here and which troops would I send? The top seal names the player's court and legal status. **In arms** counts all three possible formations. The district shows the owner's regulars separately. The order panel names the player's force on a foreign march. **A** opens army command.
* Can I afford this? Each court warrant shows the price, or the tax proceeds and unrest cost for a levy. One seal pays for one order. Hovering previews consequences or the reason for refusal. The red lantern opens the guest list and makes no payment until a guest is chosen.
* Is this an order or an inspection? Selecting foreign land shows its approach and present odds. **Send army** commits a march. **War council** explains the forecast. The threat line opens local defense orders against the army that actually threatens the district, even if its ruler's regulars are home.
* When do I lose the opportunity? The year, pause state, speed controls, remaining seals and year close share one strip. The mission beside them shows its current threshold. Select it or press **M** for all promises.

## Controls and comparison

Paradox groups date and time controls in the [EU4 manual's status zone](https://forumcontent.paradoxplaza.com/public/79250/EuropaUniversalisIV_Manual.pdf#page=22). We used that grouping and placed the seals by the year close. Its [toolbar keeps zoom and the log accessible](https://forumcontent.paradoxplaza.com/public/79250/EuropaUniversalisIV_Manual.pdf#page=30). Here the map keeps **+**, **-** and **Fit** at its left edge while **Chronicle** remains available on every inspector page. The comparison concerns task placement and discoverability.

The negative controls use published inputs from small independent games. [Crown & Steel](https://marxel1.itch.io/crown-and-steel) assigns speed to 1 through 3, selection of all armies to A, and map switching to M. [Eternal Conquestium](https://xoxogamewolf2.itch.io/eternal-conquestium) describes army selection or movement with a right click. We replayed the potentially ambiguous inputs in this game. Here the numeral keys change tabs, A opens army command, M opens promises, and the app maps right click to Escape. No competitor executable was run or benchmarked.

## Reproducible checks

Weave `playcourt` instead of `capture` and run the linked source with the ordinary game pack, functions and time enabled. The test uses the game's actual type metrics, hit table, frame renderer and dispatch code. No save slot is opened. The optional second argument `=306` emits a 1920 by 1080 Dais feast preview bitmap.

| Probe | Result |
| --- | --- |
| Eight orders and five tabs at each of 15 starting courts | 195 of 195 centers resolve to the intended widget |
| All 45 missions with a three-digit progress value | Maximum 344 pixels in 413 |
| 24 order descriptions at all 15 starting courts | All 360 fit three lines |
| Road and ferry lists for 57 districts | Maximum two lines |
| Dais, 1 2 3 M A, inspect Nacre Steps, Escape as mapped for right click, hover lantern, open and dismiss guest list | No march, time advance, silver, rice or seal spent |
| Synthetic secondary formation threatens White Bowl while the attacker's regulars stay home | Alert identifies the 28 troops and targets White Bowl |

Visual checks included imperial Court, own works, foreign approach before and after dispatch, negotiations, sailing, and the Dais feast hover. The bitmap probe checks the 1920 by 1080 canvas. It does not exercise a desktop compositor, SDL mouse transport, full-screen scaling, every future ruler name or every late campaign event.

## Army accounts and foreign letters

The **Standing armies** row separates upkeep from the existing income estimate. Estate income on the line above excludes that debit. At the opening of Yun after the first choice, 87 troops appear in arms and 76 count towards the bill, for 3 silver and 9 rice. The rows sum to 12 silver and 4 rice gained. Patrons can subsidize units that stay home.

A synthetic payroll test sets 155 regulars, 57 charter troops and 45 watch troops. The royal mission counts 155. The live total is 257. The existing historic record stores a single byte, so the atlas explicitly displays 255+ at saturation. Home upkeep for the test is 8 silver and 25 rice. When both sponsored formations march the same troops cost 10 silver and 32 rice.

The letter test adds troops to an envoy's charter. The current offer's total changes while the quoted regulars stay fixed. The stored letter survives a later muster with its original wording. The archive keeps its original byte layout.

## Responsibilities

`porcelain` draws map legends and framing. `chronicle` owns the account strip, notices, standings and history. `petitions` composes the inspector. `warrants` holds labels, drawn symbols and previews, drawing prices and refusal reasons from the order rules. The new probes in `playcourt` are separate from the release entry point.

## Reducing the button grid

Putting drill beside general selection in the [EU4 changelog](https://store.steampowered.com/news/posts/?appgroupname=Europa+Universalis+IV+Collection&appids=236850%2C241364%2C278711%2C241369%2C241370%2C295222%2C295221%2C278712%2C279621%2C241368%2C278710%2C241371%2C310030%2C279623%2C241372%2C279622%2C279620&enddate=1591691626) is a useful example of displaying information where it changes a decision. In the [Dais inspector](../docs/plates/Orders.png), keep Nacre Steps selected and switch companies. The three forecasts stay beside the signals. A line marks the selected signal. Plain labels and small glyphs carry repeatable actions. The red ribbon commits a march. The bottom strip has a second ribbon for closing the year. A whole menu choice is a target at the [high table](../docs/plates/Supper.png).

Two more input patterns provided negative controls. [PACTA](https://reegee.itch.io/pacta) describes a territory click that can attack. [Europa Dominion](https://europedomination.itch.io/dominion/devlog/1711250/europa-dominion-devlog-the-road-to-10) discusses edge scrolling with menus open. We used the written descriptions to test the opposite expectations here. In [playhall](../source/playhall.txt), inspecting a foreign district must preserve the campaign bytes. A forced invasion in a disposable copy must change them. Repeated edge and wheel inputs behind a menu must preserve the camera. A forced rotation must trip that comparison. Both detectors caught the injected changes. Releasing over a different control also left the original order unissued.
