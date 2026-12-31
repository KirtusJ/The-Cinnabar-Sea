# The four points at Red Stair

Orun won 44 battles. We had twelve districts, eight charts, three promises kept and four mandates fulfilled. In the winter of 863 we still held twenty districts. Two decades later the saddle makers put a strip of unburnt hide between the brands on every mare. The road home, they called it.

Yun had eleven districts, three subjects and a court that published its examination results before anyone could unseal the names. Three appointments in four had gone by examination. We lost the histories to Yun, **1,134 to 1,138**.

[![Winter of 883, Orun](../docs/plates/Orun.png)](../docs/plates/Orun.png)

This was the timed Orun campaign, seed 6, with decisions by a script. Its ending was reopened on the candidate. For a campaign in which a reviewer chose the consequential orders personally, read [Dais and the chair on the road](WarPaths.md#dais-the-chair-on-the-road). Dais lost the last gate to Orun, lived under Lin's roof and came back in 882.

## Claims worth trying to break

The starting briefs were the Dais, Miro, Yun and Iro reports, the handling notes and the initial [research and design record](../design/Courts.md). Earlier reports are evidence about their builds. They suggested experiments, especially a court that never declares war, a household stranded abroad and an army crossing on the last winter of a treaty.

### Can a player leave the realm alone?

We ran [forty observer worlds](Smoke/study0.txt) and three 30-game policies on the same first seeds. Each policy rotates through the fifteen houses twice. In every campaign we reopened the register at closes 50, 100, 150 and 200, checked a byte-identical save and rejected a 201st turn. Repeating the 130 games after adding the district browser gave identical study output. These are matched simulations, not 260 independent trials.

| Player policy | Landed in 883 | First in 883 | Mean districts including exile | Total rulings in the four ages |
|---|---:|---:|---:|---|
| [Answer letters only](Smoke/study1.txt) | 4 / 30 | 0 | 0.47 | 539, 341, 199, 146 |
| [Manage the border](Smoke/study5.txt) | 25 / 30 | 4 | 5.07 | 569, 496, 412, 389 |
| [Also seek partners and openings](Smoke/study6.txt) | 25 / 30 | 3 | 5.67 | 563, 506, 438, 387 |

The desk still makes decisions when the player withholds orders. The letters-only household spends much of its time without a home. The more active desk took more land in aggregate but won fewer campaigns. Both active desks saw field correspondence in the last age. Most of the extra material arrived in response to changed conditions. [The separate removal study](StoryPaths.md) measured how often the optional school dispute crowded out other letters.

### Does the court still matter?

Of 40 observer histories Yun finished on the throne in 29. Two Yun courts led the histories. Sixteen ended with Yun's restoration recorded. Thirteen houses won at least once, with Suy leading nine of the forty. Hei and Vel had no first places in this small run despite their power in the succession.

There is a strong human opening in the capital. We tested three approaches that never deliberately launched an invasion. The [passive desk](Smoke/policy0.txt) won zero of thirty. [Courting subjects and guarding authority](Smoke/policy1.txt) won seven. [Adding government, schools and coalition choices](Smoke/policy2.txt) won eighteen. Those courts could still be attacked. Several changes enter together, so this cannot isolate the value of any one school. The third policy deserves further challenge before calling the factions balanced.

[Liang of Hei](../design/Contenders.md) is the organizer who can govern through an emperor. Lin needs clients and refugees. Vel needs navigable agreements. Kha is the dangerous specialist in a drilled field army. The four can gain from turmoil in different ways. The [old territorial claims](../design/Past.md), local faith and custom attach that struggle to particular places.

### Is there a gunpowder ending?

Every observer world fielded the complete gunpowder repertoire by the final close. Only nine had it by the end of Kilns. Of 482 landed courts in 883, 431 knew all three arts, 38 knew pots and one further art, 10 had pots alone and three lacked pots. A school can learn field guns before matchlocks. The three remaining courts are an intentional limit of this approach. There is no date that gives every country artillery. High decree reached 104 of those 482 courts. It is possible to resist centralization.

### Is a richer court more capable?

Of those 482 courts, 106 held at least 245 silver at the end and eleven were that near the fame ceiling. The [market review](Markets.md) found that a defensive Retain policy still saturates often. Its last-period silver ceiling rate was 55.24%. Match with the marshal was 11.22% and Underwrite 7.47%. [The second audit](MarketCases/services/README.md) tested 12,830 actual payments after fixing a benefit that could disappear against a cap.

Charters remain vulnerable. Losing the origin still blocked 29.44% of attempted late deliveries in the market study. A treaty can enable the journey. Escorts alone cannot. The [war study](WarPaths.md) also documents a quiet late border against a very strong defense. Punishing a leader by spawning attacks into a wall would disguise that problem.

## Time at the desk

One [native Linux measurement of the four rates](Smoke/Rates.txt) gave 25.090, 13.036, 10.061 and 7.041 seconds per winter including the close. The player can always pause. The four choices are clock speeds. The five numbered keys choose pages.

The [two](Smoke/tempo5.txt) [desks](Smoke/tempo6.txt) above supplied 60 campaigns. They averaged **92 minutes 19 seconds** at speed two and **45 minutes 32 seconds** at speed four. The full ranges were 64–109 minutes and 33–52 minutes. For reading, the [timing program](../source/passageclock.txt) assumes 180 or 360 words per minute plus five or two seconds per letter. It budgets 20 or eight seconds for threats and last orders, 12 or five for a battle year, six or three for a pact deadline, and 18 or eight for each decennial review before the end. Map orders can fit into running time. These are estimates for scripted play, not measured human sessions.

A second experiment actually waited. Orun ran at speed four with the earlier reading budget on a Linux desktop build using SDL's dummy driver. A parallel build exhausted the guest's memory and killed the first process. We resumed the autosave at close 120. Counting only time to that checkpoint (about 1,563 seconds) and the [remaining 80 winters](Orun-Time.log) (1,365.659 seconds) gives roughly **48 minutes 49 seconds**. We discarded the overlap and downtime. The 24 decisions and 32 battle years in that log are for the second stretch alone. This earlier build predates the last treaty, exile and presentation work.

## Rechecking the Iro report

* The previous forecast included 11 points from a departing Miro. [The fixture](../source/playpacts.txt) reconstructs the Nine Bins situation in 812. The original private save was not attached. It verifies all 50 land and sea combinations of two treaty terms from zero to four, with nine signal pairs, the imperial volunteers and the leagues. Known expiries must agree across the council, signals and winter return. A new pact or troop movement after your last order can still alter strength.
* [Embassies and alarms](../source/playiro.txt) check advance notice, the final spring pause, simultaneous departures and where a click leads. Union limits are tested at 11 and 12 on the imperial side and 6 and 7 on the subject side. Independent Yun wears violet on the Allegiance map and keeps the old house color in Houses.
* The four most recent contacts use four 58-byte slots immediately after the captain records. Each holds the actual 57 owners and its winter. Older reports fall back to the atlas from the start of the winter with both participants corrected. That fallback cannot reconstruct a third party's change earlier in the same winter.
* [The district browser](../source/playatlas.txt) reads those 201 existing atlas rows directly. It uses **no additional save bytes** and no cache written to disk. The test traversed all 57 district centers, jumped to three earlier deeds and returned to a byte-identical 57,344-byte save. The new G format as a whole is 16 KiB larger than the previous F format. The extra space is for the broader campaign systems.

[![Nine changes of title at Tar Shoal, with the four most recent in view](../docs/plates/Deeds.png)](../docs/plates/Deeds.png)

## What the checks cover

See [build and reproduction](../BUILD.md), [the change board](Board.md), [Lean and Splendida](../proof/README.md), [controlled story paths](../design/Tides.md), [exile trials](Exile.md) and [succession studies](Contenders.md). Save continuity was also checked after every close in fifteen 200-year games. The screen tests exercise actual hit targets, Heliograph output and camera anchors. The native clock and rendering tests run on a virtual Linux machine. None of these measurements can establish perceived smoothness on a particular player's monitor.

## The native clock and the two Oruns

The [uninterrupted Linux run](Speed-Time.log) reached winter 883 after 1,457.536 seconds against 1,427 scheduled. It used speed four except at the opening of each fifty-year span, where it sampled speeds one through four in turn. The policy answered 61 dispatches immediately and saw 39 battle years. It wrote a complete 57,344-byte account. We reopened that account in the final game. [This Orun](../docs/plates/OtherOrun.png) won with eighteen districts, 44 victories and 1,241 legacy. This run predates the last Iro corrections. Different builds used the same seed. The result cannot be attributed to playing faster.

The optional **Four Points** companion includes [spring 804](../docs/plates/Orun804.png) and both endings. [All three slots](Smoke/Slots.txt) were loaded and painted, then written to a test slot and reopened on Linux. [Twenty-six continuations](Smoke/Orun.txt) of the same opening position reloaded after all 80 remaining winters, preserved the prior 121 snapshots and kept file size fixed. None of the first six scripts won. Reversing just one of the first twenty replies in policy six yielded eight Orun wins. One reached 25 districts. This is a sensitivity test on a single opening. It also establishes that the challenge can be won under the current rules. Run [playorun](../source/playorun.txt) against the book and the companion's first slot.

## Release measurements

The [camera](Smoke/Camera.txt), [wheel](Smoke/Wheel.txt) and [three packaged repeats](Smoke/Repeat.txt) ran at native 1920 × 1080 in a virtual Linux guest with Xvfb. All frames include presentation. The unthrottled trials omit 30 warm-up frames per series.

| Scene | Inside 16.67 ms | At least 100 ms | Worst frame |
|---|---:|---:|---:|
| Rapid wheel reversals | 864 / 960 | 0 | 56.774 ms |
| Standing army | 1,259 / 1,440 | 2 | 240.790 ms |
| Caravans | 720 / 960 | 2 | 135.202 ms |

The first pass had no six-frame stalls. Repetition changed the verdict. In the second army pass two presents exceeded 100 ms. In the third caravan pass the combined draw and display time exceeded 100 ms twice. Neither component alone crossed that threshold on that pass. This is not a locked 60 Hz result. These timings cannot distinguish host scheduling from all guest-side effects.

[Control transcript](Smoke/Controls.txt) • [Orun's last winter](../docs/plates/Orun.png) • [A treaty exercise](../docs/plates/Treaties.png) • [A school in exile](../docs/plates/Exile.png)

The current Heliograph tests found no label collisions in 80 rough camera bursts on seed eight. In the positive and negative three-step zoom tests the largest axis errors were three and two pixels across 342 samples in each direction. All twelve tested arrival labels were clickable and within bounds. The typography harness outgrew its program limit after the atlas work. Shortening the diagnostics kept every assertion and let it run again. Across fifteen first-choice and fifteen second-choice campaigns it verified 609 and 499 filed dispatches. The widest measured forecast was 498 pixels. The separate browser trial opened 59 records without changing the campaign.

There is little headroom left for code and inline strings. The application compiles to 259,641 bytes of Humboldt bytecode. The larger typography test compiles to 262,002 bytes. The next expansion should split the test entry points and move more prose into the catalog. These figures exclude art, fonts and scenario data.

The packaged Linux executable matched the tested build byte for byte. The application and game data also matched the studio outputs. After extraction the SDL self-test passed its input queue and three frame readbacks, the pending letter on disk, all 200 closes, the final save and its atlas. The archive SHA-256 is `882516f410c5a51e3a6483902d027892bc2548f4e422d7efad2c555dc24fa32c`.

## A second continent under the same orders

[Claude's resculpt](https://github.com/KirtusJ/The-Cinnabar-Sea/commit/cdd1f343686d4789afe8dd1751f958e32501452d) changes only two earth assets. A separate checkout and a temporary pack put them under the current interface without changing any court data. Here are the [shipped coast](../docs/plates/Coast.png), [trial coast](../docs/plates/ArtTrial.png) and [trial globe](../docs/plates/GlobeTrial.png). The latter two are comparison shots only.

The western spine explains the isolation of Miro. Hei and Suy make more sense on divided rivers. Keep the shallows, the compass and the snow. Remove duplicate mountain tokens, break the circular fields into contour terraces and let the current orders draw active routes. Static dashes look like live trade warrants.

The compiled earth grew from 2,374,674 to 11,663,082 bytes and from 88,612 to 502,266 triangles. The 57 ownership identifiers remain. The normal atlas hit only 55 district centers, missing Red Stair and Rime Hall. The anchor trial lost district 0. A temporary 12-pixel fallback near a projected center restored 57 atlas hits but still failed anchored zoom at district 18. Both passed 80 rough bursts on seed eight and wheel parity. The release keeps the original earth. A separate picking surface drawn only from district geometry is worth testing before adopting these models. Startup and orbit costs on the alternate globe remain unmeasured.
