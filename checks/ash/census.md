# A census of 240 campaigns

The accompanying tables record the desktop preview with the cabinet, regional weather and the travelling seat. These policies leave the optional Five Roads and the bell alone. The woven simulation had SHA-256 `7f4d52fd56520a34b41a10e78e095756fb33380ee726f2688aee75a84b881bde`. Running the same policies on a later build can give different outcomes.

These are deterministic play-throughs using the normal simulation, order gates, ledger reader and winter close. Each follows a court from 684 through the verdict in 883. The Last Witness hands over control after one authored winter, so that winter is included in its 200. All fifteen courts appear in every group.

## Repeating the census

Run from this timeline’s directory with Python 3.9 or later and the Humboldt executable used to build the game. On Windows a typical command is

```powershell
python -B checks/ash/run.py --hb "$env:USERPROFILE\Humboldt\humboldt.exe" --workers 2 ..\census
```

On Linux, substitute the path to the Linux Humboldt executable. The default is one worker. Add `--controls-only` for the shorter checks. `--book PATH` reuses a freshly built catalog. `--legacy PATH` substitutes a previously generated copy of the exact prior-build ledger for the [historical fixture](historical.zip) bundled with the source. The runner checks that file's SHA-256 before using it. All compilation and ledger generation take place in a disposable directory.

The runner writes `campaigns.csv` and `summary.csv` to the directory supplied on the command line. Use a fresh directory to keep this census intact. An incomplete group, unexpected result, invalid ledger, denied legal order or divergent replay fails the run.

## Reading the rows

The court number is the seed modulo 15. Opening 0 uses the ordinary game, seeds 1500–1649. Openings 1, 2 and 3 are Empty Granary, Last Witness and Borrowed Robes respectively. Each uses seeds 1500–1514. The three additional Last Witness groups reuse those same 15 seed and court pairs.

All groups alternate answers to court mail, signal the whale when active and use the same home orders and mountain policy from `playdragonskit`. The different policies only specify what else the player tries.

| Policy | Orders |
| --- | --- |
| 0 | Leave the Ash register alone. |
| 1 | Prefer witness answers that weaken Nacre. Strike, sabotage or build resolve as resources allow. |
| 3 | Prefer answers that increase Nacre's power. Kneel when free and take the collector's boat when bound. |
| 5 | Mix legal register choices with attempts at post, trade, street jobs, adoptions, deeds and rites. |

`old`, `paper`, `vacancy`, `nacre`, `ashes` and `successor` count closes in each phase, together exactly 200. Their zero-based order defines `final_phase`. The campaign row records the first vacancy as completed winters plus one. Zero means none. Arrival and defeat record completed winters directly, with zero reserved for never. For an event at the close of a winter, add 683 for its calendar year. Orders in the following planning window share the same completed-winter counter.

`moves` counts changes in seat district between closes. `transfers` is the register's count of changes in effective custody. `new_dynasties` counts entries into the successor phase with a changed founding house. `restorations` counts returns to Yun's calendar after a vacancy or another house's rule. Same-winter changes can disappear between observations. `founder_plus_one` is zero if no successor house is recorded. `winner` is the court leading the final ledger.

`peak_tributaries` counts living tributaries at the highest observed close. `player_tribute_winters` counts closes bound, including any temporary reprieve from collections. `teeth_winters` counts closes under Nacre after the City of Teeth appeared. `writs`, `stories` and `other_actions` count accepted Ash orders, witness replies and successful additional orders under policy 5. In the summary, `peak` is the maximum across runs and `sum_peaks` is the sum of each run's maximum. Event columns count campaigns affected at least once.

## What the checks cover

At each close the driver checks the ledger, petitions, wars, post, tribute, permanent damage and vacancy rules. It compares the atlas with all 57 district owners, all 15 household capitals and offices, authority, leader, imperial seat and divine scar. It reopens each initial save, then reopens after a change of phase, register cursor or tributary count and every twentieth winter. It compares bytes before and after the reload and continues play from the reloaded state.

The controls exercise both residence choices, both regencies, a travelling capital, a refusal of the crown and a tribute encounter. Five pairs compare uninterrupted and reloaded play after each of twelve winters. Ten damaged ledgers have their outer checksum recomputed before testing rejection. A separate Last Witness run checks the first street custom, both later changes, their cooldown and every fifth-winter observance. The Dais 790 ledger generated by the earlier game must open byte-identically and play through the end of 883.

These results describe the specified automated policies. The ordinary court does little offensive campaigning. No rate here is an estimate for human players, and the three authored openings are deliberately unrepresentative. The checks do not exercise desktop input or rendering.
