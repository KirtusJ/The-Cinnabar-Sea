# The Cinnabar Sea · Release catalogue

## Every pack in one game

The source now holds all of these in one campaign, on a resculpted planet with a landmark for each of the 57 districts. The v1.3.0 installers below predate every one of them.

| Pack | Key | Guide |
| --- | --- | --- |
| House books | M | [Traditions, keepsakes, rites, ideas and roads for fifteen courts](HouseBooks.md) |
| The Mountains Are Counting | D | [Five dragons, six mountains](Dragons.md) |
| The Ninth Mouth | N on the map, J at the title | [A whale in 690, 750 and 850](Ninth.md) |
| The Empire Below | U, V | [The night post](EmpireBelow.md) |
| The Common Table | U, then P, B or I | [Households and heirlooms](CommonTable.md) |

[How the whole was checked](../checks/Whole.md) · [Balance](../checks/HouseBooks.md)

## On main · The Empire Below

**The continental expansion includes The Common Table.** The [main source download](https://github.com/KirtusJ/The-Cinnabar-Sea/archive/refs/heads/main.zip) includes both chapters and The Ninth Mouth. [Build the current game](../BUILD.md#the-common-table) for Windows, Linux or Tailorbird OS. The v1.3.0 installers below predate these additions.

Press **U** at court selection. An existing court can commission the post with **U**, **1**. For a quick visit, open **docs/table/Start.html** in an extracted source tree. The [reading room](table/README.md) runs offline without compiling the game.

| Opening | Keys | First choice |
| --- | --- | --- |
| A seal on the water · 684 | U, 1 | Select any of the fifteen courts. At Red Stair, decide whose letter can cross the lock. |
| The house without a door · 715 | U, 2 | Tao is in exile. Build the support to claim a home. |
| The last sorting room · 726 | U, 3 | Hei can turn five halls into a challenge for the throne. |
| A foot of matting · 881 | U, 4 | Six households hand Tao a signed mat. Decide whether to carry it to Red Stair. |

### The Empire Below · The night post

One courier crosses twelve stations by road, canal and tunnel. The fifteen trade offices compete over freight. Secret letters, mothmilk, clinics and grain deliveries affect the same people who pay imperial tolls. Four hearings let the court change the rules.

[Campaign guide](EmpireBelow.md) · [Routes](BelowRoutes.md) · [24 letters](letters/README.md) · [Canal studio and film](../art/below/README.md) · [Trials](../checks/Below.md) · [Lattice](../checks/below/lattice/Empire-Below.html) · [Source change](https://github.com/KirtusJ/The-Cinnabar-Sea/commit/eb99d126633e15552f85f4504ff645d7903c692f)

### The Common Table · Households and heirlooms

Press **P** inside the post to meet twelve households. Two decisions per household lead to 48 endings. A keepsake can travel with a letter. **B** opens twelve back room jobs. **I** shows twelve local objects and three relics earned at the wakes of the Ninth Mouth. The district pages include 114 accounts of everyday life.

[Player guide](CommonTable.md) · [17 example campaigns](table/Campaigns.zip) · [Album](table/The-Common-Table.html) · [Objects](../art/objects/What%20We%20Carried.html) · [Night Kitchen](../art/kitchen/NightKitchen.md) · [Trials](../checks/CommonTable.md) · [Lattice](../checks/people/lattice/Common-Table.html) · [Source change](https://github.com/KirtusJ/The-Cinnabar-Sea/commit/7d1e5d7646124b2cc38dd91392371bfde845f93e)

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
