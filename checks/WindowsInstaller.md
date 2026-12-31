# Windows Installer review · Courts of Smoke 1.3.0

**Result** — The per-user MSI passed installation, shortcut launch, upgrade, repair, downgrade rejection, removal and reinstall checks on Windows 11 Pro x64. The campaign survived both uninstall cycles.

[Download installer](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-windows-x64.msi) · [Install guide](../windows/README.md) · [Build instructions](../packaging/windows/README.md)

## What was tested

The request covered an MSI, publication on main and one download row per platform. This was a focused adversarial self-review, starting from `c854f44` and the public v1.3.0 ZIP. Tests used Windows Installer 5.0, WiX 3.14.1 and a dedicated folder with spaces and an accented character. No existing product, shortcut or registry key was present. All saves were generated for the tests.

| Check | Observed result |
| --- | --- |
| Input and contents | A wrong input file was rejected. The MSI File table contained the game, its digest, two guides and six credit or license files. No saves were included. |
| Wizard | The welcome screen displayed the seal and campaign dates. Next opened the destination chooser under Local AppData. Cancelling left no installation. |
| Installation | A lower-version test MSI installed to a custom folder. Its Start menu shortcut had the correct target and working directory. Running it with `--self-test` produced a completed 57,344-byte campaign. |
| Upgrade | Installing the release without a path argument removed the older registration and retained the destination. The installed game read the completed campaign copied into Ledger 1. The older fixture contained the same game. |
| Downgrade | Reinstalling the older MSI returned 1603. The installer log explicitly identified the newer installed edition as the reason. |
| Repair | After moving the installed field guide aside, repair restored its original bytes. The shortcut passed the 200-winter test again. Ledger 1 remained unchanged. |
| Removal and reinstall | Both uninstalls cleared registration, shortcut, files and the product registry key. Only the diagnostic and manual saves remained. The shortcut reopened Ledger 1 after reinstall. |

The interactive preview stopped at the destination screen. Actual installs used silent commands and a custom folder. Other Windows versions, managed deployment and browser reputation prompts were outside the test. The MSI and game are unsigned. WiX reported ICE91 per-user directory warnings. A duplicate property in the initial wizard definition prevented linking and was removed before the installation tests.

## File identities

| Object | SHA-256 |
| --- | --- |
| Windows ZIP | `8dbb2893d213502ce7252909b39e070d0f436b44ee7f239432114e7bb489761e` |
| MSI | `13cb2b3f0ac2fbfa8a4958114caa732d812dc1dcbc82d4605cb6e2f108b4ae4a` |
| Portable and installed executable | `c9af926b00afae6ad11edc39401cdf679f8fea44cdd0efc731185759ffc9ebc4` |
| Completed ledger | `3e5d900049a2e7070a67f09aec1380e0ca38f664ca583045ce58c80a6c7e23ff` |

The ledger matches the [earlier desktop campaign comparison](../DesktopPorts.md).
