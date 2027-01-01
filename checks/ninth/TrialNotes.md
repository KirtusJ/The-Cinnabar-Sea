# The Ninth Mouth · campaign trials

The strongest move in these campaigns was to answer the whale's signal. On 90 fresh seeds, responding to the signal won **218 of 270 wakes**. Watching from shore lost all 270. The results were uneven across eras. Matching the signal won 74 first wakes, 84 second wakes and 60 third wakes. Even a perfect series of matching orders could end in defeat.

## Three campaigns to find in the ledger

* **Yun, seed 960, policy 4.** The same court saw all three winning settlements. Iron secured Red Stair in winter 705. Salt changed the duties of 14 courts in 767. Lanterns brought one exile home in 865, while Yun itself remained landless.
* **Iro, seed 973, policy 4.** Eight calls, eight matching responses. The combined fleet dealt exactly 201 damage to the second whale, winning by Lanterns in winter 765. Red Stair had already changed hands.
* **Hei, seed 964, policy 4.** In the second wake, nine matched orders yielded 94 power. The rest of the fleet supplied 101. The whale survived with six life. Sen lost the throne to Ami.

## Balance and pressure

The tuning set used seeds 684–713. Each of 15 courts had two starts per policy. Six policies played the full 200 winters from each seed. The figures below count wins from 30 attempts in each wake.

| Policy | Orders | First | Second | Third |
| --- | --- | ---: | ---: | ---: |
| 0 | Watch | 0 | 0 | 0 |
| 1 | Harpoon only | 18 | 8 | 4 |
| 2 | Evacuate only | 3 | 0 | 0 |
| 3 | Ransom only | 1 | 2 | 0 |
| 4 | Match the signal | 27 | 24 | 18 |
| 5 | Cycle Iron, Lanterns, Salt | 20 | 12 | 5 |

The first calibration had only two third-wake victories in 30 signal-matching runs. Fewer surviving houses meant fewer fleets responding late in the campaign. We tested alternative thresholds, life totals and help from displaced crews. The chosen preset has 200, 201 and 202 life. The Last Fleet adds zero, two and three power per bell. Flood strength starts at 17 plus the route stage (0–2), a roll (0–4) and the wake number (1–3).

We reserved seeds 960–1049 to check the chosen preset. Each court had six starts per policy. The first pass used an isolated tuning copy. The production simulation then replayed the same cases. In the fresh set, the signal policy saw **424 district transfers through breaches, 242 net changes of emperor during bell resolution and 62 households restored by Lanterns**. The watch policy saw 2,386 such district transfers, 807 changes of emperor and zero Lantern returns. Each count is a sum of events. The same port can fall more than once.

The whole comparison covers 360 campaigns, 72,000 winters, 1,080 wake settlements and 9,607 bell resolutions. Success in the tables means defeating the whale. It does not imply keeping the crown or finishing first in legacy. Small blocks of neighboring seeds gave quite different outcomes. These figures describe the tested strategies and seeds. They are not estimates of a human player's odds.

## What the harness does

The test driver is `source/playninth.txt`. It opens a fresh court at `seed % 15`, reads the opening mail, answers ordinary letters by year parity and attempts the chosen pledge at each available opportunity. A failed order can be retried the following winter. The ordinary priorities in all six policies are emergency relief, defence, rice and silver reserves, voyages and a modest garrison. Unused seals follow ordinary industry delegation. No candidate receives test resources. The recurring wakes use one continuous campaign, so policy choices in an early wake can shape later conditions.

Every normal winter passes the game's integrity check, verifies the imperial seat and compares the map and duties with the current atlas row. The harness checks the timing of the waves, tests the damage and protection equations from the receipts, verifies wake summaries and compares archived crown changes against the winter atlas. It saves and reloads each finished campaign.

Separate fixtures exercise unfunded orders, duplicate orders across a year boundary, active save and restore, a pending ordinary letter, an empty treasury in exile, homecoming and an observer with no player court. Nine out-of-range fields are tested individually with the save's check recomputed. The replay check runs one pair of campaigns for each court. A continuous playthrough and a copy reopened during active wakes and every 17 winters must have equal serialized bytes at all 3,000 closes. Synthetic setups are confined to the fixtures.

In the CSV files, `ending` is 1 for Iron, 2 for Lanterns, 3 for Salt and 4 for Broken. `other_power` includes the Last Fleet. `crown_transfers` compares the incumbent immediately before and after each bell, including settlement. `breach_crown_changes` measures the change before the settlement. `exiles_reinstated` counts the household returned by a Lantern settlement, which may belong to another court. `legacy_at_settlement` is measured after that winter.

## Reproduce

Run from the game root in PowerShell 7. Use the pinned Humboldt executable or adjust its path. Choose an unused output directory. The commands use the actual game sources and packed catalog. No Windows graphics or player saves are required.

~~~powershell
$hb = "$HOME/Humboldt/humboldt.exe"
$d = (New-Item -ItemType Directory -Path trial-ninth).FullName
$limits = @('--allow','functions','--steps','180000000000','--memory','900000000')
& $hb run source/library.txt catalog/basin.txt catalog/spine.txt catalog/tide.txt catalog/accounts.txt --read catalog --output "$d/book"
& $hb run source/weave.txt =playninth --read source --output "$d/trials.txt"
& $hb make "$d/trials.txt" --output "$d/trials.hb"
& $hb run "$d/trials.hb" "$d/book" =test @limits --output "$d/fixtures.txt"
& $hb run "$d/trials.hb" "$d/book" =cohort =684 =30 @limits --output "$d/cohort.csv"
& $hb run "$d/trials.hb" "$d/book" =holdout =960 =90 @limits --output "$d/holdout.csv"
~~~

Run `python -B Verify.py` beside this note to check the supplied tables. Use `python -B Verify.py path/to/trial-ninth` to check a rerun. The reader requires Python 3.9+ and uses the standard library. It independently checks record counts, pairing, calendar, damage arithmetic, outcomes and bounds. It does not simulate play or validate the desktop controls. `fixtures.txt` records the separate fixture results and `summary.txt` contains the grouped table.
