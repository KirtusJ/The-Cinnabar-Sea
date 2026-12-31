# The Cinnabar Sea · Release catalogue

## [v1.3.0 · Courts of Smoke](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/tag/v1.3.0)

A court can lose its last district and still have a country to run. Set terms for occupied land, carry the seal into exile and use the atlas to trace every change of hands across two hundred winters. Fifteen playable courts share the same campaign on all three desktops.

| Download | Runtime | First launch |
| --- | --- | --- |
| [Windows x64](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-windows-x64.zip) | Native Win32, unsigned | Open `The Cinnabar Sea.exe`. [Controls](../windows/README.md) |
| [Linux x86-64](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-linux-x86_64.tar.gz) | Native Linux, system SDL2 | Run `./Cinnabar` in the extracted folder. [Build](../BUILD.md) |
| [Tailorbird OS x86-64](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-tailorbird-x86_64.zip) | Experimental dedicated QEMU VM with UEFI, 2 GiB guest RAM | Run `.\Play.ps1` in `Play` with PowerShell and search for Cinnabar in the bird menu. [VM guide](../tailorbird/README.md) |

Extract to a writable folder. The automatic GitHub source archives are for building the game. Compare the downloaded package with [SHA256SUMS](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/SHA256SUMS) using `sha256sum` on Linux or `Get-FileHash` in PowerShell.

### Bringing an old court forward

Back up your ledgers, open an older account and save to a different slot. The game reads the earlier 32 and 40 KiB accounts and writes 56 KiB ledgers. Older builds cannot open the new saves. A Tailorbird campaign lives in the VM disk. Shut the VM down before copying that disk. See [save locations](../PLAY.md#keeping-a-game).

### Verification

The native Linux SDL2 self-test ran under Debian 12 with the dummy video driver. The [Windows and Tailorbird review](../DesktopPorts.md) covers interactive play, adverse save tests and a scripted run that ended with identical ledgers in winter 883. The Tailorbird target was tested in QEMU only. [Campaign tests and timing](../checks/SmokeReview.md) cover the rules of this edition.

### Published archive checksums

~~~text
a0cbd7c4ff365b72ff1195f2c53447d7f52e7578008aa73dbdfd7885bf6f2c71  The-Cinnabar-Sea-linux-x86_64.tar.gz
8dbb2893d213502ce7252909b39e070d0f436b44ee7f239432114e7bb489761e  The-Cinnabar-Sea-windows-x64.zip
ead6cfaae0104e62125711150cedfbc59c1168c8293991d9d96d648915dfd623  The-Cinnabar-Sea-tailorbird-x86_64.zip
~~~

## Earlier editions

| Release | Edition | Published build |
| --- | --- | --- |
| [v1.2.0](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/tag/v1.2.0) | Banners at Supper | Linux x86-64 |
| [v1.1.1](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/tag/v1.1.1) | Roads and Regiments · Map fix | Linux x86-64 |
| [v1.1.0](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/tag/v1.1.0) | Roads and Regiments | Linux x86-64 |
| [v1.0.0](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/tag/v1.0.0) | First Edition | Linux x86-64 |
