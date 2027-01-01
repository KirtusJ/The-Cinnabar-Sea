# The Empire Below on Tailorbird OS

## Play

Keep `Cinnabar-Tailorbird.iso`, `Cinnabar-Tailorbird.iso.sha256` and `Play.ps1` together in a new writable folder. Run `.\Play.ps1` in PowerShell with QEMU x86-64 and its UEFI firmware installed. Press **Super** in the guest, type **Cinnabar**, then press **Enter**. Give the globe time to appear.

Press **U** and **1** with Yun selected. Answer the opening letter. Select Reed Mile, choose Post, then press **Enter** to dispatch. **V** opens the night map. Close the winter from the map with **Enter**. Answer any court letter and return with **U** to see the receipt.

The launcher writes a permanent private disk named `Cinnabar-World.img`. Keep this expansion in its own folder. Back up the disk when the VM is off. Use the dedicated virtual disk with networking disabled. The guest's startup partition has insufficient space for an ordinary OS update.

## Reproduce

From the game source root, use the build prerequisites in `tailorbird/README.md`. The tested sources were Tailorbird OS `8af8269`, Humboldt `32e42db` and Canary `40454ed`. Both fresh game builds used the checked pair of Canary modules for this renderer and OS. The builder rechecked 209 kernel functions and 308 hall functions. To rebuild these modules, omit `-Modules` as in the first command below.

~~~powershell
./tailorbird/build.ps1 -Tailorbird ../Tailorbird-OS -Humboldt ../Humboldt -Canary ../canary.exe -Out ../Bird
./tailorbird/build.ps1 -Tailorbird ../Tailorbird-OS -Humboldt ../Humboldt -Canary ../canary.exe -Modules ../Bird/os -Out ../BirdProof -Trial -TrialLedger "../proof/Courts 松 Δ/Cinnabar-check.sav"
python -B checks/ninth/check_labels.py ../Bird
python -B checks/ninth/check_labels.py ../BirdProof
~~~

The comparison ledger is the synthetic 200-winter ending from the Windows verifier. SHA-256 `7FAA1DD321AD68B832F468A1CA81A4436B7E193C85F4A417A1B2D87A1D9FF58E`. The player image excludes it. Boot separate writable copies of the diagnostic and player images as raw virtio disks, capture serial output and open Cinnabar from the bird menu. The test disk writes a temporary slot 9.

## Checked images

| Image | UEFI bytes | Game bytecode | Text lookups | Banks |
|---|---:|---:|---:|---:|
| Player | 60,971,008 | 249,636 | 2,533 | 34 |
| Diagnostic | 61,022,720 | 251,117 | 2,562 | 34 |

Both images contain 101,732,352 bytes. The label audit matched every text lookup in both builds. Each staging directory matched all 159 source files after applying the Tailorbird adapter. The image hashes matched the accompanying SHA-256 files.

- Player SHA-256 `09AD0F867EB2A4AC26D26B0117665B410846759714651F90BCBAD8A4B3F7EE64`
- Diagnostic SHA-256 `28396BD3F745101B8EF09FC517DF09598143CEFB89D0E54EF3A69581EA6A8F44`
- Shared game pack SHA-256 `6F75769D49AAE597E7B340935239FC42E9ED9B5A2168BC4391355BF95BD18A79`

The diagnostic ran in QEMU 11.2.0 with UEFI, q35, TCG, two cores, 2 GiB RAM, no network and no shared folders. It passed every checkpoint below. For the final check Yun on seed 7431 mailed a letter from Red Stair to Reed Mile, reloaded the sealed bag, advanced one winter, saved and reopened the receipt.

~~~text
CINNABAR PASS window, dispatch, map, first winter and pending save
CINNABAR PASS matching 57344-byte ending and external save reload
CINNABAR PASS 200 winters, completed ledger, letters and atlas
CINNABAR PASS Iro, Suy and the ninth bell
CINNABAR PASS night post, Reed Mile and receipt reload
~~~

The normal player image also booted in its own VM. Keyboard input opened the expansion at the globe, chose Yun, answered the opening letter, dispatched the bag and toggled the night map. The visible station, courier and route to Reed Mile matched the active parcel. The extended campaign and post reload checks used the diagnostic image. These checks cover QEMU only.
