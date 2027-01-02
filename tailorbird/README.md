# The Cinnabar Sea on Tailorbird OS

**The Whole Sea** · Spring 684 to winter 883 · Local single player

**[Download v1.4.0](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.4.0/The-Cinnabar-Sea-tailorbird-x86_64.zip)**

**v1.5.0 is in this source and [builds](#build-from-source). The download above is still v1.4.0,** without [the two falls](../docs/TheFall.md).

This experimental, standalone VM build combines the [v1.4.0 game](../docs/Releases.md) with [Tailorbird OS 2.0.0 at 8af8269](https://github.com/KirtusJ/Tailorbird-OS/commit/8af82692479d54d6aa11be3a46fb4cc280439885). It boots straight into the normal Tailorbird desktop. The seal over two waves is the new launcher icon.

The v1.4.0 disk has all five packs. It stores small label banks as read-only system files alongside the game pack. The game still writes its ledgers under the guest notes directory. Use a separate VM disk for this build.

## The Empire Below

Press **U** at court selection. Choose **1** for the selected court, **2** for Tao in exile, or **3** for Hei at the sorting room or **4** for [the last crossing from Peach Ford](../docs/CommonTable.md). In the post use **P** for People, **B** for the back room and **I** for items. [Guest checks](../checks/people/ports/Tailorbird.md). Answer any court dispatch first. The post is also available through **U** in a continuing campaign.

For a first delivery, select Yun, press **U** and **1**, and answer the court's opening dispatch. Choose **Reed Mile** and **Post**. Press **Enter** to seal the bag. Press **Esc** and **Enter** to close the winter. After the court's business, press **U** for the receipt. Press **V** on the world map for the courier routes.

## Play

From a writable folder containing **Play.ps1**, **Cinnabar-Tailorbird.iso** and **Cinnabar-Tailorbird.iso.sha256**, run the following in PowerShell.

~~~powershell
.\Play.ps1
~~~

Use QEMU x86-64 with UEFI. The launcher looks for QEMU on PATH or in Program Files and finds the accompanying EDK2 firmware. To supply your own locations use `-Qemu` and `-Firmware`. It uses an emulated AVX2-capable CPU, 2 cores, 2 GiB, standard VGA, a virtio disk and no network. Allow a little time for the desktop and first globe to draw.

1. Click inside the VM and press **Super** (Windows key), or click the bird in the top left. Type **Cinnabar** and press **Enter**.
2. Click a banner, then press **Enter** to take its seal. Try **Hei** just east of Yun. Read **The Eighth Lock** before deciding what a rescue is worth.
3. Use the wheel or **+ / −** to zoom and drag to pan. **F11** maximizes or restores the window. **Enter** closes the year, **Space** runs or pauses the clock, **Y** opens the atlas, **S** opens the strongbox, **Esc** returns. A campaign can be saved with a dispatch still pending.
4. Save to a ledger and wait for confirmation. Quit to the desktop, then shut down from the bird menu. On the next launch press **S** at court selection to load your ledger. QEMU's default **Ctrl+Alt+G** releases the pointer.

The launcher verifies the ISO on first use and creates **Cinnabar-World.img** next to it. This disk holds your campaigns. Back it up while the VM is off. Keep the same disk for the next session. To start a separate world, put the three launch files in a fresh folder. The three manual ledgers live under `/notes/Cinnabar-1.sav` through `/notes/Cinnabar-3.sav`. The decade ledger is `/notes/Cinnabar-0.sav`.

The data of the game is too large for that partition as it is. The build folds it with `source/squeeze.txt` and the game unfolds it at the start. The v1.4.0 disk [boots, plays and keeps a campaign through a restart](../checks/Release140.md), and so does [one built from v1.5.0](../checks/TheFall.md#tailorbird-os).

**Use this image as a dedicated VM.** The published UEFI file and the expansion both fit the 64 MiB startup partition. Neither leaves enough space for the usual backup and staged update. Keep it separate from an installed system. Booting read-only as a CD or in snapshot mode can discard your saves. This build is meant for a private game disk. It has no bundled AI model or audio.

## Build from source

Host prerequisites are PowerShell 7.2+, Git, tar, [Humboldt 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c), the Canary compiler from the [game build instructions](../BUILD.md), and a clone of Tailorbird OS containing the revision above. Both the host Humboldt executable and the ELF `humboldt` are needed. On Windows keep `humboldt.exe` and `humboldt` together in the Humboldt checkout. Use a fresh output folder. The examples assume these repositories are siblings.

~~~powershell
./tailorbird/build.ps1 -Tailorbird ../Tailorbird-OS -Humboldt ../Humboldt -Canary ../canary.exe -Out ../Bird-build
./tailorbird/Play.ps1 -Folder ../Bird-build
~~~

The script exports the pinned OS into the output folder, builds the original art and book, weaves the game with the Tailorbird adapter in place of the SDL adapter, and checks the Emperor code. It compiles the OS kernel and the combined Canary hall, checks each module and verifies a complete termination report. The upstream kernel digest is unchanged. A separately pinned hall digest accounts for Heliograph. Only the exported OS build receives that pin and the application manifest. The kernel, gate and hardware drivers are upstream code.

For repeat builds add `-Modules ../Bird-build/os` to reuse the checked pair of Canary modules. The checks and digest pins still apply. Omit that option after changing renderer sources. Use `-Trial` with a different fresh output folder for a separate diagnostic ISO. Boot a copy as a writable raw virtio disk, capture the serial output and launch Cinnabar from the desktop. The trial writes a disposable slot 9. The campaign success line is `CINNABAR PASS 200 winters, completed ledger, letters and atlas`.

The expansion trial also plays the Iro succession challenge, starts Yun's post on seed 7431, and saves and reloads a letter in transit and upon arrival. Look for **CINNABAR PASS Iro, Suy and the ninth bell** followed by **CINNABAR PASS night post, Reed Mile and receipt reload**. For the [cross-platform check](../checks/NinthTrials.md#tailorbird-os), pass a comparison ledger from the Windows verifier built from the same source.

## Three programs in v1.5.0

The maker of Tailorbird OS takes programs of up to 262,144 bytes. On this system the game is therefore three. `cinnabar` is the game. `seafall` is The Water Sits Down. `seaash` draws and answers the pages of The Ash Interregnum, the night post, the dragons, the crown and the guide. The game starts the other two through the system's own maker, hands them the ledger and gets back the new ledger and a list of strokes. `source/` has the rules once, for all three. [Sizes and times](../checks/TheFall.md#tailorbird-os)

`-Trial` takes two more ledgers, `-TrialWater` with the water in the chair and `-TrialAsh` with a vacant or taken throne, and then opens every page of both. Look for **CINNABAR PASS the pages of the water** and **CINNABAR PASS the pages and the openings of the Ash**.

## Verification of the v1.3.0 VM

* The checks covered 209 kernel functions and 308 functions in the extended shared library. The native game is 255,963 bytes of Humboldt bytecode. The 29,310,304-byte pack rebuilt with the original game SHA-256 `C403B3740431A18CDB4668CF0E236DEBE4BC8F7EBC48EE1794CC0FE431B8AA7A`.
* QEMU 11.2 TCG, 1280 × 800 desktop. The guest rendered the selectable globe, a close campaign view, a dispatch, a ledger and the atlas. The game draws internally at 1920 × 1080. The adapter fits the picture to the window with the native bilinear scaler and maps the pointer back through the same rectangle.
* In the release image, a mouse click chose Hei. After a complete VM shutdown and restart, loading ledger 1 restored Liang at the unanswered spring 685 dispatch. Funding the widow's boat moved silver from 59 to 44 and peace from 66 to 76.
* In the separate automated guest, the test resolved decisions and advanced all 200 winters. It checked round trips of pending and completed ledgers, opened the letters and rendered the last atlas. Its test entry skips waiting between winters.
* The Linux application still builds, its Emperor code passes validation, and the original offscreen renderer produced a 1920 × 1080 opening frame. The interactive SDL version was not run in this pass.

No physical install, performance guarantee or cross-machine save transfer was tested. Emulated rendering can take seconds, especially on a cold start. The player launcher uses the same QEMU configuration as the headless checks with a visible display and no test monitor.
