# The Common Table on Tailorbird OS

## Guest checks

The player image and the diagnostic booted separately under QEMU, with x86-64 UEFI, q35, TCG, two virtual cores, 2 GiB of RAM, no network and no shared folders. Each boot used a disposable writable copy. The diagnostic includes a synthetic Windows comparison ledger. The player image excludes it.

In the player build, Yun opened the item shelf at Red Stair with I. Left wrapped from the Supper Seal to the Coral Crown and Right returned to the seal. The session continued to Min's puppet show and sent the forbidden joke under seal to Reed Mile. The night map showed the active courier.

In a fresh session, U then 4 opened Tao in 881. Nao's household remembered the 876 and 878 decisions. I opened the Sill Key at Peach Ford and Left displayed Mittens for Two. The signed mat reached Red Stair by canal. The receipt recorded delivery and 4 opened the Twin Rafts landing offer with 80 support and 33 silver. The QEMU session ended before ordering the landing. The gallery shows actual guest frames. Only the Seventh Pot frame comes from the diagnostic.

The launcher prepared a private disk with the exact player image hash. Running its preparation step again left the disk timestamp intact. The diagnostic log also recorded two stops in the guest's network status reader. The guest stayed offline and Cinnabar completed all seven checks.

Guest diagnostic output follows.

~~~text
CINNABAR PASS window, dispatch, map, first winter and pending save
CINNABAR PASS matching 57344-byte ending and external save reload
CINNABAR PASS 200 winters, completed ledger, letters and atlas
CINNABAR PASS Iro, Suy and the ninth bell
CINNABAR PASS night post, Reed Mile and receipt reload
CINNABAR PASS items, neighbors' gift, use and reload
CINNABAR PASS Common Table, hidden job, Root Market and saved answer
~~~

## Build checks

| Image | UEFI bytes | Room left | HB03 bytes | Text lookups | Banks |
|---|---:|---:|---:|---:|---:|
| Player | 65,979,392 | 62,464 | 255,970 | 2,661 | 35 |
| Diagnostic | 66,038,784 | 3,072 | 258,134 | 2,701 | 36 |

The startup partition allows 66,041,856 payload bytes. Each disk image contains 101,732,352 bytes. All 165 staged source files matched the game tree with Tailorbird overrides. Every checked text lookup matched byte for byte. The builder rechecked 209 kernel functions and 308 hall functions.

SHA-256 digests

~~~text
038B74AD32304550FD110A7E874B3F70DFC55039AAE054C42989073BB038278E  Cinnabar-Tailorbird.iso
9A53F2E9FD3E4D553A4C6A8FDA9E943818484F977F2F64EF38294E887F6AC516  Cinnabar-Trial.iso
6DEAF0A4DC7D55E0EF80F4A642410E6927C89E4411EDE63C975DF8CD05B382B2  sea.pack
7FAA1DD321AD68B832F468A1CA81A4436B7E193C85F4A417A1B2D87A1D9FF58E  Cinnabar-check.sav
~~~

## Reproduce from the game source

Use the prerequisites in tailorbird/README.md and the synthetic 200-winter ledger produced by the Windows verifier. The commands below build fresh modules for the first image and reuse them for the second. The tested builds both used the previously checked pair of modules for this renderer and operating system. Run tests against disposable copies only. The diagnostic writes slot 9.

~~~powershell
./tailorbird/build.ps1 -Tailorbird ../Tailorbird-OS -Humboldt ../Humboldt -Canary ../canary.exe -Out ../Bird
./tailorbird/build.ps1 -Tailorbird ../Tailorbird-OS -Humboldt ../Humboldt -Canary ../canary.exe -Modules ../Bird/os -Out ../BirdProof -Trial -TrialLedger "../proof/Courts 松 Δ/Cinnabar-check.sav"
python -B checks/ninth/check_labels.py ../Bird
python -B checks/ninth/check_labels.py ../BirdProof
~~~

The checks cover the emulator. Physical hardware was not tested.
