# What a foot of matting bought

**One matched campaign.** Lin held Twin Rafts while Tao travelled without land. On the last day of 881 two copies of the same court sent a sealed letter to Red Stair. One put a piece of matting from Peach Ford in the bag. In 882 both courts spent 26 silver and their only seal to launch a return to Twin Rafts. Only the court with the matting got home. It kept its district through winter 883.

### Replay from the beginning

Use Tao, seed 7460. The normal nPassage routine advances 192 winters. Commission the post in 876. At Peach Ford read Nao’s deed aloud at the well. Two winters later take the second answer again. Pay no further orders. Reply to court letters with their first option. The [winter record](landing.csv) follows the next decision.

1. In spring 881, either carry **A foot of matting** or leave it at the table. Send ordinary **Post** to **Red Stair** with **Low profile**. Close the winter.
2. In spring 882 select **Twin Rafts** in Tao’s former territory. Confirm that the return page actually names Twin Rafts before issuing the order. Close the winter.
3. Inspect the district and finish the last winter. The CSV labels spring by the game clock. The row following the last winter is index 884 in that clock, still winter 883 on screen.

| Before returning | Ordinary | Keepsake |
| --- | ---: | ---: |
| Silver | 33 | 33 |
| Support | 72 | 80 |
| Ground score in Twin Rafts | 78 | 86 |
| Holder before the expedition | Lin | Lin |
| Holder after the expedition | Lin | Tao |

The posted game files differ only at byte 52864 and their file checks. On arrival the gift also raised peace for the holder of Red Stair by four points. The paired game measures the **whole keepsake**. It does not isolate the support effect alone.

**Selection matters.** We deliberately looked for a changed landing. Starting with seed 7431 we ran 192 winters per seed, skipped landed Tao and courts already above 94 support, then tried four ancestral districts on each eligible start. Seed 7460 yielded the first reversal. [The scan](scan.csv) records tried districts. A 2 means the order could not be placed. These runs measure a possibility, not a success rate.

### A second comparison on landless Tao

The [earlier campaign](campaign.csv) starts in 715 on seed 7431 with the same two answers at Peach Ford. All branches still have zero districts at the close of 720.

| Parcel to Red Stair | Ordinary | With matting |
| --- | --- | --- |
| Sealed post | 45 silver, 84 support | 45 silver, 92 support |
| Secrets | 58 silver, 3 heat | 64 silver, 0 heat |
| Mothmilk | 58 silver, 4 heat | 64 silver, 1 heat |

### Checks and limits

- **Actual play.** Starting as Yun on seed 7431, the [branch driver](tabletest.txt) reached twelve stations through the post, including Red Stair at the start. Every branch used actual orders. Both responses were compared to a separately predicted ledger. [All 48 paths](choices.csv) cover the sixteen effects. Each coda sent a letter and a secret, once with the gift and once without, giving 96 paired comparisons. Reloads included choices, packing, travel and arrival. Additional checks covered six cargo types, switching gifts, answering from another town and the twenty-receipt window.
- **End of campaign.** [Six starts](end.csv) commissioned the post from 878 to 883. A household first answered by 881 can still receive a second answer before closure. Later meetings leave the story unfinished. No action may occur after closure.
- **Constructed conditions.** Separate shortage and high-heat fixtures tested refusal, waiting and a seizure followed by a successful delivery. These fixtures changed the purse, rice, stamps or heat directly. They were never used to create the paired games.
- **Damaged records.** The [32 mutations](damaged.csv) were made in memory, then reserialized with the ordinary file check. Offset 3 changing from 3 to 4 also moves the latest-answer date at offset 97. This makes a reply look a winter later than it was. An early Common Table build accepted a gift addressed to a different town than the receipt, and gifts packed before they existed. After correction all 32 states failed the household test, full register check and reload. Once an old receipt rolls out of the twenty-item window a full historic reconciliation is unavailable.

### Reproduce

Run PowerShell 7.2 or later from the game source root. Set **$checks** to this directory and use new output paths. The driver builds its own campaign book unless passed **-Book**. Default Humboldt path is **$HOME/Humboldt/humboldt.exe**. Pass **-Humboldt** to change it on either script.

~~~powershell
& "$checks/check.ps1" -Out ../table-proof
& "$checks/examples.ps1" -Out ../table-proof
python -B "$checks/verify.py" ../table-proof
& "$checks/check.ps1" -Out ../table-scan -Mode scan -Book ../table-proof/book
~~~

[verify.py](verify.py) needs only Python 3.9+ to recount the included CSVs. Supply a fresh trial directory with its examples to inspect the fourteen generated save files as well. These are simulation probes. Desktop display and input need separate tests.
