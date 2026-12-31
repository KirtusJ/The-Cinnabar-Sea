# The keys of the district

These are development trials of the 200-year campaign. A seed fixes decisions
and rolls within a build. The same seeds diverge when a commander gets a new
legal choice, a city survives an extra day or a merchant changes the price
of grain. A high battle count alone says little about the experience.

## Who holds the keys

A successful invasion puts our colours over a district. The army can use its
road immediately. Its former court retains the right to ask for it at peace.
The occupier pays 1 silver and 2 rice per district per winter. Its workshops
and tower stay shut while that claim stands. The local ordinance can change
the help offered to a garrison. Recapture removes the claim. A third court
taking an occupied town answers to the court it just defeated.

The settlement model separates today's lines from the claims being given up.
A row or a ring on the map cycles the same clause. Keep a town, return it or
pull down its tower and return it. The map and both district totals preview
the result together. The envoy tries to recover lost districts. When pressed,
the envoy spends silver before surrendering a key. Silver transfers range from
40 paid to 40 received in steps of 20 and must fit both treasuries. Four
winters of truce become eight under merchant passes, with annual income on
both banks. The other court weighs the relative costs, the strength left,
the fighting, the time since contact and the terms. Declining a draft leaves
the war untouched.

No fixed number of districts ends bargaining. Holding every district ends
that court's territorial defence immediately and sends its government into
exile. A treaty cannot exile anyone. A simultaneous exchange of the two last
capitals is possible. On return of Red Stair the imperial seat changes again.
These are bilateral wars. Allied and league support affect the field without
giving allied courts the ability to ratify someone else's claim.

## Consequences worth testing

* A war begins on departure. An accord cannot bypass negotiations. A peace
  needs contact. If both columns turn back before meeting there is no
  automatic truce. An invitation to talk costs no seal. A human court must
  sign to agree. No terms overwrite a fallen campaign at the year limit.
* A raid steals silver and provisions, interrupts work, and goes home.
  Repeated raids on a recently looted road give a quarter share. The second
  successful raid in a war can call out the households. A capital held by
  force can do the same. On repeated occupations the computer courts
  consider traditional rivalry, dwindling holdings, peace and ambition.
  A player may call a general levy after contact, or answer a letter about it.
  Once per war, the caller gets 18 reserves and takes 5 wear and a loss of
  6 peace. The other court gains 12 reserves and loses 2 peace. Both pay an
  extra silver a year and gain 5 attack against one another.
* The three companies can march on three different districts of the same
  court. Each formation may fight once a winter. The cost of leaving home
  is real. Available guards, the roads, the watch and treaty or league aid
  determine who is there to meet the next column.
* A muster draws on remaining households once per company each year. A
  marching company needs a route and at least 25 supply. An isolated camp
  can still muster. Pressing below ten reserves costs peace. The Copper Nails
  serve among the court regulars, share casualties, go home after five winters
  and may mutiny in hunger or arrears. Their nine-year signing restriction
  survives casualties.
* A road order uses the same runners as a camp order. A column can switch
  between looting and occupation, send scouts at a fatigue cost or run a
  grain convoy. A single convoy costs 12 rice, restores 22 supply and removes
  8 fatigue. It reveals a hidden column and needs a road. Adequately fed,
  rested columns refuse a convoy. The free signal remains separate.
* The watch counters concealment. A spy at the departure gate can also
  detect a hidden column. Nobody loses the last spring warning. Silver,
  rice and reserves spent by a computer court in the last spring come from
  its ordinary annual policy, run once before the player's last signal.
  Other fronts, allies and supply can still move the line.

## Lattice and adverse controls

The review used the local Canary CLI and the project's Lattice modules.
The twelve indices correspond to the following actual entry points.

| Node | Entry points |
|---|---|
| 0 | musterGate, hireBand, contractLoss, payBand |
| 1 | warLaw, beginWar, chooseRaid, marchOrder |
| 2 | concealed, commandIntel, intel |
| 3 | mobilize, committed, policyYear |
| 4 | beforeSignal, guardFor, resolve, fieldRecord |
| 5 | pillage |
| 6 | occupy, annex |
| 7 | occupiedBy, worksOpen, warWinter |
| 8 | demise, withdrawWars, outlawed |
| 9 | counterTerms, victorTerms, treatyObstacle, trucePage |
| 10 | signTerms, enactTerms |
| 11 | fieldNotes, passage, bind, unbind |

Revisions here are local review counters. Role 1 marks a rule or readback.
Role 2 marks the two treaty gates. The original CSR offsets were
`0 1 3 4 5 7 9 11 13 14 15 17 17` with edges
`1 2 3 3 4 5 6 9 11 7 8 9 11 11 10 6 11`. Feed each
`old,new,role` triple flattened in index order to `lattice_pins` with
12 and a zeroed 12-cell output. Feed offsets, 12, edges, the edge count,
an array with zero at the seed and one elsewhere, and 12 zeroes to
`canary_reach`. The modules are `tool/lattice.canary` and `tool/graph.canary`.

| Review | Pin output | Reach check |
|---|---|---|
| Opening routes, draft and signature still pending | 1 1 1 1 1 1 1 1 1 0 0 1 | From 0 all 12 planned nodes reachable |
| Add both treaty gates, deliberately omit 9 to 10 | 0 0 0 0 0 0 0 0 0 2 2 0 | 11 reached. Node 10 distance 4294967295 |
| Tower and precommit review, add 7 to 4 | 0 0 1 1 1 0 0 1 0 2 0 1 | From 7 reached 7, 4, 9, 11, 5, 6, 10, 8 |
| Road orders, add 2 to 4 | 1 1 1 1 1 1 0 0 0 0 0 1 | From 0 reached 0, 1, 2, 3, 4, 5, 6, 9, 11, 7, 8, 10 |
| Union and exile, add 7 to 1 and 8 to 6 | 1 1 1 0 1 0 1 1 1 2 0 1 | From 8 reached 11. Missing 0 |
| Restore reserves, add 8 to 0 | 1 0 0 0 0 0 0 0 1 0 0 0 | From 8 reached 8, 0, 6, 11, 1, 7, 2, 3, 4, 9, 5, 10 |
| Quiet-front trade terms | 0 0 0 0 0 0 0 0 0 2 2 1 | From 9 reached 9, 10, 6, 11, 7, 8, 1, 4, 0, 2, 3, 5 |

These are manually maintained dependencies. The exercise identified the
need to replay an occupation through combat and the need to test draft
acceptance separately. Reachability cannot establish that a rule works.
The CLI inferred unsigned integers for the reach arrays. That agrees with
the unreachable sentinel.

The last review followed a government back to its seat. Starting with the
return of a district overlooked the return of the army. The restored court
has to enlist again. The exile control now checks that it has no reserves in
the field while abroad and receives a new levy on returning. It also tries
to land after a third party occupies the destination. That landing must
abort without destroying the third party's claim. The union case attempts a
vote while the subject is occupied, then while it holds an enemy district.
Both must fail without a single changed byte. A separate war fought by the
imperial seat must still allow a peaceful subject to vote.

## Winter timing

For a player's attacking formation, save the defence at departure, then
again in the last spring with the responding court's orders committed. Compare
to the defence on the frozen contact sheet with that court's die subtracted.
This tests changing conditions, not whether the player rolled well.

| Build and scripts | Contacts | Defence rose at least 17 since launch | Rose at least 17 after final signal | Mean absolute final defence change | Missing commitments |
|---|---:|---:|---:|---:|---:|
| B5 before repair, 30 campaigns | 281 | 173 | 21 | 5.99 | 0 |
| B5 same seeds with winter repair | 315 | 173 | 0 | 2.53 | 0 |
| B6 league support and local resistance, 30 | 332 | 186 | 2 | 3.14 | 0 |
| B7 private tower guard, 30 | 316 | 173 | 0 | 2.77 | 0 |
| B8 road orders and variable escalation, 60 | 628 | 360 | 1 | 3.01 | 0 |
| B9 coalition and council changes, 60 | 589 | 339 | 0 | 2.85 | 0 |
| B11 foundries and new letters, 60 | 540 | 288 | 1 | 2.51 | 0 |
| B12 lower recruitment during war, 60 | 570 | 322 | 0 | 3.07 | 0 |
| B15 field invitation and combined rules, 60 | 565 | 323 | 3 | 3.30 | 0 |
| B16 envoy first and union checks, 30 | 296 | 163 | 0 | 2.32 | 0 |
| B19 combined rules and quiet-front trade, 15 | 143 | 84 | 1 | 2.85 | 0 |

The first 16 large B5 surprises inspected were occupied districts with
towers and a recovery date exactly one year ahead. During the winter the
calendar advanced before battle. The tower reopened just for the attack
and the occupation put it back to sleep afterwards. At the same boundary
a three-winter watch could expire before the third battle. The paired run
kept the original 30 seeds. Requiring no outstanding claim, testing recovery
against the closing winter, and expiring the watch after combat changed
later outcomes and therefore the number of contacts.

B6 exposed two other cases. At Rainstairs a private tower was built after
the final orders. At Keel Bowl third-party aid changed the field. Private
tower work now keeps its sponsor's funds and site during that last spring
and resumes if the siege ends. Timely voluntary aid from a third party is
still possible. The War Council warns about it. A current rate is the
fraction of 961 roll pairs under current conditions. A range is a scouting
estimate. Neither is a guarantee of the winter result.

The defence at departure is often stale by the last winter. Of 288 large
increases in B11, a watch went up in 266, the same company grew in 142,
the guard changed in 46, and five bare gates acquired a guard. These
overlap. The median rise from launch was 18. The median absolute change
from the last signal was zero and its 90th percentile was ten. On the
one large late change at Split Flute, 783, aid rose 18. B15 still had
three late changes. Blue Posts in 822 switched from watch to regulars.
Adze Haven and Chain Mouth in 784 saw increases from aid. The B19 case,
Bough Ferry in 863, also gained 21 from aid. No reopening tower was
involved. A late contribution or a second battle on the same
front can still be decisive.

## Observer cohorts

These observer runs begin at seed 684. The observer issues no orders.
Parallel counts are living court-years with at least two columns in transit.
Attacking wins include victorious raids where those are available.

| Build | Campaigns | Battles | Attacking wins | Parallel | Triples | Yun landed at close |
|---|---:|---:|---:|---:|---:|---:|
| B0 original | 32 | 5001 | 2359 | 74 | 0 | 14 |
| B2 first bargaining | 32 | 7032 | 2707 | 334 | — | — |
| B4 revised hire eligibility | 32 | 6521 | 2693 | 297 | 4 | 28 |
| B7 | 32 | 8020 | 2754 | 404 | 3 | 28 |
| B8 | 64 | 15306 | 5231 | 694 | 4 | 60 |
| B9 | 64 | 14608 | 5508 | 555 | 2 | 55 |
| B11 | 64 | 14520 | 5371 | 502 | 0 | 58 |
| B14 | 64 | 14263 | 5358 | 507 | 1 | 56 |
| B16 | 20 | 4621 | 1735 | 207 | 0 | 19 |
| B19 | 32 | 7718 | 2815 | 324 | 1 | 25 |

One early campaign with no bargaining spent 2030 of 2432 living
court-years at war. B2 recorded 30790 of 74260. It recorded no hired
company winters. In B4 the paid-company conditions admitted 2140 hired
winters. B7 showed ordinary wars implicitly limited to two occupations
before escalation. B8 allowed 4 in an ordinary war and 5 in total war,
with a peak realm of 20 districts. These are simultaneous outstanding
claims, excluding settlements and full conquests. The 24-district cession
is a deliberately staged legal topology, not an organically observed win.

The B11 observers recorded 5200 winters of total war between pairs of
courts. In 1443 there were at least two unresolved occupations, and in
283 at least three. B14 with reduced wartime recruiting saw 5485, 1611
and 358 respectively. The broadest realm grew from 18 to 20 districts.
In the matched scripted cohorts B11 and B12 the number of late wartime
court-years below ten reserves rose from 185 of 18379 to 556 of 17891.
Empty rice stores rose from 66 to 68, empty silver from 139 to 150.
Average standing strength actually rose from 126 to 129. The survivors
in the two sets differ. This points to more pressure on manpower without
a general collapse of supplies. Individual campaigns can still starve.

B19 recorded parallel marches in all 32 observer campaigns. Across
7718 attacks, court regulars initiated 6486, chartered companies 898 and
local watches 334. Five first-age attacks came from local watches. The
observers recorded 725 successful raids, 57 concealed approaches and
6956 winters of occupation. The broadest realm was Yun with 17 districts
in 822 at seed 689. There were 2810 winters of total war between pairs,
807 with at least two outstanding occupations and 163 with three or
more. In a separate 15-campaign randomized check, the game accepted
2082 field orders and rejected 5358. It accepted 680 national orders
and rejected 6760. These trials deliberately ask for impossible actions.
The rejection rates do not measure the difficulty of ordinary play.

The independent B19 company trial ran 15 policy campaigns, 150 save
reloads, the roster checks through 250 troops and a further 3000 annual
closes. Changing only Dais's last signal at Nacre Steps in 685 flipped
the result. With 56 troops, two silver and 68 peace, Hold failed with
19 losses against seven. Breach won with 18 against 15. The alternative
letter response and one fewer muster also won under Breach, leaving 25
silver at 62 peace. This comparison concerns the same opening and the
same rolls. It cannot establish a universal best signal.

| B19 observer ages, first 15 campaigns | Battles | Attacker wins | Hold | Flank | Breach |
|---|---:|---:|---:|---:|---:|
| Sluices | 457 | 167 | 112 | 139 | 206 |
| Soundings | 1011 | 359 | 272 | 215 | 524 |
| Kilns | 1044 | 356 | 373 | 177 | 494 |
| High Seals | 1028 | 394 | 312 | 207 | 509 |

The late ages sustained combat. Breach was the most common attacking
signal across all four. A defender with scouts can still punish it.
The study counts signal selection and outcomes on different
fronts, without holding geography, training or target strength fixed.

In B12, accepting today's lines before seeking a counteroffer produced
275 player signatures with 111 payments made and no payment received.
The same 60 seeds asking the envoy first produced 341 signatures with
138 payments made and 36 received. B15 issued 7358 treaties across
the world, with 377 returns of land, 4014 money transfers and 2122
merchant passes. There were 826 total wars, 1291 mercenary contracts
and 39 mutinies. The scripted players changed their objective 292 times,
sent scouts 128 times and ran 72 grain convoys. In B16 the envoy-first
players signed 197 times, received silver 21 times and paid 79 times.

The Heliograph checks paint the page, hover, repaint and dispatch
the action at the centre of the resulting hit area. They include the
P key, reading an invitation among multiple wars, closing without
signing, changing fronts, two presses to escalate, and the same district
on the chart and list. B16 tested 15 starting courts and 57 district
names. The widest pair of terms labels used 315 of 422 pixels. The
heading used 409 of 650. A marching roster entry used 259 of 297.
These are checks of the native renderer, not the desktop compositor.

## The silent front

An enemy whose treasury is full cannot accept an indemnity. A defender
may have too little left to offer one. In one campaign Kha spent 38
winters unable to get a signature from Suy, including several when Suy
held 250 silver. The two courts were no longer marching against one
another. Neither an empty road nor a full treasury should make peace
impossible.

In B17 an eight-year trading pass gained two points of acceptance per
quiet winter after the fifth, or after the ninth in total war, if the
proposal kept the current lines without payment. Giving silver was then
worse than giving nothing. B18 corrected this. The petitioner can make
concessions. The bonus cannot secure a coin or a district from the
other side. Neither court can have an army headed for the other. A
successful pass still needs a signature. The adverse case requires that
the first offer fail, a long lull change the reply, and an incoming
column close the opportunity again.

The following runs used the B16 snapshot with only that rule changed,
starting at seed 684. Each player answers the first option in all letters.
Active players also use the ordinary council and sign the envoy's terms
once wear passes 15. The script looks at the draft before the year's
orders and ignores fronts with any column in transit or no prior
contact. A refusal means the envoy's proposed draft cannot be signed.
A human may find a different draft. Counts are court-pair winters.

| Rules and campaigns | Refusals | After 12 quiet winters | After 24 | Longest run | Signed | Player landed at close |
|---|---:|---:|---:|---:|---:|---:|
| B16 active 45 | 1661 | 65 | 14 | 38 | 497 | 20 |
| B17 active 45 | 1735 | 24 | 0 | 18 | 522 | 22 |
| B18 active 45 | 1555 | 22 | 0 | 17 | 505 | 21 |
| B16 idle 30 | 339 | 58 | 20 | 38 | 0 | 5 |
| B18 idle 30 | 278 | 6 | 0 | 16 | 0 | 5 |

The shorter B19 check with the combined game ran the first 15 active
players. Two of 410 refused offers involved at least 12 quiet winters,
none 24. The longest continuous refusal lasted 14 winters. The active
players signed 164 times and seven ended the game with land. This script
measures one negotiation policy. Battle and diplomatic choices still
change the prospects of a particular court.

## Why Clink found exhausted classrooms

The first Clink study saw 13 of 16 openings at 100 war wear. A school
can qualify because its court is at war. This sample is therefore rich
in wartime hearings. More important, census policy 5 uses mixed court
orders but never signs a peace treaty. It defends the roads, recruits,
chooses new attacks and leaves envoys at the door for as long as the
court survives. This gives a useful negative control.

Replaying the original study with its own rules reproduced the same 16
openings. At every one the envoy could obtain an accepted draft on at
least one front with no outgoing silver. The court could still give up
land or leave the enemy holding its conquests. At the wear cap in the
final age, an acceptable draft with no outgoing silver existed in 1807
of 1843 player winters.

Then we changed one thing in that original test. After answering a
letter, the player would sign each acceptable envoy draft on a front
where neither side was marching. All other decision rules stayed the
same. The study covered seeds 1 through 4 and all 15 player seats.
The two arms produced the same number of openings, sometimes for
different courts. Fight counts include raids.

| Original Clink study | At cap / openings | Final-age cap / living player winters | Incoming fights in final age | Landed at close |
|---|---:|---:|---:|---:|
| Mixed policy | 13 / 16 | 1843 / 2385 | 239 | 46 |
| Mixed policy with peace | 0 / 16 | 8 / 2783 | 340 | 52 |

For B20 we reran all 15 seats at seeds 1 through 4, using the same
196757-byte book in each arm. These rules include the revised school
eligibility, so the Clink counts differ slightly from the earlier study.
Start each campaign with opening mail. Before the annual orders, record
the state and answer as in census mixed policy. Try the listed peace
policy between the answer and the two ordinary orders. A front is
eligible only after contact with neither army on the way. Check the
actual draft, veto and acceptance. All signatures go through signTerms.
The four policies below differ only in this negotiation step.

| B20 policy | Clink at cap / openings | Final age living winters | At war | At wear 100 | Inbound fights | Outbound fights | Treaties signed in final age | Landed in 883 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| No signatures | 10 / 13 | 2295 | 2111 | 1796 | 238 | 94 | 0 | 43 |
| Sign all available envoy drafts | 0 / 15 | 2820 | 1243 | 9 | 328 | 239 | 333 | 53 |
| Sign only prompted drafts without a silver payment | 1 / 14 | 2556 | 1473 | 137 | 341 | 186 | 257 | 49 |
| Seek terms when wear reaches 40 | 0 / 22 | 2496 | 1579 | 42 | 317 | 200 | 224 | 49 |

Late incoming fights, including raids, increased with active negotiation.
In the second arm, courts still saw a visible threat in 324 late winters.
AI courts signed 1932 treaties with one another in that age, and spent
16843 of 33796 living winters in at least one war. None of those AI
winters reached the wear cap. Under the no-signature control, AI courts
signed 1832 treaties with one another and reached the cap in 783 of
34701 winters. A rival can be exhausted by the player's refusal, too.

There was a real long tail. In the second arm Pel at seed 3 went 64
consecutive winters at war without a clear front on which the envoy
could immediately sign. Pel lost assaults on Tao in 785, 793, 799,
815 and 818. Tao attacked in 789 and raided in 840. Pel finally took
ground in 841, then opened a second front against Sen. In 858 the
court signed with Sen, and in 860 with Tao. In a paired run we left
the orders through 793 untouched and withheld further voluntary
assaults. Pel signed with Tao in 802 at wear 11. Tao attacked again in
840. Peace followed in 841. This is one counterfactual, not evidence
that every war can be escaped or that a passive strategy will win.

One more test used the second arm and withheld voluntary attacks
whenever wear reached 40. Across all 60 campaigns there were no
player winters at 100. The longest run without a clear front and an
acceptable draft dropped from 64 to 25. The final age still saw
346 incoming fights and 244 outgoing, with 53 players landed at
the close. The number of fights can rise when an army survives long
enough to use another opportunity.

The first four seeds flattered this tactic. A holdout run on seeds 5
and 6, all 15 seats and the refreshed 196761-byte book, still had 16
capped player winters with or without that pause at 40. Both arms saw
seven Clink openings, none at the cap. Two seed-5 campaigns account
for the 16 winters in the active peace arm. Hei lost five battles to
Ami and was down to its last gate when a third court joined the war.
By 840 Hei was abroad. Dais reached 100 in 838 and stayed there
through 843. By 844 it had peace, two districts and 86 wear.

There is a different edge case worth studying. On the same 30 starts,
remove all voluntary invasion orders, retain the mixed court's pacts
and defence, and take available peace. All 30 players stayed on the
map. Only four attacks hit them in the last age across 1500 player
winters, while the other courts fought 1796 battles among themselves.
The experiment changes the army kept at home, the purse, alliance
choices and who regards the player as an enemy. It cannot separate
those effects or establish whether peaceful players win on legacy.
Raising everyone's war pressure would risk punishing the beleaguered
Hei without giving a well-defended court a reason to take risks.

Keep the distinction between war and continuous siege. An envoy cannot
guarantee good terms, especially after repeated defeats. The strongest
intervention here was simply to read the offers and decide whether the
cost of a settlement was smaller than another winter of war.

## Dais, the chair on the road

One complete campaign, played through the B10 Heliograph interface
with strategic orders chosen by hand. A small driver issued ordinary relief,
rest, training, watch, food and recruitment orders between decisions and stopped at threats,
letters, battles and exile. It replayed the input sequence on each
inspection. This was a test of player decisions, including the painted
peace controls. It gives no estimate of desktop frame pacing or session
duration. It predates the slower wartime replacement rate, the final
exile government and the quiet-front change.

In 692 the Veils ran the grain convoy to Nacre Steps while the Small
Heirs faced Pel at Sour Lake. We won Nacre 79 to 66. Pel took ten
silver and twenty-three rice. The cook had nothing left to count. We
signed with Miro for Nacre, twenty silver and the trading pass. Kha
took both Nacre and Guest Rim in the next generation.

Pel took White Bowl in 728. We held Pan End in 733 and again in 738.
When we sat down in 760 the page showed six battles and 199 lost.
Forty silver bought the return of White Bowl. In 768 Iro secured
Guest Rim by treaty while our column was on the road. It took six
more years to win the gate from our former ally. In 799 the Copper
Nails helped us get Sour Lake back. We had all four home districts
again. The salt heir's little heron, first seen in 685, was still
causing trouble. In 821 I paid for the nesting ground.

Nacre changed hands again and again. At the height of our luck the
court held seven districts. In 854 the court army won Cane Ladder,
Pel raided White Bowl, and Yun took Peach Ford from our watch. The
same winter cost us the road home. Even 107 regulars at Cane Ladder
could do nothing when Orun and Pel came down on the home districts.
In 868 three battles left us with just two gates. In 873 we saw Yun's
Clean Palm Guard approaching our last one. Orun got there first.

Lin took in the court. We sold the silver plate, printed the names of
the missing and paid for a travelling chair. The people used it to
make the officers stand and listen. In the winter of 882 we came home
to White Bowl. The petitioners had kept their keys. Someone was already
living behind the first door. Buying out the old claims took all eleven
silver we had left.

After two hundred harvests, Dais had won 22 battles, kept two promises
and retained one district. Our 494 legacy fell far short of Yun's 1292.
For most of the last decade the question was whether there would be
anyone left in White Bowl to answer a knock at the door.

## Reproduction

Use the project's woven Humboldt build with the book and pack from the
same revision. The opening ledger and the campaign rules both changed
during the pass. The snapshots above are measurements of their respective
revisions, not golden files for the final build.

| Entry | Input after program | What to inspect |
|---|---|---|
| fronttests | `work/book =684 =64 =1` | Combat dice by formation, casualties, parallel marches, occupation, replay and save validity |
| fronttests | `work/book =684 =15 =2` | Random accepted and denied field and national actions |
| playpeace | `work/book =684 =60` | Staged scenarios, false drafts, invalid saves, last-spring comparisons and scripted players |
| playpeace | `work/book =684 =30 =1` | Ask the envoy before accepting the current lines |
| playquiet | `work/book =684 =45 =1` or `work/book =684 =30 =0` | Active or idle refusal streaks on quiet fronts |
| playcompanies | `work/book =684 =15` | Matched openings and changes of signal |
| playtreaty | packed game data, Heliograph with functions | Actual hit regions, escape, map and list, convoy, scouts, switching aims, confirmation and settlement |
| proof/Peace.lean | Lean 4.19.0 | Byte-region separation, conservation, simultaneous exchange, tower timing and monotonic trade acceptance |

The scripted players use council routines and sample legal interventions.
They do not estimate human win rates. The Lean lemmas are arithmetic
models of selected invariants. They do not verify the entire executable.

## Reference notes

The distinction between occupation and settlement builds on the
[Europa Universalis IV manual, section 6.8](https://forumcontent.paradoxplaza.com/public/79250/EuropaUniversalisIV_Manual.pdf#page=73).
Keeping the chart near the terms and making an approach visible at a cost
draw on [Rome II diplomacy](https://r2enc.totalwar.com/en/manual/single-player/0038_enc_page_campaign_play_faction_diplomacy/index.html)
and its [army stances](https://r2enc.totalwar.com/en/manual/single-player/0018_enc_page_campaign_play_military_stances/).
Losses and occupation have political costs in
[Victoria 3's account of war support](https://store.steampowered.com/news/app/4314630/view/680766201707627231).

The pairing of dismantled works and trading passes has a historical
precedent in articles III and V of the
[Treaty of Nerchinsk](https://worldjpn.net/documents/texts/pw/16890827.T1E.html).
Distinct obligations of military households and hired troops were
informed by [military institutions under the Ming](https://www.cambridge.org/core/journals/journal-of-chinese-history/article/why-military-institutions-matter-for-ming-history/B3C345236C8588E708C661758D2DED51)
and [a study of household mobilization](https://www.cambridge.org/core/books/abs/state-formations/military-mobilization-and-the-experience-of-living-with-the-ming-state/BC46E3B09C692E0AB49A44AE3574C383).
The fictional courts, costs and choices are local designs.
