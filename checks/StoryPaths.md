# Witnesses after a first charter

The court owns its decision. The household has to live with it.

## Starting claims

The old campaign stopped accepting travelling and household petitions in year 50 and stopped opening field bundles in year 46. It stopped accepting printer apprentices after year 164. One national memento was fixed to year 105 plus court number. Calling these failures of the random draw would give the wrong remedy. The deadlines were explicit in `halls`, `messengers`, `oaths` and `letterssea`.

The review uses the two compiled Canary modules from Lattice, then fixed and unprompted tests against the actual Humboldt game. A graph can find a disconnected consequence. It cannot prove that an unassisted campaign will ever satisfy that consequence's conditions.

## Lattice changes and negative controls

The first pins compare household cutoff, first field call, field return, new apprenticeship, the scheduled national memento, maximum post identifier and campaign duration. Role 1 marks a deadline. Role 2 marks a routing or catalog dependency. 200 in a cutoff position means that the campaign itself is the only terminal boundary.

~~~text
lattice_pins [[50,200,1,46,200,1,50,200,1,164,200,1,105,0,2,80,126,2,200,200,1],7,[0,0,0,0,0,0,0]]
result 1   a2 [1,1,1,1,2,2,0]
~~~

The first component begins with a founding verdict. It can yield a local license (81) or a monopoly (82). Either can lead to protection (83) or seizure (84). The reply can retain or reverse the original charter. The second component starts with lawful escalation in an occupation (91). Its two responses lead separately to testimony (95) or a clandestine exchange (96).

| Node | Meaning |
|---|---|
| 0, 1, 2 | Founding verdict, local license, monopoly |
| 3, 4 | Family custody, official custody |
| 5, 6 | Revised license, revised monopoly |
| 7, 8, 9 | Eligible occupation, release prisoners, escalate |
| 10, 11 | Testimony, clandestine exchange |

~~~text
canary_reach [[0,2,4,6,8,10,10,10,12,13,14,14,14],12,[1,2,3,4,3,4,5,6,5,6,8,9,10,11],14,[0,1,1,1,1,1,1,0,1,1,1,1],[0,0,0,0,0,0,0,0,0,0,0,0]]
result 12   a4 [0,1,1,2,2,3,3,0,1,1,2,2]
canary_reach [[0,2,4,6,8,10,10,10,11,12,13,13,13],12,[1,2,3,4,3,4,5,6,5,6,8,10,11],13,[0,1,1,1,1,1,1,0,1,1,1,1],[0,0,0,0,0,0,0,0,0,0,0,0]]
result 10   a4 [0,1,1,2,2,3,3,0,1,4294967295,2,4294967295]
~~~

Removing the escalation edge isolates precisely the second answer and its follow-up. The ordinary prisoner exchange and all the charter branches remain available.

## Further branches

Each addition changed the upper letter index. The original archive slots, 200-year horizon and the seven-byte decision header remained fixed. The header is followed by the effect fields. The six routing changes cover new households and the court, competitive schools, the Three Petitions, pilots, later households and exile, and the Great Firing.

~~~text
lattice_pins [[80,126,2,126,130,2,130,159,2,159,171,2,171,176,2,176,190,2,200,200,1],7,[0,0,0,0,0,0,0]]
result 1   a2 [2,2,2,2,2,2,0]
~~~

These checks use the `canary_reach` export from `tool/graph.canary`. The first argument stores offsets. The third lists each node's outgoing edges in order. The fifth marks the root with a zero. A removed edge should knock out exactly the scenes or answers that depend on it. Each pair uses the same node order and the same entry point.

**Three Petitions.** In this graph the nodes are the opening (0), a chair (1), its two decisions (2–3), victory, concession or defeat (4–6), displacement with land or in exile (7–8), invitation (9), taking a side (10), a rival invitation (11), staying or breaking the oath (12–13) and the old sovereign's approach (14). Suppress displacement and the option to break a pact. The two displacement letters and the broken oath disappear. The concession and the opportunity to stay survive.

~~~text
canary_reach [[0,3,7,10,13,13,13,13,13,13,14,15,17,17,17,18],15,[1,9,14,2,3,7,8,4,5,6,4,5,6,10,11,12,13,10],18,[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
result 15   a4 [0,1,2,2,3,3,3,2,2,1,2,3,4,4,1]
canary_reach [[0,3,5,8,11,11,11,11,11,11,12,13,14,14,14,15],15,[1,9,14,2,3,4,5,6,4,5,6,10,11,12,10],15,[0,1,1,1,1,1,1,1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
result 12   a4 [0,1,2,2,3,3,3,4294967295,4294967295,1,2,3,4,4294967295,1]
~~~

**Pilots.** Nodes 0–11 correspond to letters 160–171. Removing 161 → 164 closes the secret tables, their sequel and the secret pilots ending. Public and harbor chains can still conclude.

~~~text
canary_reach [[0,2,4,6,7,8,9,10,11,12,12,12,12],12,[1,2,3,4,3,5,6,7,8,9,10,11],12,[0,1,1,1,1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0,0,0,0,0]]
result 12   a4 [0,1,1,2,2,2,3,3,3,4,4,4]
canary_reach [[0,2,3,5,6,7,8,9,10,11,11,11,11],12,[1,2,3,3,5,6,7,8,9,10,11],11,[0,1,1,1,1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0,0,0,0,0]]
result 9   a4 [0,1,1,2,4294967295,2,3,4294967295,3,4,4294967295,4]
~~~

**Great Firing.** Nodes 0–13 correspond to letters 177–190. The first hearing opens two different routes to Standards. Only 178 can lead to War Iron, and only 179 to Crown Glass. A cold final pour suppresses 190 across the three schools. The 75 heat threshold is tested when the last hearing actually opens.

~~~text
canary_reach [[0,2,4,6,7,8,9,10,11,12,14,16,18,18,18],14,[1,2,3,4,5,3,6,7,8,9,10,11,12,13,12,13,12,13],18,[0,1,1,1,1,1,1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
result 14   a4 [0,1,1,2,2,2,3,3,3,4,4,4,5,5]
canary_reach [[0,2,4,6,7,8,9,10,11,12,13,14,15,15,15],14,[1,2,3,4,5,3,6,7,8,9,10,11,12,12,12],15,[0,1,1,1,1,1,1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
result 13   a4 [0,1,1,2,2,2,3,3,3,4,4,4,5,4294967295]
~~~

## Checks against the game

Weave each named entry in `game/source` with `weave.txt`. Give rules tests the compiled book and give visual tests Heliograph with the packed game.

| Entry | Scope of the check |
|---|---|
| `census =1 =1 =3` | Both responses to 105 household and five traveler petitions, envoy conflicts, recalled field post and first and last private archive entries. Compared every annual close for all 15 player seats against runs reloaded every seventh year. |
| `playwitnesses` | 18 settlement paths, 12 displaced claims, pact and palace rulings, late printing, occupation, recall, 60 charter paths and both heirs through three exiled successions. |
| `playseals =1` | 120 openings and 15 extended runs. Covered 105 of 105 original household cards, 220 of 220 decision effects and 75 of 75 household and guest combinations. |
| `playbanquet` | 135 returns, 51 illustrated letters, 600 AI winters and a matched attack comparison. |
| `playtypography` | `books1` and `books2` followed each of the 15 seats through 200 years with the first or second response. Also checked archive navigation, live labels, forecast text and zoom. |
| `playpostcards` | 596 cases at native size. The longest option used 364 pixels and the longest account 411. Checked all 15 service buttons, refusal of a second press, reloads and both answers for all 14 foundry letters after a change of rival. |

These direct tests force otherwise rare conditions, such as a displaced claimant writing from exile. They establish what happens when those conditions occur. They give no estimate of how often they occur.

## Does the Great Firing crowd out the court?

We tested a development snapshot using `census =1 =4 =5`. That runs each of the fifteen player seats on four seeds. The mixed adviser makes decisions and issues orders. In exile it answers letters and checks that it cannot levy. It leaves the exile seal unused, so these runs understate the possibilities for a player seeking a return. Its 60 campaigns of 200 years each get a separate row in the output. The final legal order is in 883. The census also checks that further orders fail.

The three runs share a book, source snapshot and seeds. In the first copy `nextLetter` substitutes `q=0` for the call to `kilnHearing`. In the second copy `w%5<0` bypasses the special opportunity for the two expiring stories. The third uses the ordinary `w%5<2`. Both expiring stories must satisfy their normal rules and must still be unread. A delayed foundry can offer its hearing again.

| Measure across 60 campaigns | No foundry letters | Foundry first | Shared priority |
|---|---:|---:|---:|
| All private rulings | 3,414 | 3,452 | 3,443 |
| Words in titles, bodies and options | 187,219 | 190,785 | 190,318 |
| Foundry rulings | 0 | 303 | 294 |
| Foundry openings | 0 | 54 | 52 |
| Foundry conclusions | 0 | 48 | 47 |
| Two masters of iron (105) | 49 | 30 | 46 |
| The other census (106) | 29 | 11 | 36 |
| Blue at the wrist (102) | 42 | 25 | 17 |
| Second-generation local cases (81–84) | 114 | 114 | 114 |
| Third-generation appeals (172–173) | 37 | 31 | 40 |
| Pilot conclusions | 57 | 57 | 57 |

The foundry can displace stories that only make sense between two discoveries. Leaving room for the iron and survey disputes brought both back. The early powder accident still appears less often. A court that has already built powder locks is too late to hear it. One changed ruling can alter a war and the subsequent lives of its witnesses. These are whole-campaign effects. We cannot infer which one decision displaced a particular letter from this table.

### Shared priority by age

| Years | Letters | Landed years | Longest landed silence | Petitions | Pilots | Foundry | Battles | Threat years | Key notices |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 684–733 | 1,085 | 3,000 | 5 | 99 | 31 | 0 | 130 | 73 | 77 |
| 734–783 | 933 | 2,949 | 4 | 61 | 237 | 11 | 345 | 224 | 80 |
| 784–833 | 753 | 2,606 | 5 | 65 | 25 | 178 | 310 | 227 | 77 |
| 834–883 | 672 | 2,360 | 7 | 43 | 0 | 105 | 326 | 217 | 65 |

The 52 opening foundry letters arrived on average 107.69 years after the start. Of 49 workshops reaching a third hearing, 25 chose Standards, 15 chose War Iron and nine chose Crown Glass. Eleven of the 47 that finished made the last pour at white heat. The calendar determined the reporting column alone.

The average conceals important differences. In seed 1 Yun heard 55 letters and fought no battles. Iro heard 63 letters and fought 28 battles. In ten years Iro had a visible threat and a decision together. Hei spent 104 winters in exile and never opened the foundry. A court can go quiet when the conditions for its next story collapse.

The word count splits on whitespace and excludes the internal option prefix, predictions, status and instructions. Battles include raids involving the chosen seat. Each spring with any visible threat counts once. Key notices include a change at Red Stair, a petition contest opening or closing, and the chosen court's own exile, restoration or loss of authority through publication. Landed years sample the beginning of the decision window. Exile closes in the raw seat table sample its end. Some years have several notices. These figures measure reading load and competing demands, without estimating a human player's reading time or enjoyment.

## Clink and the ration roll

The later school story occupies three appended catalog rows and four spare bytes per court. The school, founding choice, first hearing and return remain available after a move of the capital. No earlier letter number changed. The first four pins below track the highest letter, number of story rows, highest reserved household byte before the date table and denominator of the opening draw. The last two guard the campaign duration and the size of a G save.

~~~text
lattice_pins [[190,193,2,258,261,2,33,37,2,7,41,2,200,200,1,57344,57344,1],6,[0,0,0,0,0,0]]
result 1   a2 [2,2,2,2,0,0]
~~~

The graph begins at an eligible school (0). Protection (1) can lead to an audit (2) and lawful or auctioned tickets (3–4). Recruitment (5) can lead to a pension hearing after combat (6), followed by payment or confiscation (7–8). The controls withhold a quiet, provisioned district or a subsequent battle, respectively. The missing hearing and both its endings disappear. The other family can still bring its case.

~~~text
canary_reach [[0,2,3,5,5,5,6,8,8,8],9,[1,5,2,3,4,6,7,8],8,[0,1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0,0]]
result 9   a4 [0,1,2,3,3,1,2,3,3]
canary_reach [[0,2,2,4,4,4,5,7,7,7],9,[1,5,3,4,6,7,8],7,[0,1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0,0]]
result 6   a4 [0,1,4294967295,4294967295,4294967295,1,2,3,3]
canary_reach [[0,2,3,5,5,5,5,7,7,7],9,[1,5,2,3,4,7,8],7,[0,1,1,1,1,1,1,1,1],[0,0,0,0,0,0,0,0,0]]
result 6   a4 [0,1,2,3,3,1,4294967295,4294967295,4294967295]
~~~

The actual queue admits a new case on one draw in 41, three years after another letter and only if an urgent or pilot hearing has not taken the opening. A school must be working. War, fewer than 18 rice or a ceded home wharf reopened by pass or pact supplies the occasion. An existing case skips this draw. It can wait longer than three years and never displaces a death, field post, obligation to a household, imperial petition, immediate war report or pilot hearing.

`playclink` exercises four outcomes for all fifteen courts from three starting years, 690, 783 and 880. The last return is in 883. Its 180 cases include pending saves, repeat clicks, authority to answer, both financial and secondary effects, a changed recorded branch, and a return in the same year as its opening. Separate controls remove the school, close it, change its owner, occupy the wharf, let a passage expire, exile the court, send an army to the school or simulate a bad harvest. A delayed audit can still arrive if nothing else has arrived in the meantime.

`playpostcards` checks all three letters at 1920 × 1080. Both rulings on each letter fit the receipt panel under each of the 57 district names, for 342 combinations in addition to the letter tests. It can also take a G save with an unanswered dispatch to draw the actual page.

Before and after readers agreed on 708 fields across 177 previously recorded dispatches. The comparison used two Iro F saves, the Kha F save and a Miro G campaign through 880. The title, body and both responses were compared individually. An opening Yun D save and a 200-year observer G save loaded too, with no letters in either.

### The game in the wild

An early trial gave the school one chance in seven at an eligible opening. Fifty-one of 60 courts got the same joke. A later trial with a rarer opening still required perfect peace for the auditor to visit. In one campaign it took 84 years. We changed the test to the safety of the home front and put the cook's answer in the minutes, where another generation could read it.

We reran `census =1 =4 =5` on the revised build, then repeated it with just the `rationRoll` call removed from `nextLetter`. The seeds and book were identical. This pair comes from a later build than the foundry comparison above.

| Player rulings | 684–733 | 734–783 | 784–833 | 834–883 | Total |
|---|---:|---:|---:|---:|---:|
| Without Clink | 1,062 | 930 | 749 | 665 | 3,406 |
| With Clink | 1,062 | 931 | 774 | 691 | 3,458 |
| First school visit | 0 | 4 | 6 | 5 | 15 |
| Audit or pension claim | 0 | 4 | 5 | 4 | 13 |

The school accounted directly for 28 rulings. Other changes followed from different decisions, including at AI courts. Of 60 player seats, 45 never got the opening. Seven hid the roll, all seven received the audit, eight supplied a copy and six received the pension case. The other two had no return before the last winter. All 15 openings in this small sample occurred during war. The separate hunger and freight triggers have direct coverage only.

In seed 4 Dais had a single district, three wars, 15 rice and 100 wear. At Tapstone in 867 the court spent eight rice to protect the families. Three years later it sold the right to issue their tickets. In seed 3 Iro first heard the spoon at High Tooth in 879. The auditor got there in 882.
