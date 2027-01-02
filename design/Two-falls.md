# Two falls, one chair

The Ash Interregnum and The Water Sits Down were written apart, from the same game at 8b6326d. Each ended the Empire in its own way and put its own god on the throne. This is how they became one game. [The guide for players](../docs/TheFall.md)

## The rule

**One campaign, one tenant.** Both stories look at the same seat and the same vacancy. Nothing is chosen in a menu, because a menu would tell you how it ends.

| Name in [ashcore.txt](../source/ashcore.txt) | True when | What it does |
| --- | --- | --- |
| `fallWet(g)` | Gonggong sits, or has sat | Ash orders, witnesses, regents, heirs and summonses are closed. **X** opens his page |
| `fallRests(g)` | Nacre has arrived, the campaign began in an Ash opening, or the ferries refuse every crown during a vacancy | No office shuts and the chair is not offered |
| `fallClaims(g)` | Three or more offices are dark, before winter 834, and the water does not rest | Strain alone cannot make the throne vacant |

`fallClaims` exists because the two clocks ran at different speeds. In the first joined build strain always emptied the throne long before the sixth office shut, and the water came to nobody.

## The order of a winter in a vacancy

1. Offices go on shutting. An empty throne has authority 0.
2. Nacre's invitation is tested, once, nine winters in. Until then the water waits.
3. With six offices dark between 724 and 834, a player who can pay is asked. Otherwise the winter rolls 1 in `FALL_LINGER`, which is 12. Another court that can pay takes the chair 1 time in 8. If none does, he sits.
4. A claimant who wins the seat in the meantime opens a calendar, and `fallOpens` lights all six offices.

Twelve was chosen by trial. He should come to between 5 and 10 campaigns in a hundred, and a claimant should have time to get home.

*I am* during a vacancy founds a dynasty through Ash's own succession. If a court has carried the seal away, he still sits at Red Stair. He is a river, and the chair he was asked about is there.

## What was given up

- **Water's question after a conquest.** It had four answers about what a captured capital is for. Ash asks the same with a household, an heir and a regent, so that one stayed. Order 9 in [design/Water.md](Water.md) is no longer used.
- **Ash's own fall, once three offices are dark.** The occupier can still end the office on purpose.
- **A third story.** Two gods in one campaign would need a reason to meet. Neither author wrote one.

## The ledger

The save keeps its 57,344 bytes and the name `SEA684.G`. The stories never wrote to the same bytes of the campaign block:

| Bytes of `g[12]` | Owner |
| --- | --- |
| 11264 to 12288 | Water and its finds |
| 14272 to 14392, 14880 to 15000, 17904 to 18000, 19840 to 20000 | Ash |

Only news codes 127 to 137 meant two things. Water's moved up by 40. A save from the separate Water edition is recognized by its empty Ash register, and its news is renumbered when it opens. `--check-save` reports "Round trip differs" for such a save, because it is written back with the new numbers. A save from the separate Ash edition opens unchanged.

## The programs

Humboldt's tools stop at 262,144 bytes for one program, and the joined game is longer.

- **Windows and Linux.** The main program is made with Ash's larger tables, up to 384 KiB ([ashprofile.txt](../engine/ashprofile.txt)). Water is a second checked program of ordinary size inside the same file. The receiver that checks both is the original one.
- **Tailorbird OS** starts programs with its own maker, which keeps the ordinary limit. There the game is three programs. The third, [seaash.txt](../tailorbird/pages/seaash.txt), draws and answers the Ash pages, the post, the dragons, the crown and the guide. It is built from the same source files and sends back strokes instead of pixels. The trial disk checks that an order through it gives the same ledger as the order without it.
