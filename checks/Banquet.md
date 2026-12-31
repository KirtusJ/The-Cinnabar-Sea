# The high table

To try it in Dais, open **Court → Hold feast**. Leave or press Escape to decline. Move over a guest to put a steaming dumpling on their plate. Give the first bowl with a click or the 1, 2 or 3 key. The decision goes straight to the chronicle. One feast costs one seal and 21 rice. Only a confirmed choice spends either.

Oto's salt bird, Ulu's duck, Mian's measurements and the other kitchen stories use the same people as the road petitions. A return within four years brings a second scene. Let a different guest take the seat and the former guest repays the invitation.

| First bowl | Immediate effect before caps | What the guest brings next time |
| --- | --- | --- |
| Local household | 14 trust and 7 peace | 7 silver toward the wine |
| Troops | 16 supply, 18 less fatigue and a watch through at least next year | Open gates and dancing for 4 peace |
| Foreign guest | 6 fame and 16 mutual regard | A gift to the carriers for 8 trust |

The watch can bind the tower company to its post. The company due to fight first gets the food. Ties favor regulars, then charter troops, then the watch. At home the first staffed company in that order gets the food. If there are no soldiers, neighbors post a watch and no empty staff record gains supplies. Feeding an expedition works even when a camp order would have to wait for its return.

A trading partner sends a guest from the court that holds the destination. Domestic cargo leaves the invitation open to a rival, ally or other surviving ruler. If no one else survives, Eni takes the seat for 6 peace in place of regard. An exiled donor cannot pay an old bill. The R talent adds two fame per level to every choice.

## Verification

The Humboldt entry is `source/playbanquet.txt`. Use the project's woven executable with the same packed images, font, catalog and meshes as the game. The following commands ran from the parent workspace.

```text
tool/Humboldt/humboldt.exe run game/source/weave.txt =playbanquet --read game/source --output pass3/supper/playbanquet.txt
pass2/third.exe run pass3/supper/playbanquet.txt work/game.pack --allow functions --allow time --memory 1000000000 --steps 15000000000
```

| Check | Observed |
| --- | --- |
| 15 courts and all three decisions | 45 save and reload pairs, 135 follow-up combinations at the four-year boundary, expiry checked in year five |
| Cancel or fail | Escape, Leave and a stale offer with 20 rice preserved the serialized game byte for byte. No seal, insufficient rice and a second dinner that year were refused. |
| Guest branches | In threshold fixtures each of the 15 households withdrew its refusal and each of the 15 foreign guests could be followed by a signed pact. Checked a vanished donor, a replacement envoy and the last surviving court. |
| Army routing | A Dais charter march and a separate tower fixture each received food on the road to Pel. Other staff records stayed unchanged. A two-front fixture checked priorities and a changed watch patron preserved the original name in the chronicle. |
| Readback | Four deliberately malformed feast records with valid checksums were rejected. Checked the final campaign year, the fame talent, caps and a town with no soldiers. |
| Illustration | 60 court and age compositions matched their cached redraws exactly at 1920 × 1080. The projection was restored and each new age changed the scene. Seven banquet letters produced 21 distinct court and letter combinations with no ledger or camera change. |
| Layout | Measured headings, both rounds of stories, prices and benefits with the game font, including all 57 destinations. Visually reviewed the opening art across all 15 courts and the Dais letter and return meal. |

## Paired campaigns

The Dais sample used seeds 684 through 731. Each attempted a muster, a move to the departure district and an attack on Miro. The test kept the 34 starts in which a feast could legally be held while that march was still active in the second year. The two branches shared the same save. One used a seal on a military dinner and the other left it unused.

All 34 dinner branches entered the winter with higher projected attack strength. Across these particular seeds, Dais took the target in 9 branches with dinner and 7 without. Two results changed in its favor, starting with seed 696. This comparison does not measure the opportunity cost of spending the seal on some other available action.

Three observer campaigns, seeds 684, 1461 and 2238, ran for exactly 200 years each with save and reload at each age boundary. At this balance snapshot all fifteen courts held at least one feast across the three runs. They gave 52 first bowls to local households, 43 to troops and 55 to visiting guests. The age totals were 34, 35, 39 and 42. These are observations from one tuning pass. The test checks the branches and calendar, without fixing the AI to those counts.

The figures are the game's existing Blender meshes rendered by Heliograph. The terrace, pavilion and serving dishes are illustrated in Humboldt. Review of the art and input used the packed renderer and normal game handlers. This check does not measure desktop presentation timing, audio or hardware input latency.
