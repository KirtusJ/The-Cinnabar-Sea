# The Cinnabar Sea · Windows Installer

[Download the MSI](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.5.0/The-Cinnabar-Sea-windows-x64.msi) · [Checksum](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.5.0/The-Cinnabar-Sea-windows-x64.msi.sha256) · [Install and play](../../windows/README.md) · [Test results](../../checks/Release150.md)

The 1.5.0 installer is an unsigned, per-user x64 package. Setup offers a folder under Local AppData, creates a Start menu shortcut and registers the game in Installed apps. Ledgers live beside the executable. Keep the portable copy in a separate location.

## Build from the released game

Use PowerShell 7.2 or newer on Windows x64. The packaging files and the game are both at the v1.5.0 tag. Download the standalone [WiX Toolset 3.14.1 binaries](https://github.com/wixtoolset/wix3/releases/tag/wix3141rtm) and the [Windows ZIP](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.5.0/The-Cinnabar-Sea-windows-x64.zip) into a fresh `build` folder. From the repository root run

~~~powershell
Expand-Archive ./build/wix314-binaries.zip ./build/wix
Expand-Archive ./build/The-Cinnabar-Sea-windows-x64.zip ./build/portable
./packaging/windows/build.ps1 -WiX ./build/wix -GameExe './build/portable/The Cinnabar Sea.exe' -Out ./build/installer
~~~

The script checks the executable digest and packages only the listed files. The setup artwork uses the game seal and Windows drawing primitives. Distribute the MSI and its `.msi.sha256` file. Leave the debug data under `work` out of the release. WiX generates a fresh package identifier during linking. Compare the installed executable when checking a rebuild.

## Servicing

Keep the upgrade family and component identifiers stable. For a new major upgrade change the product code, version and payload digest together. Windows Installer removes only package-owned files. No cleanup rule matches campaign saves. The package holds no `.sav` file of its own. The example campaigns are two ZIP files, so a game played from a copy of them never belongs to the installer.

The optional `-UpgradeFixture` switch creates a test MSI with the same game and a lower version. Use it only in a test account with no existing installation or saves. Its product belongs to the real upgrade family. Never publish it.

WiX validation reports ICE91 for profile-specific files. This is a [per-user installation](https://learn.microsoft.com/en-us/windows/win32/msi/installation-context) and setup rejects all-users requests. Keep validation enabled.
