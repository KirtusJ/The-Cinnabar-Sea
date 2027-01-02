# The Cinnabar Sea · Desktop port review

31 December 2026 · Courts of Smoke · 684–883

> This review describes the v1.3.0 builds. For the present source see [the joined game](checks/TheFall.md). The packages of [v1.5.0](checks/Release150.md) and [v1.4.0](checks/Release140.md) have their own checks. For The Empire Below, The Common Table and The Ninth Mouth see the [source build](BUILD.md#the-common-table), [current platform checks](checks/CommonTable.md) and [boss trials](checks/NinthTrials.md). The hashes and measurements below remain historical.

**Verdict** — The native Windows x64 build is playable on the tested machine. The existing Tailorbird image runs under QEMU, and its game accepts the same campaign bytes. I would keep the only copy of a long campaign on a reliable drive with a separate backup. The USB drive briefly disappeared several times during this review.

## What happened at the capital

In a fresh copy of the shipped Tailorbird image I saved Yun with **One Spring, Two Warrants** still on the table. Paying the captains took the court from 94 silver and 58 peace to 122 and 52. On a cold restart I opened the same unanswered petition. After a host storage interruption, the desktop warned that it could no longer save. The game reported a failed write to Ledger 2. A fresh read of the original Ledger 1 had exactly the same digest as before.

Windows restored that ledger from a test folder with spaces and two non-ASCII characters. Pressing 2 produced 122 silver and 52 peace again. I zoomed over Red Stair, switched in and out of fullscreen, saved into empty Ledger 2 and closed the game through its normal confirmation dialog. I checked the manual save on disk. No player files were used.

## Findings

| Claim | Result | Decisive check and boundary |
|---|---|---|
| Existing Tailorbird release can be played and resumed | Supported in scope | The released ZIP yielded the expected ISO. A writable virtio disk, QEMU x86-64 TCG, 2 cores, 2 GiB, UEFI, standard VGA, no network. Launcher search, campaign, ruling, wheel, F11, save, restart and load were exercised at 1280 × 800. |
| A save remains available despite drive failure | Limited | The old save survived the observed interruption. New writes failed and the game said so. This cannot establish crash safety for a failing disk. |
| Native Windows release handles the desktop flow | Supported in scope | Opened the actual EXE through the desktop connector and played in a visible window at 1280 × 720 desktop resolution. Confirmed F11, mouse, wheel, ruling, keyboard, save and the title bar close prompt. The hidden tests also used a non-widescreen resize, an F11 round trip and 21 alternating wheel messages. |
| Equivalent campaign end for the scripted playthrough | Supported in scope | Both automated runs started Yun at seed 684, resolved the same decisions and completed winter 883. All 57,344 bytes agreed. The guest wrote the Windows fixture with its file service, read it back, checked the letters and presented the atlas. The builds share the simulation, so this checks platform behavior, not independent proof of the game rules. |
| A byte replacement inside a raw image can transfer a save | Refuted in scope | On a throwaway copy the OS reported a damaged file and the slot stayed empty. The filesystem keeps its own integrity metadata. The successful comparison used an opt-in diagnostic build. There is no one-click save import or sync. |
| Windows rendering matches the reference | Supported in scope | Full 1920 × 1080 GDI color comparisons for the opening, resized opening, dispatch, campaign and atlas. The opening BMP also matched the game's offscreen reference byte for byte. This does not measure display refresh rate or confirm every frame. |
| A bad save is rejected and a locked destination survives | Supported in scope | One changed byte and a truncated copy both gave exit 12. Holding the destination against replacement gave exit 13. The old file hash survived and there was no leftover temporary file. |

## Failures that changed the work

* A smaller Windows gate initially failed to start. Its section ended a page before the next fixed section. Filling the reserved four pages fixed the image layout. All final Windows checks used the corrected PE.
* The first USB extraction produced an I/O error and a zero-length file. Windows reported Full Repair Needed and later returned Healthy. E: continued to drop out intermittently. No repair was performed here. An extracted Windows ZIP passed the suite on a new copy. The updated guest launcher verifies a staged copy before publishing a new world and never replaces an existing one. Invalid ISO and short existing disk controls both failed as expected. A previously played disk remained unchanged. The game ISO is unchanged.
* The initial desktop helper could not start. The desktop connector opened and controlled the game successfully. The confirmation and the two saves were observed directly.

## Reproduce

The Windows build uses [Humboldt 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c), the game's pinned Heliograph table and its original assets. The Windows boundary derives from [Heliograph's desktop adapter](https://github.com/KirtusJ/Heliograph/tree/9f23e957115ab62ccad3d6a9b1d0d10e38eb2e33/desktop). The image builder and gate assembler run in Humboldt. PowerShell orchestrates build and QA only. To reproduce the original binaries, check out [04b76ca](https://github.com/KirtusJ/The-Cinnabar-Sea/tree/04b76ca5a2e0fc931be5a5f9c7bfb00b4f146fa5). On Windows with PowerShell 7.2 or newer, use fresh output paths.

~~~powershell
./windows/build.ps1 -Humboldt ../Humboldt -Out ../Native
./windows/verify.ps1 -Folder ../Native/Play -Scratch ../Native-qa
~~~

To repeat the cross-check, use [the Tailorbird build prerequisites](tailorbird/README.md). The following command embeds only a newly generated test save. Boot a copy of the diagnostic ISO, monitor serial output, and launch Cinnabar. The guest checks the entire ending against the fixture before loading it. Do not distribute a personal ledger as a fixture.

~~~powershell
./tailorbird/build.ps1 -Humboldt ../Humboldt -Canary ../canary.exe -Tailorbird ../Tailorbird-OS -Trial -TrialLedger '../Native-qa/Courts 松 Δ/Cinnabar-check.sav' -Out ../Guest-qa
~~~

The Windows verifier optionally takes `-GuestLedger` with a current-format game ledger. It works in a fresh scratch folder and does not alter the supplied source file. The tests use automated orders and skip wait times. The separate desktop session was a short playtest. No other Windows version, physical Tailorbird install, multiplayer, update-in-place or frame-rate promise is covered.

## Evidence and scope

Direct user commission to test the earlier Tailorbird port and carefully port the same game to Windows. Focused personal ACR, self-check by one assistant. No separate assessor. G1 fixed game main `482c91f`, guest port `b06dcf4`, OS `8af8269`, checks and E: workspace. G5 applied the checks above. G6 checked the extracted player files, working copy and delivery boundaries. Core 1.0, specification SHA-256 `39efd83b4122545455124f20420f212590a06064f391b259e93ea968449e6b7f`. Astra 1.0.0. Tool-assisted inspection of local sources and outputs. Executed checks with inspectable code and black-box desktop observations. The original review covered local builds before publication.

The ZIP digests below identify the original test packages. The [v1.3.0 downloads](docs/Releases.md) include updated guides and credits around the same executable and ISO. Use [SHA256SUMS](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/SHA256SUMS) for the published archives.

| Object | SHA-256 |
|---|---|
| Windows EXE | `C9AF926B00AFAE6AD11EDC39401CDF679F8FEA44CDD0EFC731185759FFC9EBC4` |
| Windows ZIP | `4BF32981D51C3D356ACDF9424D9E9B661B030171C0CC98B4D53AE0C292939FC6` |
| Original and checked guest ISO | `845E082E725E6E589458A7D0BA324DACC34545EACD950E95AC91DA2BF7279255` |
| Checked guest ZIP | `01BDEE5B2819FC2775125F80F4FFCF2EB40A40D83AF3D1674BB89EA759FF1C46` |
| Final save on both platforms | `3E5D900049A2E7070A67F09AEC1380E0CA38F664CA583045CE58C80A6C7E23FF` |
| Unanswered Yun save | `54730004D0DAECC96BF18A2A447802ED5BB4A267CD61132F30951D11913F2199` |
| Reference and Windows BMP | `72CF70BC1AF23488B75401260AB9FC79104374561FBAEA02B31065DCCF935248` |

[Recorded test output](checks/DesktopPorts.txt) · [Windows controls](windows/README.md) · [Guest launch](tailorbird/README.md)
