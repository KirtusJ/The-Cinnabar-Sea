# The Empty Chair · v1.5.0 package review

**Result** — All five packages hold the game built from this source. Each was installed or started on its own system before release. Upgrading from v1.4.0 kept the saves.

[Downloads](../docs/Releases.md) · [How the game itself was checked](TheFall.md) · [Package the MSI](../packaging/windows/README.md) · [Package for Debian](../packaging/debian/README.md)

## The games

| System | SHA-256 of the program | Check |
| --- | --- | --- |
| Windows x64 | `e448e127460fc3a2612182d727086a162cc5e6f63b734c29870ecd01a720a5ec` | `windows/verify.ps1`. Window, keys, mouse, pending save, 200 winters and the final atlas |
| Linux x86-64 | `cfcbada42ba08f81f79c0544ad372d62617ce8a00c66348626b0603750311d66` | `--self-test` on Debian 12 with the dummy video driver. 200 winters, the night post, the common table and the openings of The Ash Interregnum |
| Tailorbird OS disk | `d88eadb2eabdf1bc2326aaf8f3d70959bd75c4ff848eb266f8b46ddba7c69789` | A separate self-testing disk from the same source played 200 winters and opened every page of both new packs |

## The packages

| Package | What was done | Result |
| --- | --- | --- |
| Windows MSI | Installed v1.4.0, added two saves, upgraded to v1.5.0, ran the self-test, tried to go back, repaired, removed | The new version took the same folder. Both saves were unchanged byte for byte. Going back was refused. Removal left only saves and what had been extracted from the examples |
| Windows ZIP | Extracted, compared with the MSI, opened an example save | Same program and guides |
| Debian package | Built twice as a normal user. Installed the published v1.4.0 package, played, upgraded, purged and installed again | Both builds were identical. Two saves were unchanged and still there after a purge |
| Linux tar.gz | Extracted and ran the self-test | Passed |
| Tailorbird ZIP | Prepared with `Play.ps1`, booted in QEMU, opened from the bird menu, saved with a letter unanswered, cut the power, started again and loaded | The same letter was waiting |

Every package was searched for private folder names. None were found.

The Windows downloads carry six example campaigns. In the installer they are two ZIP files, so that no campaign save ever belongs to it.

## Boundaries

The MSI was tested with the same installer under a separate name and identity, because the test computer had the real game in use. The contents of the real MSI were compared with v1.4.0. Its version, product code, game and guides are new, the examples were added, and the upgrade family is the same. The setup windows were not clicked through. Upgrading straight from v1.3.0 was tested for v1.4.0 and not again. Tailorbird ran in QEMU only. Other Windows versions and Linux distributions were not tried. The Windows downloads are unsigned.
