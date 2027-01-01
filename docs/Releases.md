# The Cinnabar Sea · Release catalogue

## Hackathon continuation · The Common Table

[The Common Table](CommonTable.md) expands The Empire Below. It adds a fourth opening at Peach Ford, twelve linked household stories, twelve back room jobs, 114 district voices, twelve keepsakes and fifteen collectible objects. The three world boss relics recognize past contributions to a winning wake. A district can be won in exile with the help of a mat signed by six households.

[Matched saves](../checks/people/README.md) · [Market trials](../checks/pocket/README.md) · [Album](table/README.md) · [Objects](../art/objects/README.md) · [Review](../checks/people/lattice/Common-Table.html) · [Build](../BUILD.md#the-common-table)

This source preview includes both earlier expansions. The prior tagged installers are unchanged.

## Hackathon build · The Empire Below

The [continental expansion](EmpireBelow.md) follows one courier through three campaign openings, twelve town undercrofts and four imperial hearings. All fifteen trade offices dispatch freight. A court in exile can win a district back, found a street assembly or sell the correspondence of people with no address.

This source edition includes The Ninth Mouth. No older release or installer is changed. [Campaign comparisons](../checks/below/README.md) · [Build](../BUILD.md#the-empire-below) · [Letter box](letters/README.md) · [Studio](../art/below/README.md) · [Lattice](../checks/below/lattice/Empire-Below.html)

## On main · The Ninth Mouth

**Source preview · World boss content pack for Courts of Smoke.** Three hunts in 690, 750 and 850 can shift borders and change the emperor. Four seeded chapters include a one-winter succession puzzle with five endings. Press **J** at the title, or start a campaign in 684.

[Chapter catalogue and screenshots](Ninth.md) · [Field atlas](atlas/README.md) · [Build](../BUILD.md#the-ninth-mouth) · [Checks](../checks/NinthTrials.md)

This entry tracks development on the main branch. The tagged releases and their checksums below are unchanged. Their installers and portable downloads do not contain this pack. Keep separate copies of your ledgers when switching editions.

## [v1.3.0 · Courts of Smoke](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/tag/v1.3.0)

A court can lose its last district and still have a country to run. Set terms for occupied land, carry the seal into exile and use the atlas to trace every change of hands across two hundred winters. Fifteen playable courts share the same campaign on all three desktops.

| Platform | Download | Start a campaign |
| --- | --- | --- |
| **Windows x64** | [Installer (.msi)](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-windows-x64.msi) · [Portable ZIP](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-windows-x64.zip) | Install and open **The Cinnabar Sea** from Start, or extract the ZIP and run `The Cinnabar Sea.exe`. [Windows guide](../windows/README.md) |
| **Linux x86-64** | [Debian (.deb)](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/the-cinnabar-sea_1.3.0-1_amd64.deb) · [Portable tar.gz](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-linux-x86_64.tar.gz) | [Install with APT](../packaging/debian/README.md#install-and-play) or extract the archive and run `./Cinnabar` with SDL2 installed. |
| **Tailorbird OS** | [QEMU VM ZIP](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-tailorbird-x86_64.zip) | Run `.\Play.ps1` in the extracted `Play` folder and search for **Cinnabar** in the bird menu. [QEMU and UEFI setup](../tailorbird/README.md) |

[MSI checksum](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-windows-x64.msi.sha256) · [DEB checksum](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/the-cinnabar-sea_1.3.0-1_amd64.deb.sha256) · [Archive checksums](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/SHA256SUMS)

The Windows and Debian installers were added after tagging v1.3.0. Each contains the same game executable as its portable archive. The packaging sources are on `main` for [Windows](../packaging/windows/README.md) and [Debian](../packaging/debian/README.md).

### Bringing an old court forward

Back up your ledgers, open an older account and save to a different slot. The game reads the earlier 32 and 40 KiB accounts and writes 56 KiB ledgers. Older builds cannot open the new saves. A Tailorbird campaign lives in the VM disk. Shut the VM down before copying that disk. See [save locations](../PLAY.md#keeping-a-game).

### Verification

The [MSI review](../checks/WindowsInstaller.md) covers Windows setup, shortcut launch, repair, upgrade, downgrade rejection, removal and campaign recovery.

The [Debian review](../checks/Debian.md) covers packaging, launching from the desktop entry, separate user saves and upgrading the installed game.

The native Linux SDL2 self-test ran under Debian 12 with the dummy video driver. The [Windows and Tailorbird review](../DesktopPorts.md) covers interactive play, adverse save tests and a scripted run that ended with identical ledgers in winter 883. The Tailorbird target was tested in QEMU only. [Campaign tests and timing](../checks/SmokeReview.md) cover the rules of this edition.

### Published archive checksums

~~~text
13cb2b3f0ac2fbfa8a4958114caa732d812dc1dcbc82d4605cb6e2f108b4ae4a  The-Cinnabar-Sea-windows-x64.msi
c2adb6ee3c08f61088f5d800d6469c5bcd2f3d7d1fa1c53e05d668cf515fd42c  the-cinnabar-sea_1.3.0-1_amd64.deb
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
